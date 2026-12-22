#!/usr/bin/env python3
"""076: action/expr/talk theo narration tung canh (khong random). Idempotent."""
import json,os
SRC=os.path.dirname(os.path.abspath(__file__))
# per scene: list per char (action, expr, talk)
A=[
 [('point','proud',1),('recoil','shock',0)],
 [('back_away','scared',1),('headshake','confused',0)],
 [('talk','determined',1),('shockjump','shock',0),('flail','scared',0)],
 [('point','angry',1),('duck','embarrassed',1)],
 [('sneak','scared',1),('sneak','scared',1)],
 [('wave','confused',1),('laugh','laugh',0)],
 [('facepalm','angry',1),('laugh','laugh',0)],
 [('point','angry',1),('recoil','shock',0)],
 [('point','wink',1),('turn','scared',1)],
 [('peek','confused',1),('shrug','blank',1)],
 [('march','determined',1),('laugh','laugh',0)],
 [('bow','smile',1),('cry','cry',0)],
 [('talk','smug',1),('shockjump','shock',1),('cheer','laugh',0)],
 [('laugh','laugh',1),('clap','shock',0)],
 [('dance','love',1),('cheer','smile',0)],
 [('back_away','blank',0),('back_away','blank',0),('point','scared',1)],
 [('point','grin',1),('cheer','grin',0)],
 [('cheer','laugh',1),('dance','laugh',0),('clap','proud',1)],
 [('talk','smile',1),('nod','smile',1)],
 [('point','grin',1),('wave','wink',1)],
]
p=os.path.join(SRC,'episodes','076.json'); d=json.load(open(p))
assert len(d['scenes'])==20==len(A)
for s,acts in zip(d['scenes'],A):
    assert len(s['chars'])==len(acts), (s,acts)
    for c,(action,expr,talk) in zip(s['chars'],acts):
        c['action']=action; c['expr']=expr; c['talk']=bool(talk)
        c.pop('exprAt',None); c.pop('expr2',None)
json.dump(d,open(p,'w'),ensure_ascii=False,indent=1)
print('076 animation annotated 20 scenes')
