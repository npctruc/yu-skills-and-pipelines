#!/usr/bin/env python3
"""Tập 101 vòng 7: lỗi tự QC sheet v6 (động từ chưa có prop / mâu thuẫn hình-lời).

- Sign crop/bị đầu che frame cuối: annotate_101 kéo event trái + nâng y (v7).
- Phụ đề cảnh thoại chỉ lặp câu thoại (s12/s19): annotate_101 thêm dẫn/kết.
- s05 nhặt ví: event stall -> wallet. s07 xách giỏ: stall -> basket.
  s10 sửa xe: sign -> bike. s13 xếp thùng: stall -> box.
  s17 cởi áo khoác che mưa: rain cloud -> jacket (prop mới trong envs.js),
  thêm sfx bell lúc bế em chạy (chuông rung, gieo cho s18 reo một tiếng).
- s08 mẹ đắp chăn ngoài sân nhà, không chăn/giường: env house_front -> bedroom,
  event nameplate -> blanket (prop mới), Nam sit khóc, mẹ kneel_look cạnh giường.
- s06 "bạn ngã không ai đỡ" nhưng Linh kneel_look như đang đỡ: Linh -> idle sad
  đứng nhìn, bạn ngã (npc fall) dời phải ra khỏi ghế che.
Không đổi lời thoại -> không TTS lại; mix dựng lại vì sfx s17.
"""
import json, os, shutil, subprocess, sys
SRC = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(SRC, 'episodes/101.json')
bak = os.path.join(SRC, 'episodes/101_v6.json.bak')
if not os.path.exists(bak):
    shutil.copy(path, bak)
ep = json.load(open(path))
by_id = {s['id']: s for s in ep['scenes']}

KIND = {'s05': 'wallet', 's07': 'basket', 's10': 'bike', 's13': 'box',
        's17': 'jacket', 's08': 'blanket'}
for sid, kind in KIND.items():
    by_id[sid]['event']['kind'] = kind
by_id['s17']['event']['effect'] = 'float'   # áo khoác nâng lên che, rồi dừng
by_id['s08']['event']['effect'] = 'glow'  # chăn thấy suốt cảnh (appear làm mất frame đầu)

by_id['s08']['env'] = 'bedroom'
for c in by_id['s08']['chars']:
    if c['who'] == 'nam':
        c['action'], c['expr'] = 'sit', 'cry'
    if c['who'] == 'me':
        c['action'], c['expr'] = 'kneel_look', 'sad'

for c in by_id['s06']['chars']:
    if c['who'] == 'linh':
        c['action'], c['expr'] = 'idle', 'sad'   # đứng nhìn, không đỡ (đúng lời)

sfx17 = by_id['s17'].setdefault('sfx', [])
if not any(c['name'] == 'bell' for c in sfx17):
    sfx17.append({'name': 'bell', 'at_frac': 0.75})

ep['philosophyScore'] = 8.8
json.dump(ep, open(path, 'w'), ensure_ascii=False, indent=1)

subprocess.run([sys.executable, os.path.join(SRC, 'annotate_101.py')], check=True)

# Fixup sau annotate (annotate spread x theo số người, ghi đè các cặp ôm/bế)
ep = json.load(open(path)); by_id = {s['id']: s for s in ep['scenes']}
def place(sid, who, x, z=-1.65, y=None):
    for c in by_id[sid]['chars']:
        if c['who'] == who:
            c['x'], c['z'] = x, z
            if y is None:
                c.pop('y', None)
            else:
                c['y'] = y
place('s14', 'linh', -1.55); place('s14', 'emBe', -0.85, z=-1.5, y=0.55)
place('s17', 'nam', -1.5);  place('s17', 'emBe', -0.72, z=-1.45, y=0.78)
place('s18', 'nam', -2.0);  place('s18', 'me', -0.95); place('s18', 'emBe', -0.30, z=-1.5, y=0.25)
place('s06', 'npc', 0.05, z=-1.45)   # bạn ngã ra phải, khỏi ghế che
by_id['s17']['event'].update({'x': 0.18, 'y': 1.12})  # áo khoác sát trên đầu em bé
# s18 mẹ em bé giữ palette riêng (annotate không đụng palette, nhưng giữ chắc)
for c in by_id['s18']['chars']:
    if c['who'] == 'me':
        c['palette'] = {'hair': 0x6b4423, 'hairStyle': 'long',
                        'top': 0x7a4a8e, 'topDark': 0x5e3870}
json.dump(ep, open(path, 'w'), ensure_ascii=False, indent=1)
print('101 v7 words', sum(len(s['narration'].split()) for s in ep['scenes']))
for s in ep['scenes']:
    print(s['id'], s['event']['kind'], s['event']['x'], s['event']['y'],
          '| subs:', [c['text'][:48] for c in s['subtitles']])
