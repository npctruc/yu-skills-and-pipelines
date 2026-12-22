#!/usr/bin/env python3
"""076 v6 from qc-v5-issues.md: staging contact, short signs, crowd, subtitles."""
import json, os, re
SRC=os.path.dirname(os.path.abspath(__file__)); path=os.path.join(SRC,'episodes','076.json')
ep=json.load(open(path)); S=ep['scenes']
def ch(s,who): return next(c for c in s['chars'] if c['who']==who)
SIGNS=[('ĐẸP TRAI!','XẤU QUÁ!'),('VUI QUÁ!','BUỒN QUÁ!'),('NÓI NGƯỢC!','ĐÃ CHE!'),
('CHE HẾT!','PHỦ XONG!'),('ĐỪNG NHÌN!','MÉO MÓ!'),('TAY PHẢI!','TAY TRÁI!'),
('VÁY ĐẸP?','XẤU LẮM!'),('GHÉT LUẬT!','YÊU LUẬT!'),('KÍNH=GƯƠNG','ĐỪNG NHÌN!'),
('HỒ=GƯƠNG','IM LẶNG!'),('BÊN TRÁI!','BÊN PHẢI!'),('NGOAN LẮM','HƯ LẮM!'),
('TỰ CHÊ TRƯỚC','SẼ KHEN!'),('HỌC DỞ!','HỌC GIỎI!'),('HÁT DỞ!','HÁT HAY!'),
('GƯƠNG THÁP!','TRÁNH XA!'),('THUA RỒI!','THẮNG RỒI!'),('CHỊU THUA!','BÌNH THƯỜNG!'),
('TỰ KHEN THẬT','CƯỜI THEO'),('BẠN NÓI GÌ?','COMMENT NHÉ!')]
for i,s in enumerate(S):
    ev=s.get('event')
    if ev:
        ev['before'],ev['after']=SIGNS[i]; ev.pop('burst',None)
        if ev.get('x',0)>1.2: ev['x']=1.7 if ev.get('mode')=='tower' else 1.6
        s['eventFocus']=[ev.get('x',1.45),1.5,ev.get('z',-2.15)]
    # subtitle cues by char proportion, keep all dialogue incl. Comment
    cues=[]
    for part in re.split(r'(?=(?:Nam|Linh|Mẹ|Ông Tư|Gương(?: tiệm)?):)',s['narration']):
        m=re.match(r'([^:]{1,14}):\s*“?([^”!?.]+[!?.])',part.strip())
        if m: cues.append(f"{m.group(1).strip()}: {m.group(2).strip()}")
    if 'Comment nhé' in s['narration']: cues.append('Linh: Comment nhé!')
    if cues:
        ats=[0.0,0.42,0.72][:len(cues)]; subs=[{'at':x,'text':c} for x,c in zip(ats,cues)]
        s['subtitles']=subs; s['subtitle']=subs[0]['text']
    # no over_shoulder (back of head), targets lead
    for sh in s.get('shots',[]):
        if sh['preset']=='over_shoulder': sh['preset']='medium'
