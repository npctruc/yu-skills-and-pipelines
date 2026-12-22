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

const fg=await page.evaluate(async(starts2)=>{
 const durs2=window.player.durations; const out=[];
 for(let idx=0;idx<20;idx++){
  const sc=window.player.scenes[idx]; let worst=null;
  for(let k=0;k<=20;k++){
   window.player.setTime(starts2[idx]+durs2[idx]*k/20);
   sc.scene.traverse(o=>{
     if(Math.abs(o.scale.x-0.74)<0.001 && Math.abs(o.position.z)<0.01 && o.children.length>3){
       const V=o.position.constructor;
       const pts=[];
       for(const dy of [0,1.0,2.0]) for(const dx of [-0.45,0.45]){
         const v=new V(o.position.x+dx, o.position.y+dy*0.74, o.position.z);
         v.project(window.player.camera); pts.push(v);
       }
       const xs=pts.map(v=>v.x), ys=pts.map(v=>v.y);
       const rec={scene:idx+1,k,x:+o.position.x.toFixed(2),ndcX:[+Math.min(...xs).toFixed(2),+Math.max(...xs).toFixed(2)],ndcY:[+Math.min(...ys).toFixed(2),+Math.max(...ys).toFixed(2)]};
       // intrusion: how far into central frame |x|<0.55
       rec.intrude=+(0.55-Math.min(Math.abs(rec.ndcX[0]),Math.abs(rec.ndcX[1]))).toFixed(2);
       if(!worst||rec.intrude>worst.intrude)worst=rec;
     }
   });
  }
  if(worst)out.push(worst);
 }
 return out;
},starts);
console.log('FG',JSON.stringify(fg,null,1));
console.log('PAGEERRORS',errors);
await browser.close();srv.close();
