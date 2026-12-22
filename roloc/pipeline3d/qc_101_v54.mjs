import { chromium } from 'playwright-core';
import http from 'http'; import fs from 'fs'; import path from 'path';
const root=process.cwd();
const mime={'.html':'text/html','.js':'text/javascript','.mjs':'text/javascript','.json':'application/json'};
const srv=http.createServer((req,res)=>{const p=path.join(root,decodeURIComponent(req.url.split('?')[0]));
 fs.readFile(p,(e,d)=>{if(e){res.writeHead(404);res.end();}else{res.writeHead(200,{'Content-Type':mime[path.extname(p)]||'application/octet-stream'});res.end(d);}});});
await new Promise(r=>srv.listen(0,r));
const exe=process.env.HOME+'/.cache/ms-playwright/chromium_headless_shell-1255/chrome-headless-shell-linux64/chrome-headless-shell';
const browser=await chromium.launch({executablePath:exe,args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const page=await browser.newPage({viewport:{width:540,height:960}});
let errors=0; page.on('pageerror',e=>{errors++;console.log('PAGEERROR',e.message);});
await page.goto(`http://127.0.0.1:${srv.address().port}/play.html`);
await page.waitForFunction(()=>window.ready,null,{timeout:30000});
const durs=JSON.parse(fs.readFileSync('manifest_101.json','utf8'))[0].durations;
await page.evaluate(async(d)=>{const ep=await(await fetch('episodes/101.json')).json();
 window.player.renderer.setPixelRatio(0.18); window.player.renderer.shadowMap.enabled=false; window.player.load(ep,d); window.player.scenes.forEach(sc=>sc.scene.traverse(o=>{if(o.material)o.material.needsUpdate=true;}));},durs);
const starts=[];let acc=0;for(const d of durs){starts.push(acc);acc+=d;}
fs.mkdirSync('qc101_tmp54full',{recursive:true});
const A=+process.argv[2]||1,B=+process.argv[3]||20;
for(let sc=A;sc<=B;sc++)for(const[tag,p]of[['rest1',0.05],['action',0.45],['rest2',0.95]]){
 const T=starts[sc-1]+durs[sc-1]*p;
 await page.evaluate(T=>window.player.setTime(T),T);await page.waitForTimeout(80);
 await page.evaluate(T=>window.player.setTime(T),T);
 const fn=`qc101_tmp54full/s${String(sc).padStart(2,'0')}_${tag}.png`;
 if(fs.existsSync(fn))continue;
 const url=await page.evaluate(()=>window.player.renderer.domElement.toDataURL('image/png'));
 fs.writeFileSync(fn,Buffer.from(url.split(',')[1],'base64')); console.log(fn);
}
console.log('PAGEERRORS',errors,'total',acc);
await browser.close();srv.close();
