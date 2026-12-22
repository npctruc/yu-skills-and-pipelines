#!/usr/bin/env python3
"""101 v38 — vòng 17 vòng lặp cartoon 12h (2026-12-15 ~12:01).
Đầu vào: ChatGPT phản biện 10:30 (không thêm hiệu ứng, sửa điểm tiếp xúc/
trọng lượng/eyeline). Yu không tự chấm; ChatGPT chưa chấm bù v36+v37 vì
Chrome của Ken chưa khả dụng cho Yu (browser.windows trống 12:0x).
Tự QC v37 spot + v36 sheet3-4, lỗi quan sát được:
- s12/s16 em bé đứng đất/lệch khỏi Linh, Linh chỉ grip support một tay —
  không đọc được "đang bế em"; s14 hug nhưng tay không đỡ dưới em bé.
- s13 Nam bê thùng bằng grip tray (tay đỡ bát) rồi repair — tay không
  đỡ hai bên đáy thùng, thùng lơ lửng ngang hông.
- s18 Nam đứng giữa khung che mẹ+em bé ở frame giữa/cuối.
- Eyeline gốc: player.js cố định điểm nhìn y=1.85 cho mọi partner nên
  nhìn em bé (scale 0.55) / bạn ngã nằm sàn vẫn ngang mặt (s06).
Sửa: grip carry hai cẳng tay cho Linh s12/s14/s16 + em bé về sát thân,
nâng lên tầm cẳng tay; grip 'box' mới (hai tay đỡ hai bên đáy thùng,
thân dồn lực, gối chùng) cho s13; giãn blocking s18; eyeline theo chiều
cao thật của partner (scale/y/nằm sàn).
Backup v37: episodes/101_v37.json.bak, character/envs/player_v37.js.bak,
render-bundle_101_v37.zip, mix_101_v37.zip.
"""
import json, os, shutil, zipfile
SRC = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(SRC, 'episodes/101.json')
for src, bak in [(path, 'episodes/101_v37.json.bak'),
                 ('character.js', 'character_v37.js.bak'),
                 ('envs.js', 'envs_v37.js.bak'),
                 ('player.js', 'player_v37.js.bak'),
                 ('render-bundle_101_visualfix.zip', 'render-bundle_101_v37.zip'),
                 ('mix_101.zip', 'mix_101_v37.zip')]:
    s = src if os.path.isabs(src) else os.path.join(SRC, src)
    b = os.path.join(SRC, bak)
    if os.path.exists(s) and not os.path.exists(b): shutil.copy(s, b)
ep = json.load(open(path)); by = {s['id']: s for s in ep['scenes']}
def patch(fname, old, new):
    p = os.path.join(SRC, fname); s = open(p).read()
    if new in s: return
    if old not in s: print('skip already-applied', fname, old[:40]); return
    open(p, 'w').write(s.replace(old, new, 1))
def char(scene, who):
    return next(c for c in by[scene]['chars'] if c['who'] == who)

# --- character.js: grip box — hai tay đỡ hai bên đáy thùng, chịu trọng lượng ---
patch('character.js',
"""  } else if (grip === 'carry') {""",
"""  } else if (grip === 'box') { // v38 hai bàn tay đỡ hai bên đáy thùng, cẳng tay ngang chịu lực
    u.armL.rotation.set(-0.55, 0, -0.52); u.armR.rotation.set(-0.55, 0, 0.52);
    u.elbowL.rotation.x = -1.05; u.elbowR.rotation.x = -1.05;
    u.torso.rotation.x += 0.16 + Math.abs(stepSway) * 0.02; // thân dồn về trước giữ thùng sát bụng
    u.torso.rotation.z += stepSway * 0.035; u.headG.rotation.x += 0.06;
    u.body.position.y -= 0.05 + Math.abs(stepSway) * 0.02; // gối chùng chịu trọng lượng thùng
  } else if (grip === 'carry') {""")

# --- player.js: eyeline theo chiều cao thật (em bé thấp, bạn ngã nằm sàn) ---
patch('player.js',
"""      const focus = partner ? [partner.ch.position.x, 1.85, partner.ch.position.z]""",
"""      const partnerY = partner ? (() => { // v38 nhìn đúng tầm mắt thật của partner
        const ps = partner.spec;
        const fallSeg = (ps.actions || []).find(a => a.action === 'fall');
        if (fallSeg && t >= fallSeg.at + fallSeg.span * 0.5) return 0.45; // đã nằm sàn
        return (partner.ch.position.y || 0) + 1.85 * (ps.scale ?? 1);
      })() : 1.85;
      const focus = partner ? [partner.ch.position.x, partnerY, partner.ch.position.z]""")

# --- data: Linh bế em bé hai tay s12/s14/s16, em bé sát thân trên cẳng tay ---
for scene, baby_x, baby_y in [('s12', -1.02, 0.58), ('s14', -1.30, 0.62), ('s16', -0.86, 0.52)]:
    linh = char(scene, 'linh')
    for a in linh['actions']:
        a['grip'] = 'carry'  # hai cẳng tay đỡ dưới lưng/mông em bé, thay support một tay/hug trống
    baby = char(scene, 'emBe'); baby['x'] = baby_x; baby['y'] = baby_y
# s13: bê thùng bằng grip box cả lúc chạy lẫn lúc đặt thùng xuống
for a in char('s13', 'nam')['actions']:
    if a['action'] in ('run', 'kneel_look'): a['grip'] = 'box'
# s18: Nam lùi hẳn sang trái, mẹ+em bé dịch phải — hết che nhau
nam18 = char('s18', 'nam')
for a in nam18['actions']:
    if a['action'] == 'walk': a['toX'] = -2.30
    if a['action'] == 'back_away': a['dist'] = 0.45
char('s18', 'me')['x'] = -0.78
baby18 = char('s18', 'emBe'); baby18['x'] = -1.28
for a in baby18['actions']:
    if a['action'] == 'walk': a['toX'] = -1.08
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
print('v38 ok bundle', os.path.getsize(os.path.join(SRC, 'render-bundle_101_visualfix.zip')))
