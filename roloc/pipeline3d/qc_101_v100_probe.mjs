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
 window.player.renderer.setPixelRatio(0.25); window.player.renderer.shadowMap.enabled=false;
 window.player.load(ep,d);
 window.player.hud.mesh.visible=false;},durs);
// v100 probe (role: character-background contrast director): true raster
// measurement. For each scene at 3 times render the frame, then hide the
// main cast (contact blob hidden in both) and render again: pixels that
// change are the cast silhouette, and the second render is the exact
// background behind them. Edge pixels (silhouette px with a non-silhouette
// neighbour 2px away) get dRGB = |char-bg|/441 and dL = luminance gap;
// lowFrac = share of edge px with dRGB<0.12 (silhouette melts into bg).
const out=await page.evaluate((starts2)=>{
  const durs2=window.player.durations, P=window.player;
  const gl=P.renderer.domElement, W=gl.width, H=gl.height;
  const c2=document.createElement('canvas'); c2.width=W; c2.height=H;
  const g2=c2.getContext('2d',{willReadFrequently:true});
  const grab=()=>{ g2.drawImage(gl,0,0); return g2.getImageData(0,0,W,H).data; };
  const lum=(d,i)=>(0.2126*d[i]+0.7152*d[i+1]+0.0722*d[i+2])/255;
  const sat=(d,i)=>{const r=d[i],g=d[i+1],b=d[i+2],mx=Math.max(r,g,b),mn=Math.min(r,g,b);
    return mx===0?0:(mx-mn)/mx;};
  const rows=[];
  P.scenes.forEach((sc,idx)=>{
    let agg=null;
    for(const p of [0.25,0.5,0.75]){
      P.setTime(starts2[idx]+durs2[idx]*p);
      for(const {ch} of sc.chars) if(ch.userData.contactShadow) ch.userData.contactShadow.visible=false;
      P.renderer.render(sc.scene,P.camera);
      const A=grab();
      for(const {ch} of sc.chars) ch.visible=false;
      P.renderer.render(sc.scene,P.camera);
      const B=grab();
      for(const {ch} of sc.chars){ ch.visible=true;
        if(ch.userData.contactShadow) ch.userData.contactShadow.visible=true; }
      const mask=new Uint8Array(W*H);
      for(let i=0;i<W*H;i++){ const j=i*4;
        if(Math.max(Math.abs(A[j]-B[j]),Math.abs(A[j+1]-B[j+1]),Math.abs(A[j+2]-B[j+2]))>12) mask[i]=1; }
      let sil=0,edge=0,low=0,sumD=0,sumDL=0,sumCharL=0,sumBgL=0,sumCharS=0,sumBgS=0,lowHead=0,edgeHead=0;
      // head band = top 30% of silhouette bbox (hair/face vs backdrop)
      let yMin=H,yMax=0;
      for(let y=0;y<H;y++)for(let x=0;x<W;x++) if(mask[y*W+x]){ if(y<yMin)yMin=y; if(y>yMax)yMax=y; }
      const headY=yMin+(yMax-yMin)*0.3;
      for(let y=2;y<H-2;y++)for(let x=2;x<W-2;x++){
        const i=y*W+x; if(!mask[i]) continue; sil++;
        if(mask[i-2]&&mask[i+2]&&mask[i-2*W]&&mask[i+2*W]) continue; // interior
        edge++; const j=i*4;
        const d=Math.hypot(A[j]-B[j],A[j+1]-B[j+1],A[j+2]-B[j+2])/441.7;
        sumD+=d; sumDL+=Math.abs(lum(A,j)-lum(B,j));
        sumCharL+=lum(A,j); sumBgL+=lum(B,j); sumCharS+=sat(A,j); sumBgS+=sat(B,j);
        if(d<0.12) low++;
        if(y<headY){ edgeHead++; if(d<0.12) lowHead++; }
      }
      const r={sil,edge,low,sumD,sumDL,sumCharL,sumBgL,sumCharS,sumBgS,lowHead,edgeHead};
      if(!agg) agg=r; else for(const k in r) agg[k]+=r[k];
    }
    rows.push({scene:idx+1,env:sc.spec.env,chars:sc.chars.map(c=>c.spec.who).join('+'),
      silPx:agg.sil,edgePx:agg.edge,
      lowFrac:+(agg.low/Math.max(1,agg.edge)).toFixed(3),
      headLowFrac:+(agg.lowHead/Math.max(1,agg.edgeHead)).toFixed(3),
      meanDRGB:+(agg.sumD/Math.max(1,agg.edge)).toFixed(3),
      meanDL:+(agg.sumDL/Math.max(1,agg.edge)).toFixed(3),
      charL:+(agg.sumCharL/Math.max(1,agg.edge)).toFixed(3),
      bgL:+(agg.sumBgL/Math.max(1,agg.edge)).toFixed(3),
      charSat:+(agg.sumCharS/Math.max(1,agg.edge)).toFixed(3),
      bgSat:+(agg.sumBgS/Math.max(1,agg.edge)).toFixed(3)});
  });
  return {W,H,rows};
},starts);
console.log('frame',out.W+'x'+out.H,'errors',errors);
for(const r of out.rows) console.log(JSON.stringify(r));
const sorted=[...out.rows].sort((a,b)=>b.lowFrac-a.lowFrac);
console.log('WORST lowFrac',sorted.slice(0,6).map(r=>`s${r.scene} ${r.env} ${r.lowFrac} head ${r.headLowFrac} dRGB ${r.meanDRGB} charL ${r.charL} bgL ${r.bgL}`).join(' | '));
const tot=out.rows.reduce((a,r)=>a+r.lowFrac*r.edgePx,0)/out.rows.reduce((a,r)=>a+r.edgePx,0);
console.log('overall edge-weighted lowFrac',tot.toFixed(3),
  'meanDRGB',(out.rows.reduce((a,r)=>a+r.meanDRGB*r.edgePx,0)/out.rows.reduce((a,r)=>a+r.edgePx,0)).toFixed(3));
await browser.close();srv.close();
