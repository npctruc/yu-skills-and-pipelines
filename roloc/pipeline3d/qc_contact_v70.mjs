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
const out=await page.evaluate(async({durs,starts})=>{
 const ep=await(await fetch('episodes/101.json')).json();
 window.player.renderer.setPixelRatio(0.12); window.player.renderer.shadowMap.enabled=false;
 window.player.load(ep,durs); window.player.renderer.render=()=>{};
 const V=()=>({x:0,y:0,z:0});
 const wp=o=>{o.updateWorldMatrix(true,false);const e=o.matrixWorld.elements;return [e[12],e[13],e[14]];};
 const dist=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1],a[2]-b[2]);
 const rows=[];
 for(const sc of [2,4,5,7,10,19,12,14,16,17,18]){
  for(const p of [0.1,0.5,0.9]){
   window.player.setTime(starts[sc-1]+durs[sc-1]*p);
   const S=window.player.scenes[sc-1];
   const prop=S.scene.userData.eventProp?wp(S.scene.userData.eventProp):null;
   const chars=S.chars.map(c=>{const u=c.ch.userData;
     const handL=wp(u.elbowL.children[u.elbowL.children.length-1]);
     const handR=wp(u.elbowR.children[u.elbowR.children.length-1]);
     return {who:c.spec.who,grip:c.spec.grip||null,action:c.spec.action,
       pos:wp(c.ch).map(v=>+v.toFixed(2)),
       handL:handL.map(v=>+v.toFixed(2)),handR:handR.map(v=>+v.toFixed(2)),
       dPropL:prop?+dist(handL,prop).toFixed(2):null,dPropR:prop?+dist(handR,prop).toFixed(2):null};});
   rows.push({sc,p,prop:prop?prop.map(v=>+v.toFixed(2)):null,chars});
  }
 }
 return rows;
},{durs,starts});
for(const r of out) console.log(JSON.stringify(r));
console.log('PAGEERRORS',errors);
await browser.close();srv.close();
