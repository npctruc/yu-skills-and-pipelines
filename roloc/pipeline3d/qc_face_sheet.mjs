import { chromium } from 'playwright-core';
import http from 'http'; import fs from 'fs'; import path from 'path';
const root=process.cwd(); const out=process.argv[2]||'qc_face_sheet.png';
const mime={'.html':'text/html','.js':'text/javascript','.mjs':'text/javascript','.json':'application/json'};
const srv=http.createServer((req,res)=>{const p=path.join(root,decodeURIComponent(req.url.split('?')[0]));
 fs.readFile(p,(e,d)=>{if(e){res.writeHead(404);res.end();}else{res.writeHead(200,{'Content-Type':mime[path.extname(p)]||'application/octet-stream'});res.end(d);}});});
await new Promise(r=>srv.listen(0,r));
const exe=process.env.HOME+'/.cache/ms-playwright/chromium_headless_shell-1255/chrome-headless-shell-linux64/chrome-headless-shell';
const browser=await chromium.launch({executablePath:exe,args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const page=await browser.newPage({viewport:{width:1180,height:1600}});
let errors=0; page.on('pageerror',e=>{errors++;console.log('PAGEERROR',e.message);});
await page.goto(`http://127.0.0.1:${srv.address().port}/play.html`);
await page.waitForFunction(()=>window.ready,null,{timeout:30000});
await page.evaluate(async()=>{
 const {faceTexture,buildCharacter,CAST}=await import('./character.js');
 const THREE=await import('three');
 const exprs=['smile','grin','sad','shock','scared','angry','cry','laugh','determined','embarrassed','confused','smug','wink','proud','sleepy','scream','blank','love','dizzy'];
 const casts=[['nam','#f2e6d8'],['linh','#f6ead9'],['me','#f2e6d8'],['ongTu','#eed9b8']];
 document.body.innerHTML=''; document.body.style.background='#222';
 const cv=document.createElement('canvas'); cv.width=1160; cv.height=exprs.length*150+40; document.body.appendChild(cv);
 const g=cv.getContext('2d'); g.fillStyle='#222'; g.fillRect(0,0,cv.width,cv.height);
 g.font='bold 22px system-ui'; g.fillStyle='#fff';
 casts.forEach((c,i)=>g.fillText(c[0],190+i*240,28));
 exprs.forEach((ex,r)=>{
   g.fillStyle='#fff'; g.font='bold 20px system-ui'; g.fillText(ex,8,80+r*150);
   casts.forEach((c,i)=>{ const t=faceTexture(ex,c[1],{kind:c[0]}); g.fillStyle=c[1]; g.fillRect(170+i*240,40+r*150,140,140); g.drawImage(t.image,170+i*240,40+r*150,140,140); });
 });
 // 3D heads: 4 cast x smile/sad/shock, front + 3/4, appended as second canvas image via renderer
 const rend=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});
 rend.setSize(1160,760); rend.setClearColor(0x2a2f45);
 const scene=new THREE.Scene();
 scene.add(new THREE.HemisphereLight(0xffffff,0x445566,1.6));
 const dl=new THREE.DirectionalLight(0xffffff,2.2); dl.position.set(2,4,5); scene.add(dl);
 const cam=new THREE.PerspectiveCamera(32,1160/760,0.1,50); cam.position.set(0,2.35,7.2); cam.lookAt(0,2.25,0);
 const kinds=['nam','linh','me','ongTu']; const ex3=['smile','sad','shock','laugh'];
 ex3.forEach((ex,r)=>kinds.forEach((k,i)=>{
   const ch=buildCharacter(k,ex); ch.position.set(-2.7+i*1.8,1.15-r*0.0,0); ch.scale.setScalar(0.62);
   // stack rows by moving down in world; camera covers y~0.9..3.6, so offset rows in z-groups instead: use y rows
   ch.position.y=2.55-r*1.05; ch.rotation.y=(i%2? -0.55:0.18);
   scene.add(ch);
 }));
 rend.render(scene,cam);
 const img=document.createElement('img'); img.src=rend.domElement.toDataURL(); img.style.display='block';
 document.body.appendChild(img);
 const lab=document.createElement('div'); lab.textContent='3D heads rows: smile/sad/shock/laugh cols nam/linh/me/ongTu (alt 3/4)';
 lab.style.cssText='color:#fff;font:20px system-ui;padding:8px'; document.body.appendChild(lab);
});
await page.waitForTimeout(300);
await page.screenshot({path:out,fullPage:true,timeout:90000});
console.log('PAGEERRORS',errors,'out',out);
await browser.close(); srv.close();
