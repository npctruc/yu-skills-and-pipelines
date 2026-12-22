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
// v88 continuity determinism: texStone hash twice + star Points s11 vs s12 + rebuild hash
const det=await page.evaluate(async(starts2)=>{
  const envs=await import('./envs.js');
  const h=async str=>{const b=await crypto.subtle.digest('SHA-256',new TextEncoder().encode(str));return [...new Uint8Array(b)].map(x=>x.toString(16).padStart(2,'0')).join('').slice(0,16);};
  const t1=envs.texStone(), t2=envs.texStone();
  const stone1=await h(t1.image.toDataURL()), stone2=await h(t2.image.toDataURL());
  const w1=await h(envs.texWood().image.toDataURL()), w2=await h(envs.texWood().image.toDataURL());
  const starHash=async idx=>{let out=[];window.player.scenes[idx].scene.traverse(o=>{if(o.isPoints)out.push([...o.geometry.attributes.position.array].map(v=>v.toFixed(4)).join(','));});return {n:out.length,hash:await h(out.join('|'))};};
  const durs2=window.player.durations;
  window.player.setTime(starts2[10]+durs2[10]*0.5); const s11=await starHash(10);
  window.player.setTime(starts2[11]+durs2[11]*0.5); const s12=await starHash(11);
  window.player.setTime(starts2[0]+durs2[0]*0.5); const s01=await starHash(0);
  return {stone1,stone2,stoneSame:stone1===stone2,woodSame:w1===w2,s11,s12,starsSame:s11.hash===s12.hash,s01};
},starts);
console.log('DET',JSON.stringify(det));
await page.evaluate(()=>{window.player.renderer.render=window.__render;});
fs.mkdirSync('qc101_tmp88',{recursive:true});
for(const [name,T] of [['s11_bus',starts[10]+durs[10]*0.5],['s12_bus',starts[11]+durs[11]*0.5],['s01_market',starts[0]+durs[0]*0.5],['s14_rain',starts[13]+durs[13]*0.5]]){
 await page.evaluate(T=>window.player.setTime(T),T);
 const url=await page.evaluate(()=>window.player.renderer.domElement.toDataURL('image/png'));
 fs.writeFileSync(`qc101_tmp88/${name}.png`,Buffer.from(url.split(',')[1],'base64'));
 console.log('rendered',name);}
console.log('PAGEERRORS',errors,'total',acc);
await browser.close();srv.close();
