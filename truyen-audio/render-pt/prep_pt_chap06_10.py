#!/usr/bin/env python3
"""Prep Phong Than chap06-10: crops nhu prep_pt.py (trai 75% rong, phai 75% rong,
giua 75%x80%) + manifest 72 segment/chap, seg=dur/72.
Khac ban chap01-05: panel phang classic-phong-than/panels/chapXX-panel-NN.jpg,
audio HoaiMy audio-chap06-10/downloaded/pt-chap-XX.mp3."""
import json, os, subprocess
from PIL import Image

BASE = os.path.expanduser('~/workspace/truyen-audio-channel')

def probe(p):
    return float(subprocess.check_output(['ffprobe','-v','error','-show_entries',
        'format=duration','-of','csv=p=0',p]).decode().strip())

def prep(chap):
    panels=[f'{BASE}/classic-phong-than/panels/chap{chap:02d}-panel-{i:02d}.jpg'
            for i in range(1,19)]
    for p in panels: assert os.path.exists(p), p
    cropdir=f'{BASE}/render-pt/pt-chap-{chap:02d}-crops'; os.makedirs(cropdir,exist_ok=True)
    audio=f'{BASE}/audio-chap06-10/downloaded/pt-chap-{chap:02d}.mp3'; dur=probe(audio)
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
    mp=f'{BASE}/render-pt/pt-chap-{chap:02d}-manifest.json'
    json.dump(manifest,open(mp,'w'),ensure_ascii=False,indent=1)
    print(f"chap{chap} audio {dur:.2f}s seg {seg}s x72 sum {sum(x['duration'] for x in manifest):.2f} -> {mp}")

if __name__=='__main__':
    for c in range(6,11): prep(c)
