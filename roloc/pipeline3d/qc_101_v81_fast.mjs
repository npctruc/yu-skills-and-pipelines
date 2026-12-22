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
// v81 crowd eyeline measurement: gaze error vs partner / action focus
const eye=await page.evaluate(async()=>{
 const E=await import('./envs.js');
 const wrap=a=>{while(a>Math.PI)a-=2*Math.PI;while(a<-Math.PI)a+=2*Math.PI;return a;};
 const out={};
 for(const kind of ['turn','clap','film']){
   const g=E.crowd(8,{seed:13,y:0.18,xRange:[-5.5,5.5],zRange:[-4.6,-3.0],walkers:0});
   E.setCrowdReact({kind,at:0,focus:[0.8,0]});
   E.animateCrowd(g,3.0,0.9);
   out[kind]=g.userData.members.map(m=>{
     const want=Math.atan2(0.8-m.ch.position.x,0-m.z0);
     const got=m.ch.rotation.y+m.ch.userData.headG.rotation.y;
     return +Math.abs(wrap(want-got)).toFixed(3);});
 }
 const g2=E.crowd(8,{seed:13,y:0.18,xRange:[-5.5,5.5],zRange:[-4.6,-3.0],walkers:0});
 E.setCrowdReact({kind:'none',at:1e9,focus:[0.8,0]});
 let partnerErr=[],glanceSeen=0,samples=0;
 for(let lt=0;lt<30;lt+=0.25){ E.animateCrowd(g2,lt,0.5);
   for(const m of g2.userData.members){ if(!m.partner)continue; samples++;
     const wantP=Math.atan2(m.partner[0]-m.x0,m.partner[1]-m.z0);
     const got=m.ch.rotation.y+m.ch.userData.headG.rotation.y;
     const errP=Math.abs(wrap(wantP-got));
     const wantA=Math.atan2(0.8-m.x0,0-m.z0);
     if(Math.abs(wrap(wantA-got))<0.25&&errP>0.25)glanceSeen++;
     else partnerErr.push(errP); } }
 partnerErr.sort((a,b)=>a-b);
 out.idle={samples,glanceSeen,partnerErrMedian:+partnerErr[Math.floor(partnerErr.length/2)].toFixed(3),
   partnerErrP90:+partnerErr[Math.floor(partnerErr.length*0.9)].toFixed(3),
   partners:g2.userData.members.map(m=>!!m.partner)};
 const g3=E.crowd(6,{seed:29,y:0.18,xRange:[-5.6,5.6],zRange:[-4.9,-4.1],walkers:1});
 E.setCrowdReact({kind:'none',at:1e9,focus:[0,0]});
 let walkerHeadMax=0,walkerGlance=0,ws=0;
 for(let lt=0;lt<40;lt+=0.2){ E.animateCrowd(g3,lt,0.5);
   for(const m of g3.userData.members){ ws++;
     const hy=Math.abs(m.ch.userData.headG.rotation.y);
     walkerHeadMax=Math.max(walkerHeadMax,hy); if(hy>0.3)walkerGlance++; } }
 out.walker={samples:ws,headMax:+walkerHeadMax.toFixed(3),glanceFrac:+(walkerGlance/ws).toFixed(3)};
 // determinism: same lt twice -> identical head yaws
 E.animateCrowd(g2,7.3,0.5); const a=g2.userData.members.map(m=>m.ch.userData.headG.rotation.y);
 E.animateCrowd(g2,7.3,0.5); const b=g2.userData.members.map(m=>m.ch.userData.headG.rotation.y);
 out.deterministic=a.every((v,i)=>v===b[i]);
 return out;
});
console.log('EYELINE',JSON.stringify(eye));
// sweep all 20 scenes x3 beats with raster stubbed: logic/face/pose errors
await page.evaluate(()=>{window.__render=window.player.renderer.render.bind(window.player.renderer);
 window.player.renderer.render=()=>{};});
let swept=0;
for(let sc=1;sc<=20;sc++)for(const p of [0.05,0.45,0.95]){
 await page.evaluate(T=>window.player.setTime(T),starts[sc-1]+durs[sc-1]*p); swept++;}
console.log('swept',swept,'PAGEERRORS',errors);
// real raster for representative scenes
await page.evaluate(()=>{window.player.renderer.render=window.__render;});
fs.mkdirSync('qc101_tmp81',{recursive:true});
for(const sc of [2,5,7,12,14,19]){
 await page.evaluate(T=>window.player.setTime(T),starts[sc-1]+durs[sc-1]*0.45);
 const url=await page.evaluate(()=>window.player.renderer.domElement.toDataURL('image/png'));
 fs.writeFileSync(`qc101_tmp81/s${String(sc).padStart(2,'0')}_action.png`,Buffer.from(url.split(',')[1],'base64'));
 console.log('rendered s'+sc);}
console.log('PAGEERRORS',errors,'total',acc);
await browser.close();srv.close();
