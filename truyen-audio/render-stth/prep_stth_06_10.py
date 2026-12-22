#!/usr/bin/env python3
"""Prep STTH chap06-10: 18 panel/chap (chapXX-panel-01..18) -> full + crop trai75/phai75/giua75x80 =72 seg/chap, nhu render-pt/prep_pt.py."""
import json, os, subprocess
from PIL import Image
BASE=os.path.expanduser('~/workspace/truyen-audio-channel')
def probe(p): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]).decode().strip())
for chap in range(6,11):
    c=f'{chap:02d}'
    panels=[f'{BASE}/sung-thu-tien-hoa/panels/chap{c}-panel-{i:02d}.png' for i in range(1,19)]
    assert all(os.path.exists(p) for p in panels), panels
    cropdir=f'{BASE}/render-stth/stth-chap-{c}-crops'; os.makedirs(cropdir,exist_ok=True)
    audio=f'{BASE}/audio-chap06-10/downloaded/stth-chap-{c}.wav'; dur=probe(audio)
    seg=round(dur/72,3); manifest=[]
    for i,p in enumerate(panels,1):
        img=Image.open(p).convert('RGB'); W,H=img.size
        cw=int(W*0.75); ch=int(H*0.8)
        boxes=[(0,0,cw,H),(W-cw,0,W,H),((W-cw)//2,(H-ch)//2,(W-cw)//2+cw,(H-ch)//2+ch)]
        manifest.append({'image':p,'duration':seg})
        for j,box in enumerate(boxes):
            cp=f'{cropdir}/p{i:02d}_crop{j}.jpg'
            img.crop(box).save(cp,quality=92)
            manifest.append({'image':cp,'duration':seg})
    manifest[-1]['duration']=round(dur-seg*71,3)
    assert len(manifest)==72
    mp=f'{BASE}/render-stth/stth-chap-{c}-manifest.json'
    json.dump(manifest,open(mp,'w'),ensure_ascii=False,indent=1)
    print(f"chap{c} panels18 audio {dur:.2f}s seg {seg}s x72 sum {sum(x['duration'] for x in manifest):.2f} -> {mp}")
