#!/usr/bin/env python3
"""101 v33 — vòng 12 vòng lặp cartoon 12h (2026-12-15 ~09:02).
Tự QC v32 sheet1+4: (1) s01 Linh không nhìn bảng dù lời kể 'nhìn bảng rồi
nhìn Nam'; (2) s02 mẹ đau lưng dáng thẳng, Nam crop frame đầu; (3) s03 Nam
recoil/shock trước tin 'mất sạch'; (4) s04 Linh chỉ tay vô cớ; (5) s05 Linh
hỏi ngoài khung, Nam cười trong beat im lặng; (6) s17 bảng CHE MƯA crop,
áo khoác hộp xanh sau lưng em bé phơi mưa phía trước; (7) s19 Linh chia cháo
chỉ ló mép phải frame cuối.
ChatGPT vòng này: login wall 09:02-09:03 (auth/login 'Log in or sign up',
tab đã đóng, chưa gửi text) — tự phản biện P0 narration-evidence/attention/
reaction đúng nguyên nhân.
Code: character.js grip 'tray_stoop' (bưng bát + khom lưng đau), envs.js áo
khoác vạt trước rộng/đưa trước + mũ trùm vươn trước che đầu em bé.
Data: s01 Linh eyeline bảng->Nam; s02 mẹ tray_stoop, Nam vào khung; s03 Nam
smile/think -> shock/recoil đúng beat mất sạch, Linh vào khung; s04 bỏ point;
s05 Linh vào khung + shot2 medium target Linh, Nam smile->sad lúc im lặng;
s17 signX kéo vào hết crop; s19 shot wide + medium, Linh tiền cảnh phải.
Backup v32: episodes/101_v32.json.bak, character/envs/player_v32.js.bak,
render-bundle_101_v32.zip, mix_101_v32.zip.
"""
import json, os, shutil
SRC = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(SRC, 'episodes/101.json')
bak = os.path.join(SRC, 'episodes/101_v32.json.bak')
if not os.path.exists(bak): shutil.copy(path, bak)
ep = json.load(open(path)); by = {s['id']: s for s in ep['scenes']}
def char(sid, who): return next(c for c in by[sid]['chars'] if c['who'] == who)
def patch(fname, old, new):
    p = os.path.join(SRC, fname); s = open(p).read()
    if new in s: return
    assert old in s, (fname, old[:60])
    open(p, 'w').write(s.replace(old, new, 1))

# --- code: grip tray_stoop — bưng bát mà lưng đau khom (s02 mẹ) ---
patch('character.js',
 "  } else if (grip === 'basket') {",
 """  } else if (grip === 'tray_stoop') { // v33 bưng bát + khom lưng đau (101 s02 mẹ)
    u.armL.rotation.set(-0.88, 0, -0.38); u.armR.rotation.set(-0.88, 0, 0.38);
    u.elbowL.rotation.x = -0.55; u.elbowR.rotation.x = -0.55;
    u.torso.rotation.x += 0.24; u.headG.rotation.x += 0.10; // lưng khom, đầu cúi theo
    u.body.position.y -= 0.06;
  } else if (grip === 'basket') {""")
# --- code: áo khoác vạt trước phủ thân em bé + mũ vươn trước (s17) ---
patch('envs.js',
 """      for(const sx of [-1,1]){ const flap=add(rbox(0.34,1.05,0.09,C.blue,0.05),0.44*sx,0.95,0.10);
        flap.rotation.z=-0.16*sx; // vạt xòe ra ở gấu như vải rủ
        add(box(0.35,0.12,0.10,C.white),0.52*sx,0.52,0.11);""",
 """      for(const sx of [-1,1]){ const flap=add(rbox(0.44,1.10,0.09,C.blue,0.05),0.36*sx,0.95,0.24);
        flap.rotation.z=-0.16*sx; flap.rotation.y=0.22*sx; // v33 vạt trước rộng, ôm quanh thân em bé
        add(box(0.45,0.12,0.10,C.white),0.44*sx,0.52,0.25);""")
patch('envs.js',
 """      add(rbox(0.86,0.2,0.62,C.blue,0.07),0,1.80,-0.06);
      add(box(0.87,0.09,0.63,C.white),0,1.68,-0.06);
      const hl=add(rbox(0.18,0.62,0.5,C.blue,0.05),-0.42,1.44,-0.06); hl.rotation.z=0.12;
      const hr=add(rbox(0.18,0.62,0.5,C.blue,0.05),0.42,1.44,-0.06); hr.rotation.z=-0.12; break; }""",
 """      const hood=add(rbox(0.88,0.2,0.78,C.blue,0.07),0,1.82,0.04); hood.rotation.x=0.16; // v33 mũ vươn trước che mưa
      add(box(0.89,0.09,0.79,C.white),0,1.70,0.04);
      const hl=add(rbox(0.18,0.62,0.62,C.blue,0.05),-0.42,1.44,0.02); hl.rotation.z=0.12;
      const hr=add(rbox(0.18,0.62,0.62,C.blue,0.05),0.42,1.44,0.02); hr.rotation.z=-0.12; break; }""")

# --- data s01: Linh nhìn bảng trước, rồi nhìn Nam rất lâu ---
linh01 = char('s01', 'linh')
linh01.update(lookAtWho='event', look2={'who': 'nam', 'at': 0.55})
# --- data s02: mẹ khom lưng đau, Nam vào khung ---
char('s02', 'me')['grip'] = 'tray_stoop'
char('s02', 'nam').update(x=-0.85)
# --- data s03: phản ứng đúng nguyên nhân 'mất sạch' cuối cảnh ---
nam03 = char('s03', 'nam')
nam03.update(expr='smile', exprAt=0.74, expr2='shock')
nam03['actions'] = [{'action': 'think', 'at': 0.02, 'span': 0.62},
                    {'action': 'recoil', 'at': 0.72, 'span': 0.26}]
char('s03', 'linh').update(x=0.05)
# --- data s04: Linh hết chỉ tay vô cớ, chỉ nhìn + lắc đầu trễ nhịp ---
char('s04', 'linh')['actions'] = [{'action': 'idle', 'at': 0.02, 'span': 0.55},
                                  {'action': 'headshake', 'at': 0.62, 'span': 0.32}]
# --- data s05: Linh hỏi trong khung, Nam hết cười lúc im lặng ---
char('s05', 'linh').update(x=0.05, z=-2.15)
by['s05']['shots'][1] = {'preset': 'medium', 'target': 2, 'at_frac': 0.55, 'dur_frac': 0.45}
nam05 = char('s05', 'nam'); nam05.update(exprAt=0.82, expr2='sad')
# --- data s17: bảng CHE MƯA hết crop ---
by['s17']['event'].update(signX=1.35) # spot QC: 2.0 vẫn crop mép phải
# --- data s19: cả ba người trong khung, Linh tiền cảnh phải ---
by['s19']['shots'] = [{'preset': 'medium', 'target': 1, 'at_frac': 0, 'dur_frac': 0.55}, # spot QC: wide crop mẹ mép trái
                      {'preset': 'medium', 'target': 1, 'at_frac': 0.55, 'dur_frac': 0.45}]
char('s19', 'linh').update(x=-0.35, z=-1.85)

json.dump(ep, open(path, 'w'), ensure_ascii=False, indent=1)
print('v33 s01 linh look', linh01['lookAtWho'], linh01['look2'],
      '| s03 nam', nam03['expr'], nam03['exprAt'], nam03['expr2'],
      '| s05 shot2', by['s05']['shots'][1], '| s17 signX', by['s17']['event']['signX'],
      '| s19 shots', by['s19']['shots'])
