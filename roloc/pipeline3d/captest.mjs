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
const res = await page.evaluate(async () => {
  const canvas = document.querySelector('canvas');
  const out = {};
  let t0 = performance.now();
  for (let f=0; f<5; f++) { window.setTime(f/30);
    await new Promise(r=>canvas.toBlob(r,'image/jpeg',0.85)); }
  out.toBlob5 = performance.now()-t0;
  // webcodecs
  try {
    const chunks=[]; let bytes=0;
    const enc = new VideoEncoder({ output:(c)=>{bytes+=c.byteLength;}, error:(e)=>{out.encErr=e.message;} });
    enc.configure({ codec:'vp8', width:canvas.width, height:canvas.height, bitrate:6_000_000, framerate:30 });
    t0 = performance.now();
    for (let f=0; f<30; f++) { window.setTime(f/30);
      const vf = new VideoFrame(canvas, { timestamp: f*33333 });
      enc.encode(vf, { keyFrame: f===0 }); vf.close(); }
    await enc.flush(); enc.close();
    out.webcodecs30 = performance.now()-t0; out.wcBytes = bytes;
  } catch(e) { out.webcodecsErr = e.message; }
  return out;
});
console.log(JSON.stringify(res));
await browser.close(); srv.close();
