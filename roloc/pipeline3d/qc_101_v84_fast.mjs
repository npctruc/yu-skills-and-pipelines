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
// sweep all 20 scenes x3 beats with raster stubbed: logic/face/pose errors
await page.evaluate(()=>{window.__render=window.player.renderer.render.bind(window.player.renderer);
 window.player.renderer.render=()=>{};});
let swept=0;
for(let sc=1;sc<=20;sc++)for(const p of [0.05,0.45,0.95]){
 await page.evaluate(T=>window.player.setTime(T),starts[sc-1]+durs[sc-1]*p); swept++;}
console.log('swept',swept,'PAGEERRORS',errors);
// v84 depth-layer measurement: direct module import, many seeds
const depthCheck=await page.evaluate(async()=>{
 const E=await import('/envs.js');
 let minStand=9, laneSep=[], speedsNear=[], speedsFar=[], tintNear=[], tintFar=[], delays=[];
 for(const seed of [13,29,41,97,103,7,55,71]){
  const g=E.crowd(8,{seed,y:.18,xRange:[-5.6,5.6],zRange:[-4.9,-4.1],walkers:.5});
  const ms=g.userData.members;
  for(let i=0;i<ms.length;i++)for(let j=i+1;j<ms.length;j++){
    if(ms[i].walker||ms[j].walker)continue;
    minStand=Math.min(minStand,Math.hypot(ms[i].x0-ms[j].x0,ms[i].z0-ms[j].z0));}
  for(const m of ms){
    if(m.walker){laneSep.push(Math.cos(m.phase)>0?1:-1);
      (m.depth01<0.5?speedsNear:speedsFar).push(m.speed);}
    // sample a standard-material colour saturation as tint proxy
    let sat=null; m.ch.traverse(o=>{const mt=o.material;
      if(sat===null&&mt&&mt.isMeshStandardMaterial&&!mt.map){const c=mt.color;
        sat=Math.max(c.r,c.g,c.b)-Math.min(c.r,c.g,c.b);}});
    (m.depth01<0.33?tintNear:m.depth01>0.66?tintFar:[]).push(sat);
  }
  // walker lane z by direction
  const zp=ms.filter(m=>m.walker&&Math.cos(m.phase)>0).map(m=>m.z0);
  const zn=ms.filter(m=>m.walker&&Math.cos(m.phase)<=0).map(m=>m.z0);
  if(zp.length&&zn.length)delays.push(Math.min(...zp)-Math.max(...zn));
 }
 const avg=a=>a.length?a.reduce((x,y)=>x+y,0)/a.length:null;
 return {minStand:+minStand.toFixed(3),laneGapMin:delays.length?+Math.min(...delays).toFixed(3):null,
  speedNear:avg(speedsNear)&&+avg(speedsNear).toFixed(3),speedFar:avg(speedsFar)&&+avg(speedsFar).toFixed(3),
  satNear:avg(tintNear)&&+avg(tintNear).toFixed(3),satFar:avg(tintFar)&&+avg(tintFar).toFixed(3),
  nNear:speedsNear.length,nFar:speedsFar.length};
});
console.log('DEPTH',JSON.stringify(depthCheck));
// real raster for representative scenes
await page.evaluate(()=>{window.player.renderer.render=window.__render;});
fs.mkdirSync('qc101_tmp84',{recursive:true});
for(const sc of [7]){
 await page.evaluate(T=>window.player.setTime(T),starts[sc-1]+durs[sc-1]*0.45);
 const url=await page.evaluate(()=>window.player.renderer.domElement.toDataURL('image/png'));
 fs.writeFileSync(`qc101_tmp84/s${String(sc).padStart(2,'0')}_action.png`,Buffer.from(url.split(',')[1],'base64'));
 console.log('rendered s'+sc);}
console.log('PAGEERRORS',errors,'total',acc);
await browser.close();srv.close();
