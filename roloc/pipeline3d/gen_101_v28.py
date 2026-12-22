#!/usr/bin/env python3
"""101 v28 — vòng 7 vòng lặp cartoon 12h (2026-12-15 ~05:17).
Tự QC v27 sheet1+4 (20x3): (1) s19 lời kể mẹ múc cháo chia cho Nam và Linh
nhưng Linh (x=0.05) ngoài khung cả 3 still, hơi cháo mờ; (2) s17 áo khoác
đọc thành khung ghế xanh trên đầu em bé, tay Nam không đỡ em rõ, em lơ lửng
cạnh Nam; (3) s18 mẹ ôm che gần hết em bé, bảng ĐIỂM VỀ 0 bị đầu mẹ che một
phần, cửa nhà tối đóng kín không sáng lọt theo beat đoàn tụ, Nam tay buông;
(4) s05 bảng +30/IM LẶNG bị đầu che ở shot gần; (5) s16 Nam+Linh chồng hình.
ChatGPT vòng này: login wall lần nữa (05:17-05:18, auth/login, tab đã đóng,
chưa gửi text) — tự phản biện P0 blocking/narration-evidence + grip/contact,
P1 môi trường phản ứng (cửa sáng lọt) theo chatgpt-cartoon-theory.md.
Sửa code: character.js grip 'carry' hai tay ôm đỡ em + bụi chân walk/run +
squash đáp chân 3-5%; envs.js áo khoác phủ như vải (tấm lưng/vai dốc/vạt
xòe/tay áo rủ) + hơi cháo đậm; player.js house_front doorGlow (cửa hé mở,
sáng vàng lọt, vệt sáng vỉa hè) theo props.doorAt.
Data: s19 Linh vào khung (x -0.30) + Nam/me dời trái; s17 Nam grip carry cả
2 đoạn + áo khoác hạ thấp/nhỏ lại ôm quanh em; s18 props.doorGlow/doorAt
0.38 + nâng bảng; s05 nâng bảng; s16 tách blocking Nam/Linh/em bé.
Backup v27: episodes/101_v27.json.bak, character/envs/player_v27.js.bak,
render-bundle_101_v27.zip, mix_101_v27.zip.
"""
import json, os, shutil
SRC = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(SRC, 'episodes/101.json')
bak = os.path.join(SRC, 'episodes/101_v27.json.bak')
if not os.path.exists(bak):
    shutil.copy(path, bak)
ep = json.load(open(path)); by = {s['id']: s for s in ep['scenes']}
def char(sid, who):
    return next(c for c in by[sid]['chars'] if c['who'] == who)

# s19: Linh vào khung — lời kể "chia cho Nam và Linh" phải thấy cả ba
char('s19', 'linh').update(x=-0.70, z=-2.25)  # QC v28 lần 1: -0.30 vẫn bị crop mép phải
char('s19', 'nam').update(x=-1.35)
by['s19']['shots'][1]['focus'] = [-0.95, 1.52, -1.3]  # shot 2 dịch phải lấy Linh
me19 = char('s19', 'me')
for a in me19['actions']:
    if a['action'] == 'walk':
        a['toX'] = -2.05

# s17: Nam hai tay ôm đỡ em (grip carry) suốt hug+run; áo khoác hạ ôm quanh em
nam17 = char('s17', 'nam')
for a in nam17['actions']:
    a['grip'] = 'carry'
by['s17']['event'].update(y=1.05, scale=0.62)

# s18: cửa sáng lọt đúng beat mẹ ôm con (hug at 0.52, hé từ 0.38 đón em vào)
by['s18'].setdefault('props', {}).update(doorGlow=True, doorAt=0.38)
by['s18']['event'].update(signDy=4.1, signX=-1.6)  # bảng khỏi đầu mẹ che

# s05: nâng bảng khỏi đầu nhân vật ở shot gần
by['s05']['event'].update(signDy=0.85)

# s16: tách blocking, hết chồng hình Nam/Linh, em bé khỏi mép phải
nam16 = char('s16', 'nam')
for a in nam16['actions']:
    if a['action'] == 'run':
        a['toX'] = -2.35
char('s16', 'linh').update(x=-1.05)
char('s16', 'emBe').update(x=-0.35)

json.dump(ep, open(path, 'w'), ensure_ascii=False, indent=1)
print('v28 s19 linh x', char('s19', 'linh')['x'],
      '| s17 grips', [a.get('grip') for a in nam17['actions']],
      '| s18 doorGlow', by['s18']['props'].get('doorGlow'),
      '| s05 signDy', by['s05']['event']['signDy'],
      '| s16 nam run toX', [a.get('toX') for a in nam16['actions'] if a['action'] == 'run'])
