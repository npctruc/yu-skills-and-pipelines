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
 window.player.load(ep,d);
 window.__render=window.player.renderer.render.bind(window.player.renderer);
 window.player.renderer.render=()=>{};},durs);
// every scene, 9 samples: eyeline (head+torso yaw/pitch of every char)
// must be a pure function of T: scrub-straight == sequential == repeat.
const out=await page.evaluate((starts2)=>{
  const durs2=window.player.durations;
  const snap=(idx)=>window.player.scenes[idx].chars.map(({ch,spec})=>[
    spec.who, ch.userData.headG.rotation.y, ch.userData.headG.rotation.x,
    ch.userData.torso.rotation.y, ch.position.x, ch.position.z]);
  let samples=0, badDirect=0, badAgain=0, maxDirect=0, maxAgain=0; const worst=[]; const byKey={};
  for(let idx=0;idx<20;idx++) for(let k=1;k<=9;k++){
    const T=starts2[idx]+durs2[idx]*k/10; samples++;
    window.player.setTime(T-2.0);            // park cast somewhere else first
    window.player.setTime(T); const direct=snap(idx);
    window.player.setTime(T-1/30); window.player.setTime(T); const seq=snap(idx);
    window.player.setTime(T); const again=snap(idx);
    for(let c=0;c<direct.length;c++) for(let f=1;f<=3;f++){
      const dd=Math.abs(direct[c][f]-seq[c][f]), da=Math.abs(seq[c][f]-again[c][f]);
      if(dd>1e-9){badDirect++; const kk=(idx+1)+':'+direct[c][0]+':f'+f; byKey[kk]=Math.max(byKey[kk]||0,+dd.toFixed(4)); if(dd>maxDirect){maxDirect=dd; worst.length=0;
        worst.push({scene:idx+1,who:direct[c][0],field:f,T:+T.toFixed(2),d:+dd.toFixed(4)});}}
      if(da>1e-9){badAgain++; maxAgain=Math.max(maxAgain,da);}
    }
  }
  return {samples,badDirect,badAgain,maxDirect:+maxDirect.toFixed(5),
          maxAgain:+maxAgain.toFixed(5),worst,byKey};
},starts);
console.log('EYEDET',JSON.stringify(out));
console.log('PAGEERRORS',errors);
await browser.close();srv.close();