# staging contact: chars close to mirror x=1.45 (cloth edge ~0.6..2.3, glass z-2.08)
ch(S[0],'nam').update(x=0.72,z=-1.75,ry=0.55); ch(S[0],'linh').update(x=-1.15,z=-1.9)
ch(S[1],'linh').update(x=0.55,z=-1.6,dist=0.7); ch(S[1],'nam').update(x=-1.35,z=-2.0)
ch(S[2],'ongTu').update(x=0.62,z=-1.7,ry=0.85); ch(S[2],'nam').update(x=-0.95,z=-1.9); ch(S[2],'linh').update(x=-1.95,z=-2.35)
S[2]['event'].update(coverAt=0.30,coverEnd=0.72)
ch(S[3],'me').update(x=0.35,z=-1.65,ry=0.7); ch(S[3],'nam').update(x=1.85,z=-1.7,ry=-0.5)
S[3]['event'].update(coverAt=0.28,coverEnd=0.74,secondMirror=False)
ch(S[4],'linh').update(x=-2.5,z=-1.3,toX=0.55,toZ=-1.3); ch(S[4],'nam').update(x=-3.3,z=-1.95,toX=-0.45,toZ=-1.95)
S[4]['event'].update(x=0.75); S[4]['eventFocus']=[0.75,1.5,-2.15]; S[4]['props']={'crowd':3}
ch(S[5],'nam').update(x=0.2,z=-1.5); ch(S[5],'linh').update(x=-1.35,z=-1.95)
ch(S[6],'me').update(x=-0.35,z=-1.55,ry=0.6); ch(S[6],'linh').update(x=-1.8,z=-2.05); S[6]['props']={'crowd':3}
ch(S[7],'linh').update(x=0.55,z=-1.65,ry=0.55); ch(S[7],'nam').update(x=-1.3,z=-2.0)
ch(S[8],'nam').update(x=0.15,z=-1.35,ry=-0.9,toRy=-1.5); ch(S[8],'ongTu').update(x=-1.55,z=-1.8)
S[8]['event'].update(x=1.0); S[8]['eventFocus']=[1.0,1.6,-2.15]; S[8]['props']={'crowd':3}
# S10 shore kneel, lake in front-right, no ding (silence)
ch(S[9],'linh').update(x=-1.05,z=-1.55,ry=0.75,lookWeight=0.25)
ch(S[9],'nam').update(x=-0.15,z=-1.65,ry=0.65,lookWeight=0.25)
S[9]['event'].update(x=1.05,z=-2.5,scale=1.05); S[9]['eventFocus']=[1.05,0.4,-2.3]
S[9]['sfx']=[]
ch(S[10],'nam').update(x=-2.3,z=-1.4,toX=-0.35,toZ=-1.4); ch(S[10],'linh').update(x=-2.2,z=-2.15)
S[10]['event'].update(x=0.85); S[10]['eventFocus']=[0.85,1.5,-2.15]; S[10]['props']={'crowd':3}
ch(S[11],'me').update(x=-0.45,z=-1.6,ry=0.75); ch(S[11],'linh').update(x=0.38,z=-1.7,ry=-0.45)
ch(S[12],'ongTu').update(x=-1.15,z=-1.6); ch(S[12],'nam').update(x=0.15,z=-1.85); ch(S[12],'linh').update(x=-2.0,z=-2.4)
# S14 Nam pulls cloth himself then laughs
ch(S[13],'nam').update(x=0.62,z=-1.7,ry=0.7,action='pull_cloth')
ch(S[13],'linh').update(x=-1.3,z=-2.0)
ch(S[14],'linh').update(x=-0.25,z=-1.5); S[14]['micX']=0.05; ch(S[14],'nam').update(x=-1.7,z=-2.1)
# S16-18 crowd out of mirror, cast left, mirror right visible
for idx in (15,16,17):
    S[idx]['detail']=[d for d in S[idx].get('detail',[]) if d not in ('streetExtras',)]
    S[idx]['props']={'crowd':2}
ch(S[15],'me').update(x=-2.0,z=-1.8); ch(S[15],'nam').update(x=-0.95,z=-1.5,dist=0.55)
ch(S[15],'linh').update(x=-0.05,z=-1.65,dist=0.55); ch(S[15],'ongTu').update(x=0.75,z=-2.35)
ch(S[16],'nam').update(x=-0.95,z=-1.5); ch(S[16],'linh').update(x=-0.05,z=-1.65)
if not any(c['who']=='me' for c in S[16]['chars']):
    S[16]['chars'] += [{'who':'me','x':-2.0,'z':-2.35,'ry':0.3,'expr':'scared','action':'recoil','exprIntensity':3},
                       {'who':'ongTu','x':0.75,'z':-2.45,'ry':0.2,'expr':'determined','action':'point','exprIntensity':3}]
ch(S[17],'linh').update(x=-1.15,z=-1.5); ch(S[17],'nam').update(x=-0.25,z=-1.65)
ch(S[17],'me').update(x=0.6,z=-2.35); ch(S[17],'ongTu').update(x=-2.05,z=-2.4)
ch(S[18],'nam').update(x=0.35,z=-1.7,ry=0.55); ch(S[18],'linh').update(x=-0.95,z=-1.85)
S[18]['event'].update(x=1.35); S[18]['eventFocus']=[1.35,1.5,-2.15]
ch(S[19],'linh').update(x=0.05,z=-1.4,ry=0.0); ch(S[19],'nam').update(x=-1.25,z=-1.9)
for sh in S[19].get('shots',[]): sh['target']=0
json.dump(ep,open(path,'w'),ensure_ascii=False,indent=1)
print('076 v6 annotated')

S[19]['subtitles'][1]['at']=0.72
json.dump(ep,open(path,'w'),ensure_ascii=False,indent=1)
