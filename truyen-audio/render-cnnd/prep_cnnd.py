#!/usr/bin/env python3
"""Prep CNND chap06-10: crops trai 75% rong / phai 75% / giua 75%x80%
(nhu render-pt/prep_pt.py) + manifest 72 segment/chap, segment=duration/72."""
import json, os, subprocess
from PIL import Image
BASE = os.path.expanduser('~/workspace/truyen-audio-channel')
def probe(p):
    return float(subprocess.check_output(['ffprobe','-v','error','-show_entries',
        'format=duration','-of','csv=p=0',p]).decode().strip())
def prep(chap):
    panels=[f'{BASE}/chu-nhan-nghia-dia/panels/chap{chap:02d}-panel-{i:02d}.jpg' for i in range(1,19)]
    for p in panels: assert os.path.exists(p), p
    cropdir=f'{BASE}/render-cnnd/cnnd-chap-{chap:02d}-crops'; os.makedirs(cropdir,exist_ok=True)
    audio=f'{BASE}/audio-chap06-10/downloaded/cnnd-chap-{chap:02d}.mp3'; dur=probe(audio)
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
    mp=f'{BASE}/render-cnnd/cnnd-chap-{chap:02d}-manifest.json'
    json.dump(manifest,open(mp,'w'),ensure_ascii=False,indent=1)
    print(f"chap{chap:02d} audio {dur:.3f}s seg {seg}s x72 sum {sum(x['duration'] for x in manifest):.3f} panels {len(panels)} -> {mp}")
if __name__=='__main__':
    for c in range(6,11): prep(c)
