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
let errors = 0;
page.on('pageerror', e=>{ errors++; console.log('PAGEERROR', e.message); });
await page.goto(`http://127.0.0.1:${srv.address().port}/play.html`);
await page.waitForFunction(()=>window.ready,null,{timeout:30000});
const mans = {};
for (const f of ['manifest_081_090.json','manifest_091_100.json'])
  for (const x of JSON.parse(fs.readFileSync(f,'utf8'))) mans[x.ep] = x.durations;
fs.mkdirSync('/tmp/qc_081_100',{recursive:true});
for (const n of [82,85,90,93,95,100]) {
  const durs = mans[`episodes/${String(n).padStart(3,'0')}.json`];
  await page.evaluate(async ([n,d])=>{ const ep=await (await fetch(`episodes/${String(n).padStart(3,'0')}.json`)).json();
    window.player.renderer.setPixelRatio(0.45); window.player.load(ep,d); }, [n,durs]);
  const starts=[]; let acc=0; for(const d of durs){starts.push(acc);acc+=d;}
  for (const sc of [1,3,10,17,20]) for (const [tag,p] of [['rest',0.05],['action',0.45]]) {
    const T = starts[sc-1]+durs[sc-1]*p;
    await page.evaluate((T)=>window.player.setTime(T), T); await page.waitForTimeout(100);
    await page.evaluate((T)=>window.player.setTime(T), T);
    await page.screenshot({path:`/tmp/qc_081_100/e${n}_s${String(sc).padStart(2,'0')}_${tag}.png`});
  }
  console.log('ep', n, 'done');
}
console.log('PAGEERRORS', errors);
await browser.close(); srv.close();
