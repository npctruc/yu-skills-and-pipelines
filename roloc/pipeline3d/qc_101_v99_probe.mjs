import { chromium } from 'playwright-core';
import http from 'http'; import fs from 'fs'; import path from 'path';
const root=process.cwd();
const mime={'.html':'text/html','.js':'text/javascript','.mjs':'text/javascript','.json':'application/json'};
const srv=http.createServer((req,res)=>{const p=path.join(root,decodeURIComponent(req.url.split('?')[0]));
 fs.readFile(p,(e,d)=>{if(e){res.writeHead(404);res.end();}else{res.writeHead(200,{'Content-Type':mime[path.extname(p)]||'application/octet-stream'});res.end(d);}});});
await new Promise(r=>srv.listen(0,r));
const exe=process.env.HOME+'/.cache/ms-playwright/chromium_headless_shell-1255/chrome-headless-shell-linux64/chrome-headless-shell';
const browser=await chromium.launch({executablePath:exe,args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const page=await browser.newPage({viewport:{width:360,height:640}});
let errors=0; page.on('pageerror',e=>{errors++;console.log('PAGEERROR',e.message);});
await page.goto(`http://127.0.0.1:${srv.address().port}/play.html`);
await page.waitForFunction(()=>window.ready,null,{timeout:60000});
const durs=JSON.parse(fs.readFileSync('manifest_101.json','utf8'))[0].durations;
const starts=[];let acc=0;for(const d of durs){starts.push(acc);acc+=d;}
await page.evaluate(async(d)=>{const ep=await(await fetch('episodes/101.json')).json();
 window.player.renderer.setPixelRatio(0.12); window.player.renderer.shadowMap.enabled=false;
 window.player.load(ep,d);
 window.player.renderer.render=()=>{};},durs);
const out=await page.evaluate((starts2)=>{
  const durs2=window.player.durations, cam=window.player.camera;
  const maxAniso=window.player.renderer.capabilities.getMaxAnisotropy();
  // project a mesh's plane corners to framebuffer px (1080x1920 final)
  function projPx(mesh){
    mesh.updateWorldMatrix(true,false);
    const p=mesh.geometry.parameters, hw=p.width/2, hh=p.height/2;
    const pts=[[-hw,-hh],[hw,-hh],[-hw,hh],[hw,hh]].map(([x,y])=>{
      const v=mesh.localToWorld(new mesh.position.constructor(x,y,0));
      const dist=v.distanceTo(cam.position); v.project(cam);
      return {x:(v.x*0.5+0.5)*1080,y:(-v.y*0.5+0.5)*1920,z:v.z,dist};
    });
    const xs=pts.map(q=>q.x),ys=pts.map(q=>q.y);
    return {wPx:Math.max(...xs)-Math.min(...xs),hPx:Math.max(...ys)-Math.min(...ys),
      dist:Math.min(...pts.map(q=>q.dist)),onscreen:pts.some(q=>q.z<1&&q.x>-100&&q.x<1180&&q.y>-100&&q.y<2020)};
  }
  const rows=[];
  window.player.scenes.forEach((sc,idx)=>{
    // event sign plane = dynTextPlane inside eventProp.userData.sign group
    let signPlane=null;
    const sg=sc.scene.userData.eventProp?.userData.sign;
    if(sg) sg.traverse(o=>{if(o.isMesh&&o.material.map&&o.geometry.parameters?.width===1.85)signPlane=o;});
    // all other text planes in scene (env signage)
    const others=[];
    sc.scene.traverse(o=>{ if(o.isMesh&&o.material?.map?.image&&o.geometry.type==='PlaneGeometry'&&o!==signPlane)
      others.push(o); });
    let best=null;
    for(let k=0;k<=20;k++){
      window.player.setTime(starts2[idx]+durs2[idx]*(0.02+0.96*k/20));
      if(signPlane){ const pr=projPx(signPlane);
        if(pr.onscreen&&(!best||pr.wPx>best.wPx)) best={...pr,
          texW:signPlane.material.map.image.width,texH:signPlane.material.map.image.height,
          aniso:signPlane.material.map.anisotropy,
          minF:signPlane.material.map.minFilter,magF:signPlane.material.map.magFilter,
          genMip:signPlane.material.map.generateMipmaps}; }
    }
    window.player.setTime(starts2[idx]+durs2[idx]*0.5);
    const otherRows=others.map(o=>{const pr=projPx(o);return {
      geoW:o.geometry.parameters.width,texW:o.material.map.image.width,texH:o.material.map.image.height,
      aniso:o.material.map.anisotropy,wPx:+pr.wPx.toFixed(0),dist:+pr.dist.toFixed(1),onscreen:pr.onscreen};})
      .filter(r=>r.onscreen&&r.wPx>40);
    rows.push({scene:idx+1,env:sc.spec.env,
      sign:best?{wPx:+best.wPx.toFixed(0),hPx:+best.hPx.toFixed(0),dist:+best.dist.toFixed(2),
        texW:best.texW,texH:best.texH,aniso:best.aniso,genMip:best.genMip,
        ratio:+(best.texW/best.wPx).toFixed(2)}:null,others:otherRows});
  });
  return {maxAniso,rows};
},starts);
console.log('maxAniso',out.maxAniso,'errors',errors);
for(const r of out.rows) console.log(JSON.stringify(r));
const ratios=out.rows.filter(r=>r.sign).map(r=>r.sign.ratio);
console.log('sign tex/screen ratio min',Math.min(...ratios),'max',Math.max(...ratios));
await browser.close();srv.close();
