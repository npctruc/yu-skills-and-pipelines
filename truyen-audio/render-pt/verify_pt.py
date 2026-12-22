#!/usr/bin/env python3
import subprocess, json, os, re, sys
BASE=os.path.expanduser('~/workspace/truyen-audio-channel/render-pt')
for i in range(1,6):
    p=f'{BASE}/pt-chap-0{i}.mp4'
    if not os.path.exists(p): print(i,'MISSING'); continue
    j=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',p]))
    v=[s for s in j['streams'] if s['codec_type']=='video'][0]
    a=[s for s in j['streams'] if s['codec_type']=='audio'][0]
    out=subprocess.run(['ffmpeg','-nostats','-i',p,'-vn','-map','0:a','-af','loudnorm=print_format=json','-f','null','-'],
                       capture_output=True,text=True).stderr
    m=re.search(r'\{\s*"input_i".*?\}',out,re.S)
    loud=json.loads(m.group(0)) if m else {}
    print(f"chap{i} dur={float(j['format']['duration']):.2f}s size={int(j['format']['size'])} "
          f"({int(j['format']['size'])/1e6:.1f}MB) {v['width']}x{v['height']} {v['avg_frame_rate']} "
          f"{v['codec_name']} audio={a['codec_name']} {a['sample_rate']}Hz "
          f"I={loud.get('input_i')} LUFS TP={loud.get('input_tp')} LRA={loud.get('input_lra')}")
    # QC frames at 10%, 50%, 90%
    dur=float(j['format']['duration'])
    for tag,frac in [('a',0.1),('b',0.5),('c',0.9)]:
        subprocess.run(['ffmpeg','-y','-v','error','-ss',str(dur*frac),'-i',p,
                        '-frames:v','1',f'{BASE}/qc-chap0{i}-{tag}.jpg'],check=True)
print('qc frames done')
