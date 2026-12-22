#!/usr/bin/env python3
"""101 v37 — vòng 16 vòng lặp cartoon 12h (2026-12-15 ~11:16).
Đầu vào: ChatGPT phản biện 10:30 (vòng 15 không thêm hiệu ứng, sửa hệ điểm
tiếp xúc + trọng lượng). Yu không tự chấm.
Tự QC v36 sheet1-2, lỗi quan sát được:
- s08 chăn là tấm sọc hồng DỰNG trước ngực Nam (event y1.2, mặt chăn ~1.6),
  tay mẹ ở xa mép chăn, không đọc được "đắp chăn lên đùi".
- s02 bát lệch phải thân mẹ, một tay vươn ngang, tay còn lại khuất — chưa
  thấy hai tay đỡ dưới đáy bát.
- s07 giỏ lơ lửng cạnh ống chân Nam, quai giỏ dưới tầm tay nắm.
- s06 bạn ngã khuất sau chân Nam/Linh ở frame giữa/cuối.
Sửa: chăn hạ xuống đùi (y0.52) + signDy bù giữ nguyên chỗ sign, mẹ đi sát
mép chăn; tay tray/tray_stoop hội tụ hơn dưới đáy bát + bát về giữa thân;
giỏ nâng tới tầm tay + sát người; bạn ngã ra tiền cảnh trống bên phải.
Backup v36: episodes/101_v36.json.bak, character/envs/player_v36.js.bak,
render-bundle_101_v36.zip, mix_101_v36.zip.
"""
import json, os, shutil, zipfile
SRC = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(SRC, 'episodes/101.json')
for src, bak in [(path, 'episodes/101_v36.json.bak'),
                 ('character.js', 'character_v36.js.bak'),
                 ('envs.js', 'envs_v36.js.bak'),
                 ('player.js', 'player_v36.js.bak'),
                 ('render-bundle_101_visualfix.zip', 'render-bundle_101_v36.zip'),
                 ('mix_101.zip', 'mix_101_v36.zip')]:
    s = src if os.path.isabs(src) else os.path.join(SRC, src)
    b = os.path.join(SRC, bak)
    if os.path.exists(s) and not os.path.exists(b): shutil.copy(s, b)
ep = json.load(open(path)); by = {s['id']: s for s in ep['scenes']}
def patch(fname, old, new):
    p = os.path.join(SRC, fname); s = open(p).read()
    if new in s: return
    if old not in s: print('skip already-applied', fname, old[:40]); return
    open(p, 'w').write(s.replace(old, new, 1))

# --- character.js: tay tray hội tụ dưới đáy bát; tuck ép xuống mép chăn ở đùi ---
for _ in range(2):  # tray + tray_stoop cùng dòng
    patch('character.js',
    "u.armL.rotation.set(-0.68, 0, -0.24); u.armR.rotation.set(-0.68, 0, 0.24);",
    "u.armL.rotation.set(-0.62, 0, -0.15); u.armR.rotation.set(-0.62, 0, 0.15); // v37 hai tay hội tụ dưới đáy bát")
patch('character.js',
"u.armL.rotation.x=-1.18*reach-0.10*pat1; u.armR.rotation.x=-1.18*reach-0.10*pat2;",
"u.armL.rotation.x=-0.95*reach-0.08*pat1; u.armR.rotation.x=-0.95*reach-0.08*pat2; // v37 tay ép xuống mép chăn ngang đùi, không giơ ngang ngực")

# --- data ---
s08 = by['s08']; ev = s08['event']
if ev['y'] > 0.8:  # hạ chăn xuống đùi, signDy bù để sign đứng yên
    ev['signDy'] = round(ev['signDy'] + (ev['y'] - 0.52) / ev['scale'], 3)
    ev['y'] = 0.52
me08 = s08['chars'][0]
for a in me08['actions']:
    if a['action'] == 'walk': a['toX'] = -2.32  # sát mép trái chăn (-2.21)
s02 = by['s02']; s02['event']['x'] = -2.68; s02['event']['z'] = -1.36  # bát giữa thân mẹ
s19 = by['s19']; s19['event']['x'] = -2.38; s19['event']['z'] = -1.38
s07 = by['s07']; s07['event']['x'] = -2.40; s07['event']['y'] = 0.45; s07['event']['z'] = -1.36  # quai giỏ tới tầm tay
s06 = by['s06']
for c in s06['chars']:
    if c['who'] == 'npc': c['x'] = -1.12; c['z'] = -0.72  # tiền cảnh trống, hết khuất sau chân
json.dump(ep, open(path, 'w'), ensure_ascii=False, indent=1)

# --- bundle phẳng, chỉ episodes/101.json ---
old = zipfile.ZipFile(os.path.join(SRC, 'render-bundle_101_visualfix.zip'))
changed = {'character.js', 'envs.js', 'player.js', 'episodes/101.json'}
tmp = os.path.join(SRC, 'render-bundle_101_visualfix.zip.tmp')
with zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED) as z:
    for n in old.namelist():
        if n in changed: z.write(os.path.join(SRC, n), n)
        else: z.writestr(n, old.read(n))
os.replace(tmp, os.path.join(SRC, 'render-bundle_101_visualfix.zip'))
z = zipfile.ZipFile(os.path.join(SRC, 'render-bundle_101_visualfix.zip'))
assert z.testzip() is None and [n for n in z.namelist() if n.startswith('episodes/')] == ['episodes/101.json']
print('v37 ok bundle', os.path.getsize(os.path.join(SRC, 'render-bundle_101_visualfix.zip')))
