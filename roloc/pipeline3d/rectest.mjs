import { chromium } from 'playwright-core';
import http from 'http'; import fs from 'fs'; import path from 'path';
const root = process.cwd();
const mime = {'.html':'text/html','.js':'text/javascript','.json':'application/json'};
const srv = http.createServer((req,res)=>{ const p=path.join(root,decodeURIComponent(req.url.split('?')[0]));
  fs.readFile(p,(e,d)=>{ if(e){res.writeHead(404);res.end();} else {res.writeHead(200,{'Content-Type':mime[path.extname(p)]||'application/octet-stream'});res.end(d);} }); });
await new Promise(r=>srv.listen(0,r));
const exe = process.env.HOME+'/.cache/ms-playwright/chromium_headless_shell-1255/chrome-headless-shell-linux64/chrome-headless-shell';
const browser = await chromium.launch({ executablePath: exe, args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'] });
const page = await browser.newPage({ viewport:{width:720,height:1280} });
await page.goto(`http://127.0.0.1:${srv.address().port}/preview.html`);
await page.waitForFunction(()=>window.ready,null,{timeout:30000});
const t0 = Date.now();
const b64 = await page.evaluate(async () => {
  const canvas = document.querySelector('canvas');
  const stream = canvas.captureStream(0);
  const track = stream.getVideoTracks()[0];
  const rec = new MediaRecorder(stream, { mimeType:'video/webm;codecs=vp8', videoBitsPerSecond: 8_000_000 });
  const chunks = []; rec.ondataavailable = e => chunks.push(e.data);
  const done = new Promise(r => rec.onstop = r);
  rec.start();
  for (let f = 0; f < 150; f++) {
    window.setTime(f / 30);
    track.requestFrame();
    await new Promise(r => setTimeout(r, 33));
  }
  rec.stop(); await done;
  const buf = await new Blob(chunks).arrayBuffer();
  let s = ''; const u8 = new Uint8Array(buf);
  for (let i = 0; i < u8.length; i += 32768) s += String.fromCharCode(...u8.subarray(i, i+32768));
  return btoa(s);
});
fs.writeFileSync('/tmp/rectest.webm', Buffer.from(b64, 'base64'));
console.log('90 frames in', Date.now()-t0, 'ms');
await browser.close(); srv.close();
