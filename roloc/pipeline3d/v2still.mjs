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
page.on('console',m=>console.log('PAGE',m.text())); page.on('pageerror', e=>console.log('PAGEERROR', e.message));
await page.goto(`http://127.0.0.1:${srv.address().port}/play.html`);
await page.waitForFunction(()=>window.ready,null,{timeout:30000});
const durs=[6.4,6,6,5];
for (const [name,T] of [['market_wide',0.8],['market_prop',2.4],['market_shock',4.0],['market_cry',5.6],
                        ['forest_rain',8.5],['clock_low',13.0],['clock_love',17.2],['sunset_fog',20.5]]) {
  await page.evaluate(async ([d,T])=>{ await window.loadStill('episodes/_v2test.json', d, T); }, [durs,T]);
  await page.screenshot({ path:`/tmp/v2_${name}.png` }); console.log(name,'ok');
}
// backward compat: old ep001
await page.evaluate(async ()=>{ await window.loadStill('episodes/001.json', [7,7,7,7,7,7,7,7,9], 3.0); });
await page.screenshot({ path:'/tmp/v2_old001.png' }); console.log('old001 ok');
await browser.close(); srv.close();
