#!/usr/bin/env python3
"""101 vòng 18: s08 mẹ dùng action tuck_blanket mới (tay vươn xuống vỗ mép chăn)
thay pull_cloth (thiết kế che gương, tay giơ cao như đầu hàng ở frame giữa).
Mẹ đứng sát mép chăn hơn, quay về phía Nam/chăn. Không đổi lời/sfx."""
import json, os
SRC = os.path.dirname(os.path.abspath(__file__)); path = os.path.join(SRC, 'episodes/101.json')
ep = json.load(open(path)); by = {s['id']: s for s in ep['scenes']}
s = by['s08']; me = s['chars'][0]
me.update({'x': -2.38, 'z': -1.58, 'ry': 0.45, 'action': 'tuck_blanket', 'hold': 'end'})
json.dump(ep, open(path, 'w'), ensure_ascii=False, indent=1)
print('v18 words', sum(len(x['narration'].split()) for x in ep['scenes']))
print('s08 chars', by['s08']['chars'])
