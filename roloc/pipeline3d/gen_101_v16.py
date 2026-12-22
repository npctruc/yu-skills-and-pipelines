#!/usr/bin/env python3
"""101 vòng 16: s08 Nam ngồi mép giường (y offset) + mẹ đứng sát giường, chăn to/rủ dài phủ đùi;
s17 áo khoác nâng + đưa gần camera hơn (mũ trùm thêm ở envs.js). Không đổi lời/sfx."""
import json, os
SRC = os.path.dirname(os.path.abspath(__file__)); path = os.path.join(SRC, 'episodes/101.json')
ep = json.load(open(path)); by = {s['id']: s for s in ep['scenes']}

def keep_sign(ev, new_y, new_scale):
    oy, os_ = ev['y'], ev['scale']
    sign_world_y = oy + (3.45 + ev['signDy']) * os_
    ev['signX'] = round(ev['signX'] * os_ / new_scale, 3)
    ev['signDy'] = round((sign_world_y - new_y) / new_scale - 3.45, 3)
    ev['signScale'] = round(ev['signScale'] * os_ / new_scale, 3)
    ev['y'], ev['scale'] = new_y, new_scale

# s08: giường env ở x-2.9 z-3.6, mép trước z~-1.9. Nam ngồi mép giường, mẹ đứng cạnh.
s = by['s08']
me, nam = s['chars'][0], s['chars'][1]
me.update({'x': -2.88, 'z': -1.55})
nam.update({'x': -1.55, 'z': -2.02, 'y': 0.38})
ev = s['event']; ev.update({'x': -1.55, 'z': -1.72})
keep_sign(ev, 0.7, 0.7)
s['eventFocus'] = [-1.55, 1.35, -1.72]

# s17: áo khoác gần camera hơn em bé (z-1.45) + nâng cao, mũ trùm ở envs.js
s = by['s17']; ev = s['event']; ev.update({'z': -1.38})
keep_sign(ev, 1.42, 0.68)
s['eventFocus'] = [-0.9, 2.1, -1.38]

json.dump(ep, open(path, 'w'), ensure_ascii=False, indent=1)
print('v16 words', sum(len(x['narration'].split()) for x in ep['scenes']))
print('s08 chars', by['s08']['chars']); print('s08 event', by['s08']['event'])
print('s17 event', by['s17']['event'])
