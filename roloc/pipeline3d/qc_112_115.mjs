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
await page.evaluate(()=>{window.player.renderer.setPixelRatio(0.12);window.player.renderer.shadowMap.enabled=false;});
for(let ep=112;ep<=115;ep++){
  const durs=JSON.parse(fs.readFileSync(`manifest_${ep}.json`,'utf8'))[0].durations;
  const starts=[];let acc=0;for(const d of durs){starts.push(acc);acc+=d;}
  await page.evaluate(async([ep,d])=>{const e=await(await fetch(`episodes/${ep}.json`)).json();window.player.load(e,d);},[ep,durs]);
  await page.evaluate(()=>{window.player.renderer.render=()=>{};});
  let swept=0; const before=errors;
  for(let sc=0;sc<20;sc++)for(const p of [0.05,0.45,0.95]){
    await page.evaluate(T=>window.player.setTime(T),starts[sc]+durs[sc]*p);swept++;}
  console.log(ep,'scenes',durs.length,'total',acc.toFixed(3),'swept',swept,'PAGEERRORS',errors-before);
}
console.log('ALL PAGEERRORS',errors);
await browser.close(); srv.close();
