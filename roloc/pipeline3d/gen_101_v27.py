#!/usr/bin/env python3
"""101 v27 — vòng 6 vòng lặp cartoon 12h (2026-12-15 ~04:31).
Tự QC v26 sheet1+3: (1) bóng tiếp xúc dưới chân yếu cảnh chợ sáng, nhân vật
như dán lên nền; (2) mưa s14/s17 vệt xiên một hướng nhưng tóc/váy/áo đứng
yên, mặt đất khô không vũng nước/tóe; (3) bát cháo s02/s19 quả cầu vàng
bay cạnh mặt, không hơi nóng.
ChatGPT vòng này: login wall lần nữa (04:32, auth/login, tab đã đóng, chưa
gửi text) — tự phản biện P1 contact shadow + môi trường phản ứng theo
chatgpt-cartoon-theory.md.
Sửa code: character.js contactShadow ellipse + applySecondary wind bias;
player.js hạ bóng về mặt đất theo độ cao bế/ngồi + truyền wind; envs.js
vũng nước + vòng tóe mưa, hơi nóng bát cháo, áo khoác đung đưa gió.
Data: props.wind=-1 cho s14/s17 (gió cùng hướng vệt mưa đổ về -x).
Backup v26: episodes/101_v26.json.bak, character/envs/player_v26.js.bak,
render-bundle_101_v26.zip, mix_101_v26.zip.
"""
import json, os, shutil
SRC = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(SRC, 'episodes/101.json')
bak = os.path.join(SRC, 'episodes/101_v26.json.bak')
if not os.path.exists(bak):
    shutil.copy(path, bak)
ep = json.load(open(path)); by = {s['id']: s for s in ep['scenes']}
for sid in ['s14', 's17']:
    by[sid].setdefault('props', {})['wind'] = -1
json.dump(ep, open(path, 'w'), ensure_ascii=False, indent=1)
print('v27 wind', [s['id'] for s in ep['scenes']
                   if s.get('props', {}).get('wind')])
