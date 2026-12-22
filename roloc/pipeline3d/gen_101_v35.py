#!/usr/bin/env python3
"""101 v35 — vòng 14 vòng lặp cartoon 12h (2026-12-15 ~09:47).
Tự QC v34 sheet1-4 + zoom crop s06/s08/s10/s17: (1) s08 chăn là tấm mauve
dưới chân Nam, không phủ đùi, tay mẹ không chạm; (2) s06 bạn ngã đứng khóc
tiền cảnh trái tới frame cuối mới nằm khuất sau chân Linh; (3) s10 điện thoại
quay phim nhỏ ở ngực crowd, không đọc được hành động quay; (4) s05/s07 bảng
crop mép trái frame cuối; (5) s12 Nam crop nửa người, s15 hai đầu chạm nhau;
(6) s17 áo khoác lệch phải em bé như tấm hộp, mặt trước phơi mưa.
ChatGPT vòng này: login wall 09:47-09:48 (auth/login 'Log in or sign up',
tab đã đóng, chưa gửi text) — tự phản biện P0 narration-evidence/blocking/grip.
Data: s08 chăn nâng y0,95->1,38 + z ra trước + scale 0,72, mẹ đứng sát mép chăn;
s06 bạn ngã góc phải tiền cảnh, ngã sớm 0,36, lớp vỗ tay tắt 0,34;
s10 phone crowd to/cao hơn (envs.js); s05/s07 signX kéo vào + sign nhỏ hơn;
s12 shot1 target Nam; s15 Nam lùi xa + shot2 medium; s17 áo căn tâm em bé.
Backup v34: episodes/101_v34.json.bak, character/envs/player_v34.js.bak,
render-bundle_101_v34.zip, mix_101_v34.zip.
"""
import json, os, shutil
SRC = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(SRC, 'episodes/101.json')
for src, bak in [(path, 'episodes/101_v34.json.bak'),
                 ('character.js', 'character_v34.js.bak'),
                 ('envs.js', 'envs_v34.js.bak'),
                 ('player.js', 'player_v34.js.bak'),
                 ('render-bundle_101_visualfix.zip', 'render-bundle_101_v34.zip'),
                 ('mix_101.zip', 'mix_101_v34.zip')]:
    s = src if os.path.isabs(src) else os.path.join(SRC, src)
    b = os.path.join(SRC, bak)
    if os.path.exists(s) and not os.path.exists(b): shutil.copy(s, b)
ep = json.load(open(path)); by = {s['id']: s for s in ep['scenes']}
def char(sid, who): return next(c for c in by[sid]['chars'] if c['who'] == who)
def patch(fname, old, new):
    p = os.path.join(SRC, fname); s = open(p).read()
    if new in s: return
    assert old in s, (fname, old[:60])
    open(p, 'w').write(s.replace(old, new, 1))

# --- code: điện thoại quay phim to + cao ngang mặt crowd (s10) ---
patch('envs.js',
"""    const ph = phoneProp(); ph.scale.setScalar(0.85);
    ph.position.set(0.18, 1.62, 0.42); ph.rotation.x = -0.15; ph.visible = false; // v34 quay phim s10""",
"""    const ph = phoneProp(); ph.scale.setScalar(1.35);
    ph.position.set(0.18, 1.86, 0.48); ph.rotation.x = -0.15; ph.visible = false; // v35 quay phim s10 to/cao, đọc được từ xa""")

# --- s05/s07: bảng hết crop mép trái frame cuối (camera target người nói) ---
by['s05']['event'].update(signX=1.9, signScale=0.70)
by['s07']['event'].update(signX=2.3, signScale=0.68)

# --- s06: bạn ngã góc phải tiền cảnh, ngã sớm, lớp thôi vỗ tay đúng beat ---
npc06 = char('s06', 'npc')
npc06.update(x=-0.45, z=-0.95)
npc06['actions'] = [{'action': 'walk', 'at': 0.02, 'span': 0.26, 'toX': -0.62, 'toZ': -0.95, 'endRy': -0.4},
                    {'action': 'fall', 'at': 0.32, 'span': 0.3, 'hold': 'end'}]
by['s06']['crowdReact'] = {'kind': 'clap', 'at': 0.05, 'until': 0.34}
by['s06']['shots'] = [{'preset': 'medium', 'target': 0, 'at_frac': 0, 'dur_frac': 0.5},
                      {'preset': 'medium', 'target': 2, 'at_frac': 0.5, 'dur_frac': 0.5}]

