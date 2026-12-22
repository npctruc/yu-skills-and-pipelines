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
// v83 subtitle typography: HUD canvas checks (label cyan, karaoke chip, chunk dots, determinism)
const hudCheck=await page.evaluate(async()=>{
 const px=(cv,x,y)=>{const g=cv.getContext('2d');const d=g.getImageData(x,y,1,1).data;return [d[0],d[1],d[2],d[3]];};
 const countNear=(cv,rgb,tol,y0,y1)=>{const g=cv.getContext('2d');const d=g.getImageData(0,y0,cv.width,y1-y0).data;let n=0;
   for(let i=0;i<d.length;i+=4){if(Math.abs(d[i]-rgb[0])<tol&&Math.abs(d[i+1]-rgb[1])<tol&&Math.abs(d[i+2]-rgb[2])<tol&&d[i+3]>200)n++;}return n;};
 return {countNearSrc:countNear.toString()};
});
console.log('HUD helper ready');
// sweep all 20 scenes x3 beats with raster stubbed: logic/face/pose errors
await page.evaluate(()=>{window.__render=window.player.renderer.render.bind(window.player.renderer);
 window.player.renderer.render=()=>{};});
let swept=0;
for(let sc=1;sc<=20;sc++)for(const p of [0.05,0.45,0.95]){
 await page.evaluate(T=>window.player.setTime(T),starts[sc-1]+durs[sc-1]*p); swept++;}
console.log('swept',swept,'PAGEERRORS',errors);
// HUD captures: s01 dialogue label, s05 dialogue, long cue chunk flip (s02 first cue)
for(const [name,T] of [['hud_s01_label',starts[0]+durs[0]*0.10],['hud_s05_label',starts[4]+durs[4]*0.62],['hud_s02_chunkA',starts[1]+durs[1]*0.15],['hud_s02_chunkB',starts[1]+durs[1]*0.45]]){
 await page.evaluate(T=>window.player.setTime(T),T);
 const url=await page.evaluate(()=>window.player.hud.canvas.toDataURL('image/png'));
 fs.mkdirSync('qc101_tmp83',{recursive:true});
 fs.writeFileSync(`qc101_tmp83/${name}.png`,Buffer.from(url.split(',')[1],'base64'));
 const key=await page.evaluate(()=>window.player.hud.lastKey);
 console.log(name,'key',key);
}
// determinism: same T twice -> same hud key
await page.evaluate(T=>window.player.setTime(T),starts[0]+durs[0]*0.10);
const k1=await page.evaluate(()=>window.player.hud.lastKey);
await page.evaluate(T=>window.player.setTime(T),starts[0]+durs[0]*0.10);
const k2=await page.evaluate(()=>window.player.hud.lastKey);
console.log('HUD deterministic',k1===k2);

// v83 shadow overlap measurement: main-cast + crowd blob opacities per scene
let minMain=9,maxMain=0,minCrowd=9,maxCrowd=0,closePairs=0;
for(let sc=1;sc<=20;sc++){
 await page.evaluate(T=>window.player.setTime(T),starts[sc-1]+durs[sc-1]*0.45);
 const r=await page.evaluate((idx)=>{
   const s=window.player.scenes[idx];
   const main=s.chars.map(c=>({x:c.ch.position.x,z:c.ch.position.z,op:c.ch.userData.contactShadow.material.opacity,y:c.ch.userData.contactShadow.position.y}));
   const mainSet=new Set(s.chars.map(c=>c.ch));
   const crowd=[]; s.scene.traverse(o=>{if(o.userData&&o.userData.contactShadow&&!mainSet.has(o))crowd.push({x:o.position.x,z:o.position.z,op:o.userData.contactShadow.material.opacity});});
   return {main,crowd};
 },sc-1);
 for(const m of r.main){minMain=Math.min(minMain,m.op);maxMain=Math.max(maxMain,m.op);}
 for(const m of r.crowd){minCrowd=Math.min(minCrowd,m.op);maxCrowd=Math.max(maxCrowd,m.op);}
 for(let i=0;i<r.main.length;i++)for(let j=i+1;j<r.main.length;j++)
   if(Math.hypot(r.main[i].x-r.main[j].x,r.main[i].z-r.main[j].z)<1.35)closePairs++;
 console.log('s'+sc,'mainOps',r.main.map(m=>m.op.toFixed(3)).join(','),'crowd',r.crowd.length,
   r.crowd.length?('crowdOps '+Math.min(...r.crowd.map(m=>m.op)).toFixed(3)+'-'+Math.max(...r.crowd.map(m=>m.op)).toFixed(3)):'');
}
console.log('SHADOW main',minMain.toFixed(3),maxMain.toFixed(3),'crowd',minCrowd===9?'none':minCrowd.toFixed(3),maxCrowd.toFixed(3),'closeMainPairs',closePairs);
// real raster for representative scenes
await page.evaluate(()=>{window.player.renderer.render=window.__render;});
fs.mkdirSync('qc101_tmp83',{recursive:true});
for(const sc of [2,5,7,12,14,19]){
 await page.evaluate(T=>window.player.setTime(T),starts[sc-1]+durs[sc-1]*0.45);
 const url=await page.evaluate(()=>window.player.renderer.domElement.toDataURL('image/png'));
 fs.writeFileSync(`qc101_tmp83/s${String(sc).padStart(2,'0')}_action.png`,Buffer.from(url.split(',')[1],'base64'));
 console.log('rendered s'+sc);}
console.log('PAGEERRORS',errors,'total',acc);
await browser.close();srv.close();
