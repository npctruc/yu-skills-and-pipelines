#!/usr/bin/env python3
"""101 vòng 17: s08 mẹ đứng sát mép chăn (tay hug chạm mép chăn), chăn hạ nhẹ;
s17 áo khoác mở phía trước ở envs.js, em bé đưa gần camera hơn mặt áo để mặt hiện rõ.
Không đổi lời/sfx."""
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

# s08: chăn x-1.55 rộng 1.7*0.7=1.19, mép trái -2.145. Mẹ -2.88 -> -2.52, tay hug vươn tới mép chăn.
s = by['s08']; me = s['chars'][0]
me.update({'x': -2.52, 'z': -1.62, 'action': 'pull_cloth', 'hold': 'end'})
ev = s['event']; keep_sign(ev, 0.62, 0.7)

# s17: em bé z-1.45 -> -1.30 (trước mặt áo z-1.38), mặt hiện trong khung mở của áo.
s = by['s17']; em = s['chars'][1]
em.update({'z': -1.30})

json.dump(ep, open(path, 'w'), ensure_ascii=False, indent=1)
print('v17 words', sum(len(x['narration'].split()) for x in ep['scenes']))
print('s08 chars', by['s08']['chars']); print('s08 event', by['s08']['event'])
print('s17 chars', by['s17']['chars']); print('s17 event', by['s17']['event'])
