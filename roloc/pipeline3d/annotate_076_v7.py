#!/usr/bin/env python3
"""076 v7 from qc-v6-issues."""
import json,os
SRC=os.path.dirname(os.path.abspath(__file__));path=os.path.join(SRC,'episodes','076.json')
ep=json.load(open(path));S=ep['scenes']
def ch(s,w):return next(c for c in s['chars'] if c['who']==w)
for s in S:
 ev=s.get('event')
 if ev:
  if ev.get('x',0)>1.3:ev['x']=1.3
  s['eventFocus']=[ev.get('x',1.3),1.5,ev.get('z',-2.15)]
 for c in s['chars']:
  if c.get('action') not in ('turn','march','sneak') and abs(c.get('ry',0))>0.35:
   c['ry']=0.35 if c['ry']>0 else -0.35
  if c['x']<-2.1 and not c.get('toX'):c['x']=-2.1
# S4 both left of mirror, hands to cloth edge
ch(S[3],'me').update(x=-0.55,z=-1.55);ch(S[3],'nam').update(x=0.45,z=-1.6,ry=0.3)
# S5 less chaos
S[4]['props']={'crowd':0};ch(S[4],'linh').update(ry=0.9);ch(S[4],'nam').update(ry=0.9)
# S6 Nam front, raise visible
ch(S[5],'nam').update(x=0.45,z=-1.05,ry=0.15);ch(S[5],'linh').update(x=-1.25,z=-1.8)
# S7 Me closer dress (dress at ev.x-1.35=-0.05)
ch(S[6],'me').update(x=-0.75,z=-1.45,ry=0.3);S[6]['props']={'crowd':1}
# S9 Nam 3/4 face, bus left-ish
ch(S[8],'nam').update(x=-0.25,z=-1.25,ry=-0.55,toRy=-1.0);S[8]['event'].update(x=0.75);S[8]['eventFocus']=[0.75,1.6,-2.15];S[8]['props']={'crowd':1}
# S10 lake back, chars front kneel
S[9]['event'].update(x=0.85,z=-3.3);S[9]['eventFocus']=[0.85,0.5,-3.0]
ch(S[9],'linh').update(x=-1.0,z=-1.15,ry=0.35);ch(S[9],'nam').update(x=-0.1,z=-1.25,ry=0.3)
# S11/S12
S[10]['props']={'crowd':1};ch(S[11],'me').update(ry=0.35);ch(S[11],'linh').update(ry=-0.2,expr='sad')
# S13-15 compress
ch(S[12],'linh').update(x=-1.95);ch(S[13],'nam').update(x=0.5,ry=0.35);ch(S[14],'linh').update(x=-0.35)
# S16-18 crowd0, cast compress, tower mirror x1.3
for i in (15,16,17):
 S[i]['props']={'crowd':0}
 for c in S[i]['chars']:
  if c['x']<-1.85:c['x']=-1.85
  if c['x']>0.55:c['x']=0.55
json.dump(ep,open(path,'w'),ensure_ascii=False,indent=1);print('076 v7 annotated')
