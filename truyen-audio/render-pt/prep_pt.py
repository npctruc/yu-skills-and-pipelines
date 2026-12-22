#!/usr/bin/env python3
"""Prep Phong Than render: crops (geometry nhu render-htst: trai 75% rong,
phai 75% rong, giua 75%x80%) + manifest 72 segment/chap + SRT chap1 can lai.
Chap1: SRT tren Drive la ban toc do cu (363.4s) trong khi wav 281.1s
(pace khop chap2-5). Scale timestamp theo ti le wav/SRT roi snap cue start
ve speech onset (silence_end) gan nhat trong +-0.7s, don dieu tang.
File goc giu nguyen audio-pt/pt-chap-01.srt; ban dung render la
audio-pt/pt-chap-01-aligned.srt."""
import json, os, re, subprocess
from PIL import Image

BASE = os.path.expanduser('~/workspace/truyen-audio-channel')

def probe(p):
    return float(subprocess.check_output(['ffprobe','-v','error','-show_entries',
        'format=duration','-of','csv=p=0',p]).decode().strip())

def ts(sec):
    ms=int(round(max(0,sec)*1000)); h,ms=divmod(ms,3600000); m,ms=divmod(ms,60000); s,ms=divmod(ms,1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

def align_chap1():
    wav=f'{BASE}/audio-pt/pt-chap-01.wav'; srt=f'{BASE}/audio-pt/pt-chap-01.srt'
    cues=[]
    for b in re.split(r'\n\s*\n',open(srt,encoding='utf-8').read().strip()):
        m=re.search(r'(\d+):(\d+):(\d+),(\d+) --> (\d+):(\d+):(\d+),(\d+)\n(.*)',b,re.S)
        if m:
            g=[int(x) for x in m.groups()[:8]]
            cues.append([g[0]*3600+g[1]*60+g[2]+g[3]/1000,
                         g[4]*3600+g[5]*60+g[6]+g[7]/1000,m.group(9).strip()])
    dur=probe(wav); srt_end=cues[-1][1]
    # wav = srt_end+0.3 o chap2-5 (silence cuoi chunk) -> dich srt_end = dur-0.3
    f=(dur-0.3)/srt_end
    out=subprocess.check_output(['ffmpeg','-i',wav,'-af',
        'silencedetect=noise=-40dB:d=0.2','-f','null','-'],
        stderr=subprocess.STDOUT,text=True)
    onsets=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',out)]
    starts=[]; last=-1; snapped=0
    for i,(a,b,t) in enumerate(cues):
        exp=a*f
        if i>0:
            cand=[o for o in onsets if o>last and abs(o-exp)<=0.7]
            if cand:
                exp=min(cand,key=lambda o:abs(o-exp)); snapped+=1
        starts.append(exp); last=exp
    ends=starts[1:]+[dur-0.3]
    path=f'{BASE}/audio-pt/pt-chap-01-aligned.srt'
    with open(path,'w',encoding='utf-8') as fh:
        for i,((a,b,t),s,e) in enumerate(zip(cues,starts,ends),1):
            fh.write(f"{i}\n{ts(s)} --> {ts(max(e,s+0.1))}\n{t}\n\n")
    print(f"chap1 SRT {srt_end:.1f}s -> wav {dur:.1f}s factor {f:.4f} "
          f"cues {len(cues)} snapped {snapped} -> {path}")

def prep(chap):
    panels=sorted(os.listdir(f'{BASE}/classic-phong-than/panels/ch0{chap}'))
    assert len(panels)==18, (chap,len(panels))
    cropdir=f'{BASE}/render-pt/pt-chap-0{chap}-crops'; os.makedirs(cropdir,exist_ok=True)
    audio=f'{BASE}/audio-pt/pt-chap-0{chap}.wav'; dur=probe(audio)
    seg=round(dur/72,3); manifest=[]
    for i,name in enumerate(panels,1):
        p=f'{BASE}/classic-phong-than/panels/ch0{chap}/{name}'
        img=Image.open(p).convert('RGB'); W,H=img.size
        cw=int(W*0.75); ch=int(H*0.8)
        boxes=[(0,0,cw,H),(W-cw,0,W,H),((W-cw)//2,(H-ch)//2,(W-cw)//2+cw,(H-ch)//2+ch)]
        manifest.append({'image':p,'duration':seg})
        for j,box in enumerate(boxes):
            cp=f'{cropdir}/p{i:02d}_crop{j}.jpg'
            img.crop(box).save(cp,quality=92)
            manifest.append({'image':cp,'duration':seg})
    manifest[-1]['duration']=round(dur-seg*71,3)
    mp=f'{BASE}/render-pt/pt-chap-0{chap}-manifest.json'
    json.dump(manifest,open(mp,'w'),ensure_ascii=False,indent=1)
    print(f"chap{chap} audio {dur:.2f}s seg {seg}s x72 sum {sum(x['duration'] for x in manifest):.2f} -> {mp}")

if __name__=='__main__':
    align_chap1()
    for c in range(1,6): prep(c)
