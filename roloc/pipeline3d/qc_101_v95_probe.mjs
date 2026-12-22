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
await page.evaluate(async(d)=>{const ep=await(await fetch('episodes/101.json')).json();
 window.player.renderer.setPixelRatio(0.12); window.player.renderer.shadowMap.enabled=false;
 window.player.load(ep,d);
 window.__render=window.player.renderer.render.bind(window.player.renderer);
 window.player.renderer.render=()=>{};},durs);
// walk/run mid-action times (camera target moving)
const Ts=[10.68,31.48,39.75,57.36,63.48,89.07,106.02,123.85,131.49,143.65,148.55,160.18];
const out=await page.evaluate((Ts)=>{
  const cam=()=>{const c=window.player.camera;return [c.position.x,c.position.y,c.position.z];};
  const dist=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1],a[2]-b[2]);
  const rows=[];
  for(const T of Ts){
    window.player.setTime(T); const direct=cam();          // scrub straight here
    window.player.setTime(T-1/30); window.player.setTime(T); const seq=cam(); // sequential render
    window.player.setTime(T); const again=cam();           // same T twice
    rows.push({T,direct:direct.map(v=>+v.toFixed(3)),seq:seq.map(v=>+v.toFixed(3)),
      dDirectSeq:+dist(direct,seq).toFixed(4),dSeqAgain:+dist(seq,again).toFixed(4)});
  }
  return rows;
},Ts);
console.log(JSON.stringify(out,null,1));
console.log('PAGEERRORS',errors);
await browser.close();srv.close();