# --- s08: chăn phủ đùi thật, mẹ sát mép chăn ---
by['s08']['event'].update(y=1.38, z=-1.62, scale=0.72, signDy=1.35)
me08 = char('s08', 'me')
me08['actions'] = [{'action': 'walk', 'at': 0.02, 'span': 0.38, 'toX': -2.5, 'toZ': -1.5, 'endRy': 0.5},
                   {'action': 'tuck_blanket', 'at': 0.44, 'span': 0.5, 'hold': 'end'}]

# --- s12: Nam vào khung shot đầu; s15: hết chạm đầu ---
by['s12']['shots'] = [{'preset': 'medium', 'target': 1, 'at_frac': 0, 'dur_frac': 0.5},
                      {'preset': 'medium', 'target': 0, 'at_frac': 0.5, 'dur_frac': 0.5}]
nam15 = char('s15', 'nam')
nam15['actions'] = [{'action': 'walk', 'at': 0.05, 'span': 0.35, 'toX': -0.7, 'toZ': -1.85, 'endRy': -0.6},
                    {'action': 'nod', 'at': 0.55, 'span': 0.35}]
by['s15']['shots'] = [{'preset': 'medium', 'target': 0, 'at_frac': 0, 'dur_frac': 0.55},
                      {'preset': 'medium', 'target': 1, 'at_frac': 0.55, 'dur_frac': 0.45}]

# --- s17: áo khoác căn đúng tâm em bé, hơi sau mặt em bé ---
by['s17']['event'].update(x=-2.25, z=-1.44, y=1.0)

json.dump(ep, open(path, 'w'), ensure_ascii=False, indent=1)
print('v35 s08 blanket y', by['s08']['event']['y'], '| s06 npc', char('s06','npc')['x'],
      '| s17 jacket x', by['s17']['event']['x'], '| s05 signX', by['s05']['event']['signX'])

# --- spot QC v35 lượt 1: chăn thành tấm ngang hông, bạn ngã khuất sau bàn ---
# chăn: hạ xuống đùi + vạt trước dài/rõ màu hồng trong envs.js
if '0.40,0.06,bd' in open(os.path.join(SRC,'envs.js')).read():
    patch('envs.js',
    "      add(rbox(1.7,0.40,0.06,bd,0.02),0,0.32,0.53); break; }",
    "      add(rbox(1.7,0.92,0.07,bd,0.02),0,0.06,0.53); add(box(1.72,0.10,0.08,C.cream),0,-0.38,0.53); break; } // v35 vạt chăn rủ dài")
by['s08']['event'].update(y=1.12, z=-1.58, scale=0.85, signDy=1.55)
# bạn ngã: tiền cảnh giữa khung, không sau bàn phải
npc06 = char('s06', 'npc')
npc06.update(x=-1.8, z=-0.78)
npc06['actions'] = [{'action': 'walk', 'at': 0.02, 'span': 0.26, 'toX': -1.95, 'toZ': -0.78, 'endRy': -0.4},
                    {'action': 'fall', 'at': 0.32, 'span': 0.3, 'hold': 'end'}]
json.dump(ep, open(path, 'w'), ensure_ascii=False, indent=1)
print('v35b s08 y', by['s08']['event']['y'], 's06 npc x', npc06['x'])

# --- spot QC v35 lượt 2: vạt chăn đọc thành bảng mauve -> hồng sáng + nếp gấp dọc ---
patch('envs.js',
"      add(rbox(1.7,0.92,0.07,bd,0.02),0,0.06,0.53); add(box(1.72,0.10,0.08,C.cream),0,-0.38,0.53); break; } // v35 vạt chăn rủ dài",
"""      add(rbox(1.7,0.78,0.07,bc,0.02),0,0.13,0.53);
      for(const fx of [-0.55,0,0.55]) add(box(0.09,0.74,0.03,bl),fx,0.13,0.58);
      add(box(1.72,0.10,0.08,C.cream),0,-0.24,0.53); break; } // v35 vạt chăn hồng + nếp gấp""")
by['s08']['event'].update(y=1.2, scale=0.78)
json.dump(ep, open(path, 'w'), ensure_ascii=False, indent=1)
print('v35c s08 y', by['s08']['event']['y'])
by['s08']['event'].update(signDy=0.55)  # spot QC: sign crop mép trên khi scale chăn tăng
json.dump(ep, open(path, 'w'), ensure_ascii=False, indent=1)
print('v35d s08 signDy', by['s08']['event']['signDy'])
