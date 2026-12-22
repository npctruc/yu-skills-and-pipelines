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
await page.evaluate(async (d)=>{ const ep=await (await fetch('episodes/076.json')).json(); window.player.renderer.setPixelRatio(0.6); window.player.load(ep,d); }, durs);
// screenshots: scenes 3 (cover), 13 (talk/cheer), 18 (dance/clap) rest/action/rest
const starts=[]; let acc=0; for(const d of durs){starts.push(acc);acc+=d;}
fs.mkdirSync('/tmp/qc_v7audit',{recursive:true});
await page.evaluate(()=>window.player.renderer.setPixelRatio(0.6));
for(const sc of Array.from({length:20},(_,i)=>i+1)) for(const [tag,p] of [['rest1',0.05],['action',0.45],['rest2',0.95]]){
  await page.evaluate((T)=>window.player.setTime(T), starts[sc-1]+durs[sc-1]*p); await page.waitForTimeout(120); await page.evaluate((T)=>window.player.setTime(T), starts[sc-1]+durs[sc-1]*p);
  await page.screenshot({path:`/tmp/qc_v7audit/s${String(sc).padStart(2,'0')}_${tag}.png`});
  console.log('shot',sc,tag); if(sc===999){const u=await page.evaluate(()=>window.player.hud.canvas.toDataURL()); fs.writeFileSync(`/tmp/qc_v7audit/hud_${tag}.png`,Buffer.from(u.split(',')[1],'base64'));}
}
await browser.close(); srv.close();
