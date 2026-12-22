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
// v90 gate continuity: every market scene has gate; panels parked open except s16 closes
const gate=await page.evaluate(async(starts2)=>{
  const durs2=window.player.durations; const out=[];
  const marketIdx=[0,2,4,8,12,15,19];
  for(const idx of marketIdx){
    const row={scene:idx+1};
    for(const [label,p] of [['early',0.05],['late',0.95]]){
      window.player.setTime(starts2[idx]+durs2[idx]*p);
      const g=window.player.scenes[idx].scene.userData.marketGate;
      row[label]=g?{left:+g.left.position.x.toFixed(3),right:+g.right.position.x.toFixed(3),
        children:g.group.children.length}:null;
    }
    out.push(row);
  }
  // non-market scene must have no gate
  window.player.setTime(starts2[1]+durs2[1]*0.5);
  const s02gate=!!window.player.scenes[1].scene.userData.marketGate;
  return {out,s02gate};
},starts);
console.log('GATE',JSON.stringify(gate));
const signInfo=await page.evaluate(async(starts2)=>{
  const durs2=window.player.durations; const out=[];
  for(const idx of [0,2,4,8,12,15,19]){
    window.player.setTime(starts2[idx]+durs2[idx]*0.5);
    const g=window.player.scenes[idx].scene.userData.marketSign;
    out.push(g?{scene:idx+1,children:g.children.length,
      parts:g.children.map(c=>[+c.position.x.toFixed(2),+c.position.y.toFixed(2),+c.position.z.toFixed(2)])}:null);
  }
  window.player.setTime(starts2[1]+durs2[1]*0.5);
  return {out,s02sign:!!window.player.scenes[1].scene.userData.marketSign};
},starts);
console.log('SIGN',JSON.stringify(signInfo));

// v92 facing continuity: sample every walk/run/turn seg at 30fps, max |dyaw|/frame
const facing=await page.evaluate(async(starts2)=>{
  const durs2=window.player.durations; const out=[];
  const norm=a=>{while(a>Math.PI)a-=Math.PI*2;while(a<-Math.PI)a+=Math.PI*2;return a;};
  for(let idx=0;idx<20;idx++){
    const sc=window.player.scenes[idx];
    for(const c of sc.chars){
      let bx=c.spec.x??0,bz=c.spec.z??0,bry=c.spec.ry??0;
      for(const a of c.spec.actions||[]){
        if(['walk','run','sneak','march','turn'].includes(a.action)){
          const at=a.at??0, span=a.span??0.3;
          let prev=null,maxD=0,yawStart=null,yawMid=null,yawEnd=null;
          const t0=Math.max(0,at-0.02), t1=Math.min(1,at+span+0.05);
          for(let tt=t0;tt<=t1;tt+=1/(30*durs2[idx])){
            window.player.setTime(starts2[idx]+durs2[idx]*tt);
            const y=c.ch.rotation.y;
            if(yawStart===null)yawStart=y;
            if(prev!==null)maxD=Math.max(maxD,Math.abs(norm(y-prev)));
            prev=y; yawEnd=y;
          }
          const tMid=at+span*(0.12+0.6*0.5);
          window.player.setTime(starts2[idx]+durs2[idx]*tMid); yawMid=c.ch.rotation.y;
          const travel=a.action==='turn'?null:Math.atan2((a.toX??bx)-bx,(a.toZ??bz)-bz);
          out.push({scene:idx+1,who:c.spec.who,act:a.action,maxFrame:+maxD.toFixed(4),
            yawStart:+yawStart.toFixed(3),baseRy:+bry.toFixed(3),
            yawMid:+yawMid.toFixed(3),travel:travel===null?null:+travel.toFixed(3),
            yawEnd:+yawEnd.toFixed(3),endRy:a.endRy??a.toRy??null});
        }
        if(['walk','run','sneak','march'].includes(a.action)){bry=a.endRy??bry;bx=a.toX??bx;bz=a.toZ??bz;}
        else if(a.action==='turn')bry=a.toRy??bry;
        else if(a.endRy!==undefined)bry=a.endRy;
      }
    }
  }
  return out;
},starts);
console.log('FACING',JSON.stringify(facing));
console.log('FACING_MAX_FRAME',Math.max(...facing.map(f=>f.maxFrame)));
await page.evaluate(()=>{window.player.renderer.render=window.__render;});
fs.mkdirSync('qc101_tmp92',{recursive:true});
for(const [name,T] of [['s04_turnin',starts[3]+durs[3]*0.42],['s04_arrive',starts[3]+durs[3]*0.80]]){
 await page.evaluate(T=>window.player.setTime(T),T);
 const url=await page.evaluate(()=>window.player.renderer.domElement.toDataURL('image/png'));
 fs.writeFileSync(`qc101_tmp92/${name}.png`,Buffer.from(url.split(',')[1],'base64'));
 console.log('rendered',name);}
console.log('PAGEERRORS',errors,'total',acc);
await browser.close();srv.close();
