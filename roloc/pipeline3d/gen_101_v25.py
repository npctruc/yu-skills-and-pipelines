#!/usr/bin/env python3
"""101 v25 — vòng 4 vòng lặp cartoon 12h (2026-12-15 ~03:01).
Tự QC v24 sheet1 + data: (1) bảng điểm là chữ vàng bay nhỏ lẫn biển giá chợ,
chưa phải vật thể trong thế giới; (2) crowdReact vòng 3 là giả ở 4 cảnh —
s01 crowd=1 khuất sau nhân vật chính, s03/s20 crowd=0, s16 crowd=1, nên
vỗ tay/quay đầu không tồn tại trên hình.
ChatGPT vòng này: login wall lần nữa (03:02), chưa gửi — tự phản biện P0
environment diegetic + NPC groups thật theo chatgpt-cartoon-theory.md.
Sửa: envs.js sign -> bảng LED khung viền/gờ vàng/đèn trạng thái, cột đỡ
xuống đất cho cảnh chợ/phố (ev.signPost); data bổ sung crowd hậu cảnh thật
s01/s03/s16/s20 + signPost 7 cảnh sign/door/footstep.
"""
import json, os, shutil
SRC = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(SRC, 'episodes/101.json')
bak = os.path.join(SRC, 'episodes/101_v24.json.bak')
if not os.path.exists(bak):
    shutil.copy(path, bak)
ep = json.load(open(path)); by = {s['id']: s for s in ep['scenes']}

# --- crowd thật cho cảnh đã có crowdReact nhưng thiếu người ---
for sid, n, seed in [('s01', 6, 101), ('s03', 6, 103),
                     ('s16', 6, 116), ('s20', 6, 120)]:
    p = by[sid].setdefault('props', {})
    p.update({'crowd': n, 'crowdZ': [-5.6, -4.8], 'crowdY': 0.18,
              'crowdX': [-5.5, 5.5], 'crowdSeed': seed})

# --- cột đỡ bảng LED: chỉ cảnh ev.z=-2.15 (bảng sau nhân vật), prop gắn
# người ở z gần camera thì chỉ khung treo, cột sẽ chắn khung hình ---
for sid in ['s01', 's03', 's04', 's09', 's15', 's16', 's20']:
    ev = by[sid]['event']
    scale = ev.get('scale', 1); ss = ev.get('signScale', 1)
    world_y = ev.get('y', 0) + (3.45 + ev.get('signDy', 0)) * scale
    ev['signPost'] = round(world_y / (scale * ss) - 0.3, 2)

json.dump(ep, open(path, 'w'), ensure_ascii=False, indent=1)
print('v25 crowd', [(s['id'], s['props'].get('crowd')) for s in ep['scenes']
                    if s.get('crowdReact')],
      'signPost', [(s['id'], s['event'].get('signPost')) for s in ep['scenes']
                   if s['event'].get('signPost')])
