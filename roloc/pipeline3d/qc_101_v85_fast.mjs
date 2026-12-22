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
 window.player.load(ep,d);},durs);
console.log('loaded scenes',durs.length,'total',acc);
await page.evaluate(()=>{window.__render=window.player.renderer.render.bind(window.player.renderer);
 window.player.renderer.render=()=>{};});
let swept=0;
for(let sc=1;sc<=20;sc++)for(const p of [0.05,0.45,0.95]){
 await page.evaluate(T=>window.player.setTime(T),starts[sc-1]+durs[sc-1]*p); swept++;}
console.log('swept',swept,'PAGEERRORS',errors);
// v85 wet measurement on rain scenes s14/s17 (idx 13/16)
const wet=await page.evaluate(async()=>{
 const E=await import('/envs.js');
 const out={};
 for(const idx of [13,16]){
  const sc=window.player.scenes[idx];
  const puds=[],refl=[];
  sc.scene.traverse(o=>{if(o.name==='wetPuddle')puds.push(o);if(o.name==='wetReflection')refl.push(o);});
  let maxYErr=0; for(const p of puds){const want=p.userData.zone==='road'?0.012:0.195;
    maxYErr=Math.max(maxYErr,Math.abs(p.position.y-want));}
  const rain=sc.scene.userData.rain;
  E.animateRain(rain,3.0); const op1=refl.map(r=>r.material.opacity);
  E.animateRain(rain,3.0); const op2=refl.map(r=>r.material.opacity);
  E.animateRain(rain,3.7); const op3=refl.map(r=>r.material.opacity);
  let maxRough=0,beads=0;
  for(const {ch} of sc.chars) ch.traverse(o=>{if(o.name==='wetBead')beads++;
    const mt=o.material; if(mt&&mt.isMeshStandardMaterial&&!(mt.emissiveIntensity>0.05&&(mt.emissive.r+mt.emissive.g+mt.emissive.b)>0.01))
      maxRough=Math.max(maxRough,mt.roughness);});
  out['s'+(idx+1)]={puddles:puds.length,road:puds.filter(p=>p.userData.zone==='road').length,
    maxYErr:+maxYErr.toFixed(4),reflections:refl.length,
    warm:refl.filter(r=>r.userData.warmK>0.35).length,
    baseOp:[+Math.min(...refl.map(r=>r.userData.baseOpacity)).toFixed(3),
            +Math.max(...refl.map(r=>r.userData.baseOpacity)).toFixed(3)],
    deterministic:op1.every((v,i)=>v===op2[i]),
    shimmerMoves:op1.some((v,i)=>Math.abs(v-op3[i])>0.005),
    chars:sc.chars.length,beads,drips:(sc.scene.userData.wetDrips||[]).length,
    maxRough:+maxRough.toFixed(3)};
 }
 return out;
});
console.log('WET',JSON.stringify(wet));
await page.evaluate(()=>{window.player.renderer.render=window.__render;});
fs.mkdirSync('qc101_tmp85',{recursive:true});
for(const sc of [14,17,7]){
 await page.evaluate(T=>window.player.setTime(T),starts[sc-1]+durs[sc-1]*0.45);
 const url=await page.evaluate(()=>window.player.renderer.domElement.toDataURL('image/png'));
 fs.writeFileSync(`qc101_tmp85/s${String(sc).padStart(2,'0')}_action.png`,Buffer.from(url.split(',')[1],'base64'));
 console.log('rendered s'+sc);}
console.log('PAGEERRORS',errors,'total',acc);
await browser.close();srv.close();
