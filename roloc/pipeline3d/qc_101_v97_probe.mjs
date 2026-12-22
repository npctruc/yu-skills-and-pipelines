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
 window.__render=window.player.renderer.render.bind(window.player.renderer);
 window.player.renderer.render=()=>{};},durs);
const out=await page.evaluate((starts2)=>{
  const durs2=window.player.durations; const rows=[];
  window.player.scenes.forEach((sc,idx)=>{
    window.player.setTime(starts2[idx]+durs2[idx]*0.5);
    const lights=[];
    sc.scene.traverse(o=>{
      if(o.isLight&&o.castShadow){
        const wp=o.getWorldPosition(o.position.clone());
        const cam=o.shadow.camera;
        lights.push({type:o.isDirectionalLight?'dir':o.isPointLight?'point':'other',
          name:o.name||'',pos:[wp.x,wp.y,wp.z].map(v=>+v.toFixed(2)),
          map:o.shadow.mapSize.x,radius:o.shadow.radius,bias:o.shadow.bias,
          normalBias:o.shadow.normalBias,
          cam:o.isDirectionalLight?[cam.left,cam.right,cam.top,cam.bottom,cam.near,cam.far]
                                   :[cam.near,cam.far]});
      }});
    const chars=sc.chars.map(({ch,spec})=>{const sh=ch.userData.contactShadow;
      // world offset of blob centre from root
      const ry=ch.rotation.y;
      const wx=(sh.position.x*Math.cos(ry)+sh.position.z*Math.sin(ry))*ch.scale.x;
      const wz=(-sh.position.x*Math.sin(ry)+sh.position.z*Math.cos(ry))*ch.scale.z;
      return {who:spec.who,pos:[+ch.position.x.toFixed(2),+ch.position.y.toFixed(2),+ch.position.z.toFixed(2)],
        blobWorldOff:[+wx.toFixed(3),+wz.toFixed(3)],
        scale:[+sh.scale.x.toFixed(2),+sh.scale.y.toFixed(2)],rotZ:+sh.rotation.z.toFixed(3),
        opacity:+sh.material.opacity.toFixed(3)};});
    rows.push({scene:idx+1,env:sc.spec.env,lights,chars});
  });
  return {shadowType:window.player.renderer.shadowMap.type,rows};
},starts);
console.log(JSON.stringify(out));
console.log('PAGEERRORS',errors);
await browser.close();srv.close();
