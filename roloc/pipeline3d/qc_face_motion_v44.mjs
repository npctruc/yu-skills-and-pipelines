import { chromium } from 'playwright-core';
import http from 'http'; import fs from 'fs'; import path from 'path';
const root=process.cwd();
const mime={'.html':'text/html','.js':'text/javascript','.mjs':'text/javascript','.json':'application/json'};
const srv=http.createServer((req,res)=>{const p=path.join(root,decodeURIComponent(req.url.split('?')[0]));
 fs.readFile(p,(e,d)=>{if(e){res.writeHead(404);res.end();}else{res.writeHead(200,{'Content-Type':mime[path.extname(p)]||'application/octet-stream'});res.end(d);}});});
await new Promise(r=>srv.listen(0,r));
const exe=process.env.HOME+'/.cache/ms-playwright/chromium_headless_shell-1255/chrome-headless-shell-linux64/chrome-headless-shell';
const browser=await chromium.launch({executablePath:exe,args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const page=await browser.newPage({viewport:{width:1180,height:1100}});
let errors=0; page.on('pageerror',e=>{errors++;console.log('PAGEERROR',e.message);});
await page.goto(`http://127.0.0.1:${srv.address().port}/play.html`);
await page.waitForFunction(()=>window.ready,null,{timeout:30000});
const report=await page.evaluate(async()=>{
 const {faceTexture,buildCharacter,setFaceState,blinkAt,talkMouthAt}=await import('./character.js');
 document.body.innerHTML=''; document.body.style.background='#222';
 const rows=[['nam smile talk','nam','#f2e6d8','smile','mouth'],['nam sad talk','nam','#f2e6d8','sad','mouth'],
  ['nam determined talk','nam','#f2e6d8','determined','mouth'],['emBe smile talk','emBe','#f8ecdc','smile','mouth'],
  ['ongTu blank talk','ongTu','#eed9b8','blank','mouth'],['linh smile blink','linh','#f6ead9','smile','blink'],
  ['nam shock blink-suppressed','nam','#f2e6d8','shock','blink']];
 const cv=document.createElement('canvas'); cv.width=1140; cv.height=rows.length*150+40; document.body.appendChild(cv);
 const g=cv.getContext('2d'); g.fillStyle='#222'; g.fillRect(0,0,cv.width,cv.height);
 rows.forEach((r,i)=>{ g.fillStyle='#fff'; g.font='bold 19px system-ui'; g.fillText(r[0],8,90+i*150);
  [0,0.25,0.5,0.75,1].forEach((v,j)=>{ const o={kind:r[1]}; o[r[4]]=v;
   const t=faceTexture(r[3],r[2],o); g.fillStyle=r[2]; g.fillRect(300+j*160,20+i*150,140,140);
   g.drawImage(t.image,300+j*160,20+i*150,140,140); }); });
 // numeric acting-timing checks
 const talk=[]; for(let t=0;t<2;t+=1/30) talk.push(talkMouthAt(t,1));
 const ch=buildCharacter('nam','smile');
 setFaceState(ch,'smile',0,0,10.0);
 setFaceState(ch,'shock',0,0,10.033); const shockFadeStart=ch.userData.facePrev.visible;
 setFaceState(ch,'shock',0,0,10.033+0.08); const shockFadeDone=!ch.userData.facePrev.visible;
 setFaceState(ch,'sad',0,0,10.15); setFaceState(ch,'sad',0,0,10.15+0.08);
 const sadMidOpacity=+ch.userData.facePrev.material.opacity.toFixed(3);
 setFaceState(ch,'sad',0,0,10.15+0.34); const sadDone=!ch.userData.facePrev.visible;
 setFaceState(ch,'laugh',0,0,20.0); const cutNoGhost=!ch.userData.facePrev.visible;
 const blinks=[]; for(let t=0;t<12;t+=1/30) blinks.push(blinkAt(t,2));
 return {talkMin:+Math.min(...talk).toFixed(3),talkMax:+Math.max(...talk).toFixed(3),
  talkClosedFrames:talk.filter(v=>v<0.05).length,talkFrames:talk.length,
  shockFadeStart,shockFadeDone,sadMidOpacity,sadDone,cutNoGhost,
  blinkPeak:+Math.max(...blinks).toFixed(3)};
});
await page.waitForTimeout(300);
await page.screenshot({path:'qc_face_v44_motion.png',fullPage:true,timeout:90000});
console.log('PAGEERRORS',errors,JSON.stringify(report));
await browser.close(); srv.close();
