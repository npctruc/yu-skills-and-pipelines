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
 window.player.renderer.setPixelRatio(0.25); window.player.load(ep,d);
 window.__envs=ep.scenes.map(s=>s.env);},durs);
for(let sc=1;sc<=20;sc++){
 const T=starts[sc-1]+durs[sc-1]*0.45;
 const st=await page.evaluate(([T,si])=>{
  window.player.setTime(T);
  const src=window.player.renderer.domElement;
  const cv=document.createElement('canvas'); cv.width=src.width; cv.height=src.height;
  const g=cv.getContext('2d'); g.drawImage(src,0,0);
  const d=g.getImageData(0,0,cv.width,cv.height).data;
  const lum=[]; let sat=0,crush=0,clip=0,nearBlack=0;
  for(let i=0;i<d.length;i+=4){const r=d[i],gg=d[i+1],b=d[i+2];
   const L=0.2126*r+0.7152*gg+0.0722*b; lum.push(L);
   const mx=Math.max(r,gg,b),mn=Math.min(r,gg,b); sat+=mx? (mx-mn)/mx:0;
   if(L<12)crush++; if(L>243)clip++; if(L<32)nearBlack++;}
  lum.sort((a,b)=>a-b); const n=lum.length;
  const mean=lum.reduce((a,b)=>a+b,0)/n;
  return {env:window.__envs[si],mean:+mean.toFixed(1),
   p5:+lum[Math.floor(n*0.05)].toFixed(0),p50:+lum[Math.floor(n*0.5)].toFixed(0),p95:+lum[Math.floor(n*0.95)].toFixed(0),
   crush:+(100*crush/n).toFixed(2),clip:+(100*clip/n).toFixed(2),nearBlack:+(100*nearBlack/n).toFixed(1),
   sat:+(sat/n).toFixed(3),exp:window.player.renderer.toneMappingExposure};
 },[T,sc-1]);
 console.log('s'+String(sc).padStart(2,'0'),JSON.stringify(st));
}
console.log('PAGEERRORS',errors);
await browser.close();srv.close();
