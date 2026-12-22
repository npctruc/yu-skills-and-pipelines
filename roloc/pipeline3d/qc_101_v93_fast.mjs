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


const fg=await page.evaluate(async(starts2)=>{
 const durs2=window.player.durations; const out=[];
 for(let idx=0;idx<20;idx++){
  const sc=window.player.scenes[idx]; let samples=0,visible=0,worstIntrude=-9,best=null;
  for(let k=0;k<=20;k++){
   window.player.setTime(starts2[idx]+durs2[idx]*k/20);
   sc.scene.traverse(o=>{
     if(Math.abs(o.scale.x-0.8)<0.001 && Math.abs(o.position.z)<0.01 && o.children.length>3){
       const V=o.position.constructor; const pts=[];
       for(const dy of [0,2.0]) for(const dx of [-0.45,0.45]){
         const v=new V(o.position.x+dx*0.8, o.position.y+dy*0.8, o.position.z);
         v.project(window.player.camera); pts.push(v);}
       const xs=pts.map(v=>v.x), ys=pts.map(v=>v.y);
       const rec={k,x:+o.position.x.toFixed(2),ndcX:[+Math.min(...xs).toFixed(2),+Math.max(...xs).toFixed(2)],ndcY:[+Math.min(...ys).toFixed(2),+Math.max(...ys).toFixed(2)]};
       samples++;
       const vis=rec.ndcX[0]<1&&rec.ndcX[1]>-1;
       if(vis){visible++; if(!best||Math.abs((rec.ndcX[0]+rec.ndcX[1])/2)<Math.abs((best.ndcX[0]+best.ndcX[1])/2))best=rec;}
       // intrusion into central band |x|<0.55 (only counts when visible)
       if(vis)worstIntrude=Math.max(worstIntrude,0.55-Math.min(Math.abs(rec.ndcX[0]),Math.abs(rec.ndcX[1])));
     }});
  }
  if(samples)out.push({scene:idx+1,samples,visible,worstIntrude:+worstIntrude.toFixed(2),best});
 }
 return out;
},starts);
console.log('FG',JSON.stringify(fg));
await page.evaluate(()=>{window.player.renderer.render=window.__render;});
fs.mkdirSync('qc101_tmp93',{recursive:true});
for(const f of fg.filter(f=>f.visible>0).slice(0,2)){
 const T=starts[f.scene-1]+durs[f.scene-1]*f.best.k/20;
 await page.evaluate(T=>window.player.setTime(T),T);
 const url=await page.evaluate(()=>window.player.renderer.domElement.toDataURL('image/png'));
 fs.writeFileSync(`qc101_tmp93/s${String(f.scene).padStart(2,'0')}_fg.png`,Buffer.from(url.split(',')[1],'base64'));
 console.log('rendered fg scene',f.scene,'k',f.best.k);}
console.log('PAGEERRORS',errors,'total',acc);
await browser.close();srv.close();
