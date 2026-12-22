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
// v87 safe-zone measurement: HUD boxes across the whole film
const geom=await page.evaluate((starts2)=>{
  const durs2=window.player.durations; let maxX1=0,maxSubY1=0,minY0=1e9,minSize=99,chunked=0,seen=0,hook=null,rule=null,pill=null;
  for(let idx=0;idx<20;idx++)for(let k=0;k<20;k++){
    window.player.setTime(starts2[idx]+durs2[idx]*(k+0.5)/20);
    const g=window.player.hud.lastGeom; if(!g) continue; seen++;
    for(const b of [g.hook,g.pill,g.rule,g.sub]) if(b){maxX1=Math.max(maxX1,b.x1);minY0=Math.min(minY0,b.y0);}
    if(g.sub){maxSubY1=Math.max(maxSubY1,g.sub.y1);minSize=Math.min(minSize,g.sub.size);if(g.sub.chunks>1)chunked++;}
    if(g.hook)hook=g.hook; if(g.rule)rule=g.rule; if(g.pill)pill=g.pill;
  }
  return {seen,maxX1,maxSubY1,minY0,minSize,chunked,hook,rule,pill};
},starts);
console.log('GEOM',JSON.stringify(geom));
await page.evaluate(()=>{window.player.renderer.render=window.__render;});
fs.mkdirSync('qc101_tmp87',{recursive:true});
for(const [name,T] of [['s01_hook',starts[0]+durs[0]*0.08],['s03_rule',starts[2]+durs[2]*0.5],['s14_sub',starts[13]+durs[13]*0.5],['s19_sub',starts[18]+durs[18]*0.5]]){
 await page.evaluate(T=>window.player.setTime(T),T);
 const url=await page.evaluate(()=>window.player.renderer.domElement.toDataURL('image/png'));
 fs.writeFileSync(`qc101_tmp87/${name}.png`,Buffer.from(url.split(',')[1],'base64'));
 console.log('rendered',name);}
console.log('PAGEERRORS',errors,'total',acc);
await browser.close();srv.close();
