#!/usr/bin/env python3
"""101 vòng 15: chăn s08 đọc ev.color (hồng) + nâng lên đùi; áo khoác s17 to/cao trùm đầu em bé rõ hơn. Không đổi lời/sfx."""
import json,os
SRC=os.path.dirname(os.path.abspath(__file__)); path=os.path.join(SRC,'episodes/101.json')
ep=json.load(open(path)); by={s['id']:s for s in ep['scenes']}
# s08 blanket: y0.42->0.62 (phủ đùi thay vì ở chân), giữ sign world bằng cách bù signDy
ev=by['s08']['event']; old_y,scale=ev['y'],ev['scale']; ev['y']=0.62
ev['signDy']=round(ev['signDy']-(0.62-old_y)/scale,3)
# s17 jacket: scale0.55->0.68, y1.12->1.22, bù sign
ev=by['s17']['event']; oy,os_=ev['y'],ev['scale']
ev.update({'y':1.22,'scale':0.68})
ev['signX']=round(ev['signX']*os_/0.68,3)
ev['signDy']=round(((oy+ (3.45+ev['signDy'])*os_) -1.22)/0.68-3.45,3)
ev['signScale']=round(ev['signScale']*os_/0.68,3)
json.dump(ep,open(path,'w'),ensure_ascii=False,indent=1)
print('v15 words',sum(len(s['narration'].split()) for s in ep['scenes']))
print('s08',by['s08']['event']); print('s17',by['s17']['event'])
