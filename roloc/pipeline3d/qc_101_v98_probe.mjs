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
await page.evaluate(()=>{window.player.renderer.render=()=>{};});
const out=await page.evaluate((starts2)=>{
 const durs2=window.player.durations, cam=window.player.camera;
 const res={samples:0,headInPill:0,headInSub:0,headInHook:0,offFrame:0,worst:[],faceScrubDiff:0,faceSamples:0,faceWorst:[]};
 const inBox=(x,y,b)=>b&&x>=b.x0&&x<=b.x1&&y>=b.y0&&y<=b.y1;
 for(let idx=0;idx<20;idx++)for(let k=0;k<=20;k++){
   const T=starts2[idx]+durs2[idx]*k/20; window.player.setTime(T);
   const g=window.player.hud.lastGeom; cam.updateMatrixWorld();
   for(const {ch,spec} of window.player.scenes[idx].chars){
     if(!ch.visible) continue;
     const p=ch.position.clone(); p.y+=1.55*(spec.scale??1);
     // head world approx via headG if present
     const hg=ch.userData.headG; if(hg){hg.updateWorldMatrix(true,false); p.setFromMatrixPosition(hg.matrixWorld);}
     const v=p.clone().project(cam); const x=(v.x*0.5+0.5)*720, y=(-v.y*0.5+0.5)*1280;
     res.samples++;
     if(v.z>1||x<0||x>720||y<0||y>1280){res.offFrame++;continue;}
     if(inBox(x,y,g.pill)){res.headInPill++;res.worst.push(['pill',idx+1,+T.toFixed(2),spec.who,Math.round(x),Math.round(y)]);}
     if(inBox(x,y,g.sub)){res.headInSub++;res.worst.push(['sub',idx+1,+T.toFixed(2),spec.who,Math.round(x),Math.round(y)]);}
     if(inBox(x,y,g.hook)){res.headInHook++;res.worst.push(['hook',idx+1,+T.toFixed(2),spec.who,Math.round(x),Math.round(y)]);}
   }
 }
 // face determinism: direct scrub vs sequential approach, faceKey+prevOpacity+exprNow
 const snap=idx=>window.player.scenes[idx].chars.map(({ch,spec})=>[spec.who,ch.userData.faceKey,
   ch.userData.facePrev?.visible?+ch.userData.facePrev.material.opacity.toFixed(3):0,ch.userData.exprNow].join(':'));
 for(let idx=0;idx<20;idx++)for(const p of [0.15,0.35,0.55,0.75,0.95]){
   const T=starts2[idx]+durs2[idx]*p;
   window.player.setTime(Math.max(0,T-3)); window.player.setTime(T); const direct=snap(idx);
   for(let s=T-0.5;s<=T;s+=1/30) window.player.setTime(s);
   const seq=snap(idx); res.faceSamples++;
   direct.forEach((d,i)=>{ if(d!==seq[i]){res.faceScrubDiff++; if(res.faceWorst.length<12)res.faceWorst.push([idx+1,+T.toFixed(2),d,seq[i]]);} });
 }
 res.worst=res.worst.slice(0,20);
 return res;
},starts);
console.log(JSON.stringify(out,null,1),'PAGEERRORS',errors,'total',acc);
await browser.close();srv.close();
