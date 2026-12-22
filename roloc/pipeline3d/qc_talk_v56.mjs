import { chromium } from 'playwright-core';
import http from 'http'; import fs from 'fs'; import path from 'path';
const root=process.cwd();
const mime={'.html':'text/html','.js':'text/javascript','.mjs':'text/javascript','.json':'application/json'};
const srv=http.createServer((req,res)=>{const p=path.join(root,decodeURIComponent(req.url.split('?')[0]));
 fs.readFile(p,(e,d)=>{if(e){res.writeHead(404);res.end();}else{res.writeHead(200,{'Content-Type':mime[path.extname(p)]||'application/octet-stream'});res.end(d);}});});
await new Promise(r=>srv.listen(0,r));
const exe=process.env.HOME+'/.cache/ms-playwright/chromium_headless_shell-1255/chrome-headless-shell-linux64/chrome-headless-shell';
const browser=await chromium.launch({executablePath:exe,args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const page=await browser.newPage({viewport:{width:980,height:900}});
let errors=0; page.on('pageerror',e=>{errors++;console.log('PAGEERROR',e.message);});
await page.goto(`http://127.0.0.1:${srv.address().port}/play.html`);
await page.waitForFunction(()=>window.ready,null,{timeout:60000});
const stats=await page.evaluate(async()=>{
 const {faceTexture,talkMouthAt}=await import('./character.js');
 const exprs=['smile','sad','tender','grin','laugh','determined'];
 const levels=[0,0.25,0.5,0.75,1];
 document.body.innerHTML=''; document.body.style.background='#222';
 const cv=document.createElement('canvas'); cv.width=960; cv.height=exprs.length*150+40; document.body.appendChild(cv);
 const g=cv.getContext('2d'); g.fillStyle='#222'; g.fillRect(0,0,cv.width,cv.height);
 g.font='bold 19px system-ui'; g.fillStyle='#fff';
 levels.forEach((m,i)=>g.fillText('mouth '+m,150+i*160,26));
 exprs.forEach((ex,r)=>{ g.fillStyle='#fff'; g.fillText(ex,8,110+r*150);
   levels.forEach((m,i)=>{ const t=faceTexture(ex,'#f2e6d8',{kind:'nam',mouth:m});
     g.fillStyle='#f2e6d8'; g.fillRect(150+i*160,40+r*150,140,140);
     g.drawImage(t.image,150+i*160,40+r*150,140,140); }); });
 // envelope stats over 30s at 30fps, seeds 1..3
 const out={};
 for(const seed of [1,2,3]){ let closed=0,sum=0,mx=0,n=900;
   for(let i=0;i<n;i++){ const v=talkMouthAt(i/30,seed); if(v<0.04)closed++; sum+=v; mx=Math.max(mx,v); }
   out[seed]={closedFrac:+(closed/n).toFixed(3),mean:+(sum/n).toFixed(3),max:+mx.toFixed(3)}; }
 return out;
});
await page.waitForTimeout(300);
await page.screenshot({path:'qc_talk_v56.png',fullPage:true,timeout:90000});
console.log('STATS',JSON.stringify(stats),'PAGEERRORS',errors);
await browser.close(); srv.close();
