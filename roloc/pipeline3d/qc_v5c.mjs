import { chromium } from 'playwright-core';
import http from 'http'; import fs from 'fs'; import path from 'path';
const root = process.cwd();
const mime = {'.html':'text/html','.js':'text/javascript','.mjs':'text/javascript','.json':'application/json'};
const srv = http.createServer((req,res)=>{ const p=path.join(root,decodeURIComponent(req.url.split('?')[0]));
  fs.readFile(p,(e,d)=>{ if(e){res.writeHead(404);res.end();} else {res.writeHead(200,{'Content-Type':mime[path.extname(p)]||'application/octet-stream'});res.end(d);} }); });
await new Promise(r=>srv.listen(0,r));
const exe = process.env.HOME+'/.cache/ms-playwright/chromium_headless_shell-1255/chrome-headless-shell-linux64/chrome-headless-shell';
const browser = await chromium.launch({ executablePath: exe, args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'] });
const page = await browser.newPage({ viewport:{width:720,height:1280} });
page.on('pageerror', e=>console.log('PAGEERROR', e.message));
await page.goto(`http://127.0.0.1:${srv.address().port}/play.html`);
await page.waitForFunction(()=>window.ready,null,{timeout:30000});
const manifest = JSON.parse(fs.readFileSync('manifest_076_visualfix.json','utf8'));
const durs = manifest[0].durations;
await page.evaluate(async (d)=>{ const ep=await (await fetch('episodes/076.json')).json(); window.player.renderer.setPixelRatio(0.25); window.player.load(ep,d); }, durs);
// numeric pose sampling, all scenes
const rows = await page.evaluate((durs)=>{
  const nodes=['body','torso','headG','armL','armR','elbowL','elbowR','legL','legR','kneeL','kneeR'];
  const starts=[]; let a=0; for(const d of durs){starts.push(a);a+=d;}
  const vec=(idx)=>{ const out=[]; for(const c of window.player.scenes[idx].chars){
    out.push(c.ch.position.x,c.ch.position.y,c.ch.position.z,c.ch.rotation.y);
    for(const n of nodes){const u=c.ch.userData[n]; out.push(...u.position.toArray(),u.rotation.x,u.rotation.y,u.rotation.z,...u.scale.toArray());}
  } return out; };
  const delta=(x,y)=>Math.max(...x.map((v,i)=>Math.abs(v-y[i])));
  const ps=[0.03,0.09,0.45,0.90,0.97];
  return durs.map((dur,idx)=>{
    const vs=ps.map(p=>{ window.player.setTime(starts[idx]+dur*p); return vec(idx); });
    return { scene:idx+1,
      restBefore:delta(vs[0],vs[1]), restAfter:delta(vs[3],vs[4]),
      actionRange:delta(vs[1],vs[2]), settleStep:delta(vs[2],vs[3]) };
  });
}, durs);
console.table(rows.map(r=>({scene:r.scene,restBefore:+r.restBefore.toFixed(5),restAfter:+r.restAfter.toFixed(5),
  actionRange:+r.actionRange.toFixed(3),settleStep:+r.settleStep.toFixed(3)})));
const maxRest=Math.max(...rows.flatMap(r=>[r.restBefore,r.restAfter]));
console.log('MAX_REST_DELTA',maxRest);
// screenshots: scenes 3 (cover), 13 (talk/cheer), 18 (dance/clap) rest/action/rest
const starts=[]; let acc=0; for(const d of durs){starts.push(acc);acc+=d;}
fs.mkdirSync('/tmp/qc_v5c',{recursive:true});
await page.evaluate(()=>window.player.renderer.setPixelRatio(0.5));
for(const sc of [3,6,16,17]) for(const [tag,p] of [['rest1',0.05],['action',0.45],['rest2',0.95]]){
  await page.evaluate((T)=>window.player.setTime(T), starts[sc-1]+durs[sc-1]*p);
  await page.screenshot({path:`/tmp/qc_v5c/s${String(sc).padStart(2,'0')}_${tag}.png`});
  console.log('shot',sc,tag);
}
await browser.close(); srv.close();
