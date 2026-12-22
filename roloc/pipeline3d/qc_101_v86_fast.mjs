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
// v86 match-cut measurement: veil + exposure across every scene boundary
const trans=await page.evaluate((starts2)=>{
  const out=[];
  const durs2=window.player.durations;
  for(let idx=0;idx<20;idx++){
    const st=starts2[idx], dur=durs2[idx];
    const at=(off)=>{window.player.setTime(st+off);return {veil:+window.player.lastVeil.toFixed(3),exp:+window.player.renderer.toneMappingExposure.toFixed(3)};};
    out.push({scene:idx+1,start:at(0.001),in18:at(0.18),mid:at(dur*0.5),out12:at(dur-0.001)});
  }
  // deterministic: same T twice, same veil/exposure
  window.player.setTime(starts2[13]+0.05); const a=[window.player.lastVeil,window.player.renderer.toneMappingExposure];
  window.player.setTime(starts2[13]+0.05); const b=[window.player.lastVeil,window.player.renderer.toneMappingExposure];
  return {rows:out,deterministic:a[0]===b[0]&&a[1]===b[1]};
},starts);
console.log('TRANS',JSON.stringify(trans));
await page.evaluate(()=>{window.player.renderer.render=window.__render;});
fs.mkdirSync('qc101_tmp86',{recursive:true});
for(const [name,T] of [['s13_end',starts[12]+durs[12]-0.02],['s14_start',starts[13]+0.02],['s14_settled',starts[13]+0.6],['s18_start',starts[17]+0.02],['s01_open',0.02]]){
 await page.evaluate(T=>window.player.setTime(T),T);
 const url=await page.evaluate(()=>window.player.renderer.domElement.toDataURL('image/png'));
 fs.writeFileSync(`qc101_tmp86/${name}.png`,Buffer.from(url.split(',')[1],'base64'));
 console.log('rendered',name);}
console.log('PAGEERRORS',errors,'total',acc);
await browser.close();srv.close();
