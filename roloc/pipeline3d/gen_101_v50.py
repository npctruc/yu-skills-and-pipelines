"""v50 face loop round 10 (screenwriter): wire beat transitions into 101.json.

One emotion held a whole ~8.5s scene spoiled beats (only 6/53 slots had
exprAt). Each change puts the turn at the subtitle/event beat where the
emotion actually changes, using v50 registers worried/hesitant/tender/
bittersweet so 'sad with tear' stops being the only negative register.
Backup: episodes/101_v49.json.bak (made before running this).
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(HERE, 'episodes', '101.json')
ep = json.load(open(path))

# (scene, who, expr, exprAt, expr2) -- exprAt/expr2 None = single register
CHANGES = [
    # s01 Linh reads board, then looks at Nam long -> worry turns to sad late
    ('s01','linh','worried',0.62,'sad'), ('s01','ongTu','blank',0.70,'worried'),
    # s02 Me cooks kindly (tender); the 0 appears at 0.59 -> both turn sad then
    ('s02','me','tender',0.59,'sad'), ('s02','nam','blank',0.59,'sad'),
    # s03 Ong Tu states the rule flat, warns at the end
    ('s03','ongTu','blank',0.66,'worried'),
    # s04 Nam looks for a witness first (hesitant), then commits
    ('s04','nam','hesitant',0.45,'determined'), ('s04','linh','worried',None,None),
    ('s05','linh','worried',None,None),
    # s06 class competes smiling; friend falls at 0.42 unseen -> sad after
    ('s06','nam','smile',0.55,'sad'), ('s06','linh','smile',0.55,'sad'),
    ('s06','npc','smile',0.40,'cry'),
    ('s07','me','worried',None,None),
    # s08 Me in pain but tucking Nam in: worry softens to tender
    ('s08','me','worried',0.60,'tender'),
    # s09 Linh hears the promise, then pushes back
    ('s09','linh','worried',0.80,'sad'),
    # s10 Nam performs for the cameras (grin), thanked -> blank, eyes on board
    ('s10','nam','grin',0.75,'blank'),
    # s11 shock decays into calculating whether anyone sees; Linh resolves
    ('s11','nam','shock',0.58,'hesitant'), ('s11','linh','scared',0.78,'determined'),
    # s12 Linh decides (determined, not sad); Nam hesitates, then guilt
    ('s12','linh','determined',None,None), ('s12','nam','hesitant',0.82,'sad'),
    # s13 99, one short at ~0.48-0.6: grin breaks; Ong Tu turns away sad at 0.78
    ('s13','nam','grin',0.60,'shock'), ('s13','ongTu','blank',0.78,'sad'),
    ('s14','linh','worried',None,None),
    # s15 confession lands on Nam
    ('s15','nam','worried',0.70,'sad'),
    # s18 reunion: baby cry->smile on hug, mother cry->tender, Nam relief-with-loss
    ('s18','emBe','cry',0.50,'smile'), ('s18','me','cry',0.70,'tender'),
    ('s18','nam','sad',0.62,'bittersweet'),
    # s19 thaw only AFTER Me's line at 0.43 / Nam takes the bowl at 0.78
    ('s19','me','sad',0.43,'tender'), ('s19','nam','worried',0.78,'bittersweet'),
    ('s19','linh','worried',0.72,'smile'),
    # s20 Ong Tu faint thaw at the closing question
    ('s20','ongTu','sad',0.65,'tender'),
]
scenes = {s['id']: s for s in ep['scenes']}
for sid, who, expr, at, expr2 in CHANGES:
    c = next(x for x in scenes[sid]['chars'] if x['who'] == who)
    c['expr'] = expr
    if at is not None:
        c['exprAt'], c['expr2'] = at, expr2
    else:
        c.pop('exprAt', None); c.pop('expr2', None)
json.dump(ep, open(path, 'w'), ensure_ascii=False, indent=1)
slots = sum(len(s['chars']) for s in ep['scenes'])
trans = sum(1 for s in ep['scenes'] for c in s['chars'] if c.get('exprAt'))
import collections
print('changes', len(CHANGES), 'slots', slots, 'with transition', trans)
print(collections.Counter(c['expr'] for s in ep['scenes'] for c in s['chars']))
