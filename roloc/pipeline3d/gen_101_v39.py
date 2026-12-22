#!/usr/bin/env python3
"""101 v39 — vòng 18 vòng lặp cartoon 12h (2026-12-15 ~12:47, vòng cuối trước mốc 12:54).
Đầu vào: ChatGPT phản biện 10:30 (không thêm hiệu ứng, sửa điểm tiếp xúc/
trọng lượng/blocking). Yu không tự chấm; Chrome của Ken chưa khả dụng cho Yu
(browser.windows trống) nên ChatGPT chưa chấm bù v36-v38.
Tự QC v38 sheet1+3, lỗi quan sát được:
- s02/s19 mẹ bưng bát cháo nhưng action không có grip tray: một tay vươn
  trống ngang, bát không nằm trên hai tay (lỗi điểm tiếp xúc ChatGPT nêu).
- s04 Nam và bà cụ đi cùng làn, frame giữa hai thân chồng/đi xuyên nhau.
- s11 em bé đứng tách tiền cảnh, Linh quỳ xa không chạm em.
- s12 chuông effect glow vòng sáng to che thân em bé/Linh.
- s13 npc cầm tấm teal đứng sát che thùng Nam đang bê.
Sửa: grip tray_stoop cho mẹ s02 + tray s19 (bưng bát hai tay, khom lưng đau);
tách làn depth s04; em bé s11 về sát Linh + Linh grip support tay đỡ em;
chuông s12 effect shake + nhỏ lại; npc s13 lùi sâu/dịch phải hết che thùng.
Backup v38: episodes/101_v38.json.bak, character/envs/player_v38.js.bak,
render-bundle_101_v38.zip, mix_101_v38.zip.
"""
import json, os, shutil, zipfile
SRC = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(SRC, 'episodes/101.json')
for src, bak in [(path, 'episodes/101_v38.json.bak'),
                 ('character.js', 'character_v38.js.bak'),
                 ('envs.js', 'envs_v38.js.bak'),
                 ('player.js', 'player_v38.js.bak'),
                 ('render-bundle_101_visualfix.zip', 'render-bundle_101_v38.zip'),
                 ('mix_101.zip', 'mix_101_v38.zip')]:
    s = src if os.path.isabs(src) else os.path.join(SRC, src)
    b = os.path.join(SRC, bak)
    if os.path.exists(s) and not os.path.exists(b): shutil.copy(s, b)
ep = json.load(open(path)); by = {s['id']: s for s in ep['scenes']}
def char(scene, who):
    return next(c for c in by[scene]['chars'] if c['who'] == who)

# s02: mẹ bưng bát hai tay + khom lưng đau cả lúc đi lẫn lúc nói
for a in char('s02', 'me')['actions']:
    a['grip'] = 'tray_stoop'
# s19: mẹ bưng bát hai tay tới lúc trao cho Nam (follow2 0.72)
for a in char('s19', 'me')['actions']:
    a['grip'] = 'tray'
# s04: tách làn depth — Nam tiền cảnh, bà cụ hậu cảnh, hết đi xuyên nhau
char('s04', 'nam')['z'] = -1.32
char('s04', 'npc')['z'] = -1.98
# s11: em bé về sát Linh, Linh tay đỡ em khi quỳ dỗ
baby11 = char('s11', 'emBe'); baby11['x'] = -0.72; baby11['z'] = -1.42
for a in char('s11', 'linh')['actions']:
    if a['action'] == 'kneel_look': a['grip'] = 'support'
# s12: chuông bỏ vòng glow che thân, rung nhỏ đúng vật đeo cổ
ev12 = by['s12']['event']; ev12['effect'] = 'shake'; ev12['scale'] = 0.26
# s13: npc lùi sâu + dịch phải, hết che thùng Nam bê
npc13 = char('s13', 'npc'); npc13['x'] = 0.12; npc13['z'] = -2.25
json.dump(ep, open(path, 'w'), ensure_ascii=False, indent=1)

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
print('v39 ok bundle', os.path.getsize(os.path.join(SRC, 'render-bundle_101_visualfix.zip')))
