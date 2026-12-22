#!/usr/bin/env python3
"""101 v29 — vòng 8 vòng lặp cartoon 12h (2026-12-15 ~06:02).
Tự QC v28 sheet3+4 (20x3): (1) s19 Linh chỉ thấy tóc hồng mép phải, mặt bị
Nam che dù lời kể chia cháo cho Nam và Linh; (2) s16 lời kể cổng khép dần +
đếm ngược 10 giây nhưng không có cổng khép thật; (3) s18 chuông reo mà
chuông nhỏ tĩnh, Nam tay buông không việc sau khi che mưa cho em.
ChatGPT vòng này: login wall lần nữa (06:02, auth/login Log in or sign up,
tab đã đóng, chưa gửi text) — tự phản biện P0 blocking/narration-evidence +
grip/ownership, môi trường phản ứng theo chatgpt-cartoon-theory.md.
Sửa code: player.js market gateClose (2 cánh cửa cuốn trượt khép theo đếm
ngược s16) + wetJacket (áo khoác ướt theo tay Nam s18); envs.js bell vòng
sóng âm vàng lan đúng beat reo.
Data: s16 props gateClose/gateAt/gateSpan; s18 props wetJacket + Nam grip
basket cầm áo; s19 Linh tiền cảnh phải (x -0.30, z -1.30) mặt khỏi đầu Nam.
Backup v28: episodes/101_v28.json.bak, character/envs/player_v28.js.bak,
render-bundle_101_v28.zip, mix_101_v28.zip.
"""
import json, os, shutil
SRC = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(SRC, 'episodes/101.json')
bak = os.path.join(SRC, 'episodes/101_v28.json.bak')
if not os.path.exists(bak):
    shutil.copy(path, bak)
ep = json.load(open(path)); by = {s['id']: s for s in ep['scenes']}
def char(sid, who):
    return next(c for c in by[sid]['chars'] if c['who'] == who)

# s16: cổng chợ khép thật trong lúc đếm ngược (gateAt trước freeze, khép
# xong gần cuối cảnh khi Nam khựng lại nhìn em bé)
by['s16'].setdefault('props', {}).update(gateClose=True, gateAt=0.22, gateSpan=0.62)

# s18: Nam cầm áo khoác ướt trên tay (nối tiếp s17), tay có việc + ownership
by['s18'].setdefault('props', {}).update(wetJacket=True)
nam18 = char('s18', 'nam')
for a in nam18['actions']:
    a['grip'] = 'basket'

# s19: Linh tiền cảnh phải, mặt + váy thấy trọn cạnh Nam nhận cháo
char('s19', 'linh').update(x=-0.55, z=-1.28, ry=-0.5)  # QC v29 lần 1: -0.30 vẫn crop mép phải

json.dump(ep, open(path, 'w'), ensure_ascii=False, indent=1)
print('v29 s16 gate', by['s16']['props'].get('gateClose'),
      '| s18 wetJacket', by['s18']['props'].get('wetJacket'),
      'nam grips', [a.get('grip') for a in nam18['actions']],
      '| s19 linh', char('s19', 'linh')['x'], char('s19', 'linh')['z'])
