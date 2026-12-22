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
// v90 gate continuity: every market scene has gate; panels parked open except s16 closes
const gate=await page.evaluate(async(starts2)=>{
  const durs2=window.player.durations; const out=[];
  const marketIdx=[0,2,4,8,12,15,19];
  for(const idx of marketIdx){
    const row={scene:idx+1};
    for(const [label,p] of [['early',0.05],['late',0.95]]){
      window.player.setTime(starts2[idx]+durs2[idx]*p);
      const g=window.player.scenes[idx].scene.userData.marketGate;
      row[label]=g?{left:+g.left.position.x.toFixed(3),right:+g.right.position.x.toFixed(3),
        children:g.group.children.length}:null;
    }
    out.push(row);
  }
  // non-market scene must have no gate
  window.player.setTime(starts2[1]+durs2[1]*0.5);
  const s02gate=!!window.player.scenes[1].scene.userData.marketGate;
  return {out,s02gate};
},starts);
console.log('GATE',JSON.stringify(gate));
const signInfo=await page.evaluate(async(starts2)=>{
  const durs2=window.player.durations; const out=[];
  for(const idx of [0,2,4,8,12,15,19]){
    window.player.setTime(starts2[idx]+durs2[idx]*0.5);
    const g=window.player.scenes[idx].scene.userData.marketSign;
    out.push(g?{scene:idx+1,children:g.children.length,
      parts:g.children.map(c=>[+c.position.x.toFixed(2),+c.position.y.toFixed(2),+c.position.z.toFixed(2)])}:null);
  }
  window.player.setTime(starts2[1]+durs2[1]*0.5);
  return {out,s02sign:!!window.player.scenes[1].scene.userData.marketSign};
},starts);
console.log('SIGN',JSON.stringify(signInfo));
await page.evaluate(()=>{window.player.renderer.render=window.__render;});
fs.mkdirSync('qc101_tmp90',{recursive:true});
for(const [name,T] of [['s01_market',starts[0]+durs[0]*0.5],['s03_market',starts[2]+durs[2]*0.5],
 ['s16_gate_early',starts[15]+durs[15]*0.1],['s16_gate_late',starts[15]+durs[15]*0.9]]){
 await page.evaluate(T=>window.player.setTime(T),T);
 const url=await page.evaluate(()=>window.player.renderer.domElement.toDataURL('image/png'));
 fs.writeFileSync(`qc101_tmp90/${name}.png`,Buffer.from(url.split(',')[1],'base64'));
 console.log('rendered',name);}
console.log('PAGEERRORS',errors,'total',acc);
await browser.close();srv.close();
