#!/usr/bin/env python3
"""101 visualfix chuẩn v7: shots đa dạng, phụ đề thoại, crowd<=1, không crop, mặt 3/4."""
import json, os, re
SRC = os.path.dirname(os.path.abspath(__file__))
PATTERNS = [
 [('wide',0),('medium',0),('close_prop',0),('medium',1),('close_face',0),('wide',0)],
 [('medium',0),('wide',0),('close_prop',0),('medium',0),('medium',1),('wide',0)],
 [('wide',0),('close_prop',0),('medium',0),('medium',1),('close_prop',0),('wide',0)],
 [('medium',1),('medium',0),('close_prop',0),('wide',0),('close_face',1),('medium',0)],
]
FRACS = [(0,.18),(.18,.24),(.42,.22),(.64,.16),(.8,.12),(.92,.08)]
DETAIL = {'living_room':['rug','frames','lampGlow'],'house_front':['plants','windowLight'],
 'hallway':['frames','lampGlow'],'clock_tower':['towerExtras','dust'],'classroom':['classroomExtras','books'],
 'supermarket':['carts','priceTags'],'street_day':['streetExtras','plants'],'forest':['forestExtras','dust'],
 'bedroom':['rug','lampGlow'],'bus_stop':['busExtras','streetExtras'],'market':['marketExtras','priceTags']}

def subtitles(narr):
    cues = []
    for m in re.finditer(r'(?:^|[.!?]\s)(Nam|Linh|Mẹ|Ông Tư)(?:\s+(?:nói|hỏi|hét|gọi|thì thầm|đọc|kêu|thú nhận|đáp|cười|khóc))?\s*:\s*“([^”]+)”', narr):
        cues.append((m.start(), f"{m.group(1)}: {m.group(2).strip()}"))
    if not cues:
        for m in re.finditer(r'“([^”]{4,60})”', narr):
            cues.append((m.start(), m.group(1).strip()))
    if not cues:
        parts=[x.strip() for x in re.split(r'(?<=[.!?])\s',narr) if x.strip()]
        out=[]; pos=0
        for part in parts[:3]:
            chunks=[part]
            if len(part)>88:
                cut=part.rfind(',',0,70)
                if cut>30: chunks=[part[:cut+1].strip(),part[cut+1:].strip()]
            for ch in chunks:
                out.append({'at':round(min(0.78,pos/max(1,len(narr))*0.9),2),'text':ch[:96]})
                pos+=len(ch)+1
        return out
    # v7: cảnh có thoại trích dẫn trước đây chỉ hiện câu thoại lặp cả cảnh
    # (s12/s19 mất phần dẫn/kết). Thêm đoạn dẫn trước thoại + đoạn sau thoại.
    out=[]
    first_pos=cues[0][0]
    lead=narr[:first_pos].strip(' .')
    # bỏ phần giới thiệu người nói ở cuối đoạn dẫn ("Linh nắm tay em bé, nói")
    lead=re.sub(r',\s*(nói|hỏi|hét|gọi|thì thầm|đọc|kêu|thú nhận|đáp|cười|khóc)\s*:$','',lead)
    lead=re.sub(r'\.\s*(Ông Tư|Ông|Nam|Linh|Mẹ)\s+(nói|hỏi)$','',lead).strip(' ,:')
    if len(lead)>=12:
        out.append({'at':0.0,'text':lead[:96]})
    for pos,text in cues[:2]:
        out.append({'at':round(min(0.78,max(0.0,pos/max(1,len(narr))*0.9)),2),'text':text[:64]})
    tail=narr[narr.rfind('”')+1:].strip(' .') if '”' in narr else ''
    if len(tail)>=12 and len(out)<3:
        out.append({'at':0.78,'text':tail[:96]})
    if out and out[0]['at']>0.25: out[0]['at']=0.0
    return out[:3]

path=os.path.join(SRC,'episodes/101.json'); ep=json.load(open(path))
for i,s in enumerate(ep['scenes']):
    s.pop('ruleCard',None); s['handheld']=False; s['autoShots']=False
    s['detail']=DETAIL.get(s['env'],['plants','dust']); s['detailSeed']=10100+i
    s['subtitles']=subtitles(s['narration']); s['subtitle']=s['subtitles'][0]['text']
    pat=PATTERNS[(i+101)%4]
    s['shots']=[{'preset':p,'target':min(t,len(s['chars'])-1),'at_frac':a,'dur_frac':d}
                for (p,t),(a,d) in zip(pat,FRACS)]
    # v4: QC v3 sign bị đầu nhân vật che (y thấp) -> nâng event + đẩy phải, nhỏ lại
    # v5: sign vẫn crop mép phải ở close shot -> kéo trái nhẹ (1.02->0.95, 0.92->0.88)
    # v6: QC v5 sign 'after' dài vẫn crop ở shot cuối cảnh -> kéo trái nữa + nhỏ lại
    #     (0.95->0.80 scale 0.5->0.46; 0.88->0.74 scale 0.56->0.5), chữ sign rút ở gen_101_v6
    # v7: QC v6 sign vẫn crop/bị đầu che ở frame cuối (s02 BÁT CHÁO, s19 KHÔNG DIỄN)
    #     -> kéo trái nữa (0.80->0.60; 0.74->0.54) và nâng y (0.78->0.92; 0.82->0.96)
    if len(s['chars'])>=3:
        s['event']['x']=0.64; s['event']['y']=0.78; s['event']['scale']=0.46; s['eventFocus']=[0.64,2.3,-2.15]  # v10: kéo trái chống crop frame cuối
    else:
        s['event']['x']=0.58; s['event']['y']=0.82; s['event']['scale']=0.5; s['eventFocus']=[0.58,2.35,-2.15]
    props=dict(s.get('props') or {})
    if i in (13,16): s['env']='street_night'; props['weather']='rain'; props['rainN']=1900
    props['crowd']=1 if s['env'] in ('street_day','market','bus_stop') and i%3==0 else 0
    s['props']=props
    spread={1:[-1.2],2:[-1.95,-0.75],3:[-2.05,-1.1,-0.15],4:[-2.1,-1.35,-0.6,0.15]}
    for j,c in enumerate(s['chars']): c['x']=spread[len(s['chars'])][j]
    for c in s['chars']:
        c['x']=max(-2.1,min(0.2,c['x'])); c['z']=max(-2.45,min(-1.35,c.get('z',-1.8)))
        if abs(c.get('ry',0))>0.35: c['ry']=0.35 if c['ry']>0 else -0.35
json.dump(ep,open(path,'w'),ensure_ascii=False,indent=1)
print('101 annotated', [s['event']['kind'] for s in ep['scenes']])
