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
console.log('GATE s02gate',gate.s02gate,'market',gate.out.length);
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
console.log('SIGN s02sign',signInfo.s02sign,'market',signInfo.out.filter(Boolean).length);


const pill=await page.evaluate(async(starts2)=>{
 const durs2=window.player.durations; const out={};
 // s01 hook fade: pill y continuity at 60fps across whole scene
 let prev=null,maxStep=0,ys=[];
 for(let T=0;T<durs2[0];T+=1/60){ window.player.setTime(T);
   const g=window.player.hud.lastGeom; if(g.pill){ if(prev!==null)maxStep=Math.max(maxStep,Math.abs(g.pill.y0-prev)); prev=g.pill.y0; ys.push(+g.pill.y0.toFixed(1)); } }
 out.s01={maxStep:+maxStep.toFixed(2),yMin:Math.min(...ys),yMax:Math.max(...ys),samples:ys.length};
 // delta scenes: glyph top vs pill bottom over pop window
 out.delta=[];
 for(const idx of [3,4,6,8,9,12,17]){
   let minGap=1e9,seen=0;
   for(let k=0;k<=60;k++){ window.player.setTime(starts2[idx]+durs2[idx]*(0.1+0.8*k/60));
     const g=window.player.hud.lastGeom;
     if(g.delta&&g.pill&&g.delta.alpha>0.05){seen++;minGap=Math.min(minGap,g.delta.top-g.pill.y1);} }
   out.delta.push({scene:idx+1,seen,minGap:+minGap.toFixed(1)});
 }
 // pill box every scene mid: safe zone x<=628,y>=100
 out.boxes=[];
 for(let idx=0;idx<20;idx++){ window.player.setTime(starts2[idx]+durs2[idx]*0.5);
   const g=window.player.hud.lastGeom; out.boxes.push(g.pill?[g.pill.x0,g.pill.x1,+g.pill.y0.toFixed(1),+g.pill.y1.toFixed(1)]:null); }
 return out;
},starts);
console.log('PILL',JSON.stringify(pill));
const camDet=await page.evaluate((Ts)=>{
  const cam=()=>{const c=window.player.camera;return [c.position.x,c.position.y,c.position.z,c.fov];};
  const dist=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1],a[2]-b[2]);
  let maxD=0,maxA=0;
  for(const T of Ts){
    window.player.setTime(T); const direct=cam();
    window.player.setTime(T-1/30); window.player.setTime(T); const seq=cam();
    window.player.setTime(T); const again=cam();
    maxD=Math.max(maxD,dist(direct,seq)); maxA=Math.max(maxA,dist(seq,again));
    if(Math.abs(direct[3]-seq[3])>1e-9) maxD=99;
  }
  return {samples:Ts.length,maxDirectSeq:+maxD.toFixed(6),maxSeqAgain:+maxA.toFixed(6)};
},[10.68,31.48,39.75,57.36,63.48,89.07,106.02,123.85,131.49,143.65,148.55,160.18]);
console.log('CAMDET',JSON.stringify(camDet));

const shadow=await page.evaluate((starts2)=>{
  const durs2=window.player.durations; const rows=[]; let badDir=0,checked=0;
  window.player.scenes.forEach((sc,idx)=>{
    window.player.setTime(starts2[idx]+durs2[idx]*0.5);
    const lights=[]; sc.scene.traverse(o=>{ if(o.isLight&&o.castShadow){
      const wp=o.getWorldPosition(o.position.clone());
      lights.push({type:o.isDirectionalLight?'dir':'point',pos:[wp.x,wp.y,wp.z].map(v=>+v.toFixed(2)),
        bias:o.shadow.bias,normalBias:o.shadow.normalBias,
        near:o.shadow.camera.near,far:o.shadow.camera.far});}});
    const chars=sc.chars.map(({ch,spec})=>{const sh=ch.userData.contactShadow,info=ch.userData.shadowInfo;
      const ry=ch.rotation.y;
      const wx=(sh.position.x*Math.cos(ry)+sh.position.z*Math.sin(ry))*ch.scale.x;
      const wz=(-sh.position.x*Math.sin(ry)+sh.position.z*Math.cos(ry))*ch.scale.z;
      // long-axis world direction from blob matrix
      sh.updateWorldMatrix(true,false);
      const e=sh.matrixWorld.elements; const axw=[e[0],e[2]]; const al=Math.hypot(axw[0],axw[1])||1;
      const dot=(axw[0]/al)*info.ax+(axw[1]/al)*info.az;
      const offDot=(wx*info.ax+wz*info.az)/(Math.hypot(wx,wz)||1);
      checked++; if(Math.abs(dot)<0.999||offDot<0.999) badDir++;
      return {who:spec.who,away:[+info.ax.toFixed(2),+info.az.toFixed(2)],cot:+info.cot.toFixed(2),
        stretch:+info.stretch.toFixed(2),off:[+wx.toFixed(3),+wz.toFixed(3)],
        scale:[+sh.scale.x.toFixed(2),+sh.scale.y.toFixed(2)],opacity:+sh.material.opacity.toFixed(3),
        axisDot:+dot.toFixed(4),offDot:+offDot.toFixed(4)};});
    rows.push({scene:idx+1,env:sc.spec.env,lights,chars});
  });
  return {checked,badDir,rows};
},starts);
console.log('SHADOW checked',shadow.checked,'badDir',shadow.badDir);

