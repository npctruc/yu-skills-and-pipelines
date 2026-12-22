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

// v91 gait: stance-shoe slip speed vs body speed, small dt inside action window
const gait=await page.evaluate(async(starts2)=>{
  const durs2=window.player.durations; const out=[];
  const cases=[[3,'nam',0.3,0.55,2.81,1],[16,'nam',0.26,0.66,1.35,1.25],[10,'linh',0.05,0.3,0.25,1],[17,'emBe',0.02,0.38,0.21,1]];
  for(const [idx,who,at,span,D,amp] of cases){
    const row={scene:idx+1,who,samples:[]};
    for(const q of [0.3,0.5,0.7]){
      const snap=qq=>{
        const t=at+span*(0.12+0.6*qq);
        window.player.setTime(starts2[idx]+durs2[idx]*t);
        const sc=window.player.scenes[idx]; sc.scene.updateMatrixWorld(true);
        const c=sc.chars.find(c=>c.spec.who===who);
        const shoe=k=>{const kn=c.ch.userData[k]; const sh=kn.children[kn.children.length-1];
          const e=sh.matrixWorld.elements; return {x:e[12],y:e[13],z:e[14]};};
        return {body:{x:c.ch.position.x,z:c.ch.position.z},L:shoe('kneeL'),R:shoe('kneeR')};
      };
      const a=snap(q), b=snap(q+0.02), dt=durs2[idx]*span*0.6*0.02;
      const bodyV=Math.hypot(b.body.x-a.body.x,b.body.z-a.body.z)/dt;
      const easeQ=q*q*(3-2*q), phase=D*easeQ/(2*0.26*amp/0.6)*Math.PI*2;
      const cycL=((phase/(Math.PI*2))%1+1)%1, cycR=(cycL+0.5)%1;
      const stance=cycL<0.6&&cycR>=0.6?'L':cycR<0.6&&cycL>=0.6?'R':(a.L.y<=a.R.y?'L':'R');
      const slip=Math.hypot(b[stance].x-a[stance].x,b[stance].z-a[stance].z)/dt;
      row.samples.push({q,bodyV:+bodyV.toFixed(3),stance,slip:+slip.toFixed(3),
        shoeYL:+a.L.y.toFixed(3),shoeYR:+a.R.y.toFixed(3)});
    }
    out.push(row);
  }
  return out;
},starts);
console.log('GAIT',JSON.stringify(gait));
await page.evaluate(()=>{window.player.renderer.render=window.__render;});
fs.mkdirSync('qc101_tmp91',{recursive:true});
for(const [name,T] of [['s04_walk',starts[3]+durs[3]*0.55],['s17_run',starts[16]+durs[16]*0.55]]){
 await page.evaluate(T=>window.player.setTime(T),T);
 const url=await page.evaluate(()=>window.player.renderer.domElement.toDataURL('image/png'));
 fs.writeFileSync(`qc101_tmp91/${name}.png`,Buffer.from(url.split(',')[1],'base64'));
 console.log('rendered',name);}
console.log('PAGEERRORS',errors,'total',acc);
await browser.close();srv.close();