const faceDet=await page.evaluate((starts2)=>{
 const durs2=window.player.durations;
 const snap=idx=>window.player.scenes[idx].chars.map(({ch,spec})=>[spec.who,ch.userData.faceKey,
   ch.userData.facePrev?.visible?+ch.userData.facePrev.material.opacity.toFixed(3):0,ch.userData.exprNow].join(':'));
 let samples=0,diff=0;const worst=[];
 const Ts=[];
 for(let idx=0;idx<20;idx++)for(const p of [0.1,0.3,0.5,0.7,0.9])Ts.push([idx,starts2[idx]+durs2[idx]*p]);
 // dense around every authored exprAt boundary
 window.player.scenes.forEach((sc,idx)=>{for(const {spec} of sc.chars)if(spec.exprAt)
   for(const d of [0.02,0.06,0.12,0.2,0.35])Ts.push([idx,starts2[idx]+spec.exprAt*durs2[idx]+d]);});
 for(const [idx,T] of Ts){
   window.player.setTime(Math.max(0,T-3)); window.player.setTime(T); const direct=snap(idx);
   for(let s2=T-0.5;s2<=T;s2+=1/30) window.player.setTime(s2);
   window.player.setTime(T); const seq=snap(idx);
   window.player.setTime(T); const again=snap(idx);
   samples++;
   direct.forEach((d,i)=>{ if(d!==seq[i]||d!==again[i]){diff++; if(worst.length<10)worst.push([idx+1,+T.toFixed(2),d,seq[i],again[i]]);} });
 }
 return {samples,diff,worst};
},starts);
console.log('FACEDET',JSON.stringify(faceDet));
const signTex=await page.evaluate(()=>{
  let n=0,px=0,badAniso=0,minW=1e9,maxW=0; const seen=new Set();
  window.player.scenes.forEach(sc=>sc.scene.traverse(o=>{
    if(o.userData.signTex&&!seen.has(o)){seen.add(o);n++;
      px+=o.userData.signTex[0]*o.userData.signTex[1];
      if(o.material.map.anisotropy!==16)badAniso++;
      minW=Math.min(minW,o.userData.signTex[0]);maxW=Math.max(maxW,o.userData.signTex[0]);}}));
  return {planes:n,megapx:+(px/1e6).toFixed(2),badAniso,minW,maxW};});
console.log('SIGNTEX',JSON.stringify(signTex));
// v100 contrast rig: rim (non-shadow directional) intensity per scene
const rimInfo=await page.evaluate(()=>{
  return window.player.scenes.map((sc,idx)=>{
    const rims=[]; sc.scene.traverse(o=>{ if(o.isDirectionalLight&&!o.castShadow)
      rims.push(+o.intensity.toFixed(3)); });
    return {scene:idx+1,env:sc.spec.env,rims}; });});
console.log('RIM',JSON.stringify(rimInfo));
await page.evaluate(()=>{window.player.renderer.render=window.__render;});
fs.mkdirSync('qc101_tmp100',{recursive:true});
for(const [name,T] of [['s02_room',starts[1]+durs[1]*0.5],['s04_day',31.48]]){
 await page.evaluate(T=>window.player.setTime(T),T);
 const url=await page.evaluate(()=>window.player.renderer.domElement.toDataURL('image/png'));
 fs.writeFileSync(`qc101_tmp100/${name}.png`,Buffer.from(url.split(',')[1],'base64'));
 console.log('rendered',name);}
console.log('PAGEERRORS',errors,'total',acc);
await browser.close();srv.close();
