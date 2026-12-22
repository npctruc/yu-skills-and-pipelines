#!/usr/bin/env python3
"""101 v34 — vòng 13 vòng lặp cartoon 12h (2026-12-15 ~09:34, Ken restart máy,
tiếp nối vòng 12/v33).
Tự QC v33 sheet1+2, narration-evidence s06-s10: (1) s06 'cả lớp tranh nhau'
không có lớp; (2) s07 mẹ hỏi nhưng mẹ ngoài khung cả 3 frame, Nam cười suốt
beat im lặng, bảng 55 từ đầu cảnh, không crowd vỗ tay; (3) s08 chăn tấm hồng
ngang chân, Nam ngồi tỉnh; (4) s09 bảng 70 từ đầu, Linh nói không action nói,
Nam grin suốt; (5) s10 bảng 85 từ đầu, Nam nhìn bảng từ sớm, crowd vỗ tay thay
quay phim.
ChatGPT vòng này: login wall 09:34 (auth/login 'Log in or sign up', tab đã
đóng, chưa gửi text) — tự phản biện P0 narration-evidence/attention/reaction.
Code: envs.js crowdReact 'film' (giơ điện thoại quay, phone ẩn sẵn trên crowd)
+ 'until' (phản ứng tắt đúng beat, vd lớp vỗ tay rồi thôi khi bạn ngã).
Data: bảng 3 trạng thái đúng lời kể s07 40->55->ĐIỂM?, s09 55->70->VÌ BẢNG?,
s10 70->85->NHÌN BẢNG; s06 crowd lớp clap tắt lúc bạn ngã; s07 mẹ vào khung +
shot2 target mẹ + Nam cười->buồn im lặng + crowd clap; s08 Nam sleepy + chăn
phủ đùi; s09 Linh talk cuối + Nam grin->sad; s10 film + eyeline bảng đúng beat
cảm ơn; s19 shot1 target mẹ hết crop giữa cảnh.
Backup v33: episodes/101_v33.json.bak, character/envs/player_v33.js.bak,
render-bundle_101_v33.zip, mix_101_v33.zip.
"""
import json, os, shutil
SRC = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(SRC, 'episodes/101.json')
for src, bak in [(path, 'episodes/101_v33.json.bak'),
                 ('character.js', 'character_v33.js.bak'),
                 ('envs.js', 'envs_v33.js.bak'),
                 ('player.js', 'player_v33.js.bak'),
                 ('render-bundle_101_visualfix.zip', 'render-bundle_101_v33.zip'),
                 ('mix_101.zip', 'mix_101_v33.zip')]:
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

# --- code: phone ẩn sẵn trên crowd, chỉ hiện khi crowdReact 'film' ---
patch('envs.js',
"""    ch.scale.setScalar(0.92 + R() * 0.14);
    g.add(ch);""",
"""    ch.scale.setScalar(0.92 + R() * 0.14);
    const ph = phoneProp(); ph.scale.setScalar(0.85);
    ph.position.set(0.18, 1.62, 0.42); ph.rotation.x = -0.15; ph.visible = false; // v34 quay phim s10
    ch.add(ph); ch.userData.filmPhone = ph;
    g.add(ch);""")
# --- code: crowdReact 'film' + 'until' tắt phản ứng đúng beat ---
patch('envs.js',
"      const k = Math.max(0, Math.min(1, (t - crowdReact.at - (idx % 5) * 0.035) / 0.08));",
"""      let k = Math.max(0, Math.min(1, (t - crowdReact.at - (idx % 5) * 0.035) / 0.08));
      if (crowdReact.until != null) k *= Math.max(0, Math.min(1, (crowdReact.until - t) / 0.08)); // v34 tắt đúng beat""")
patch('envs.js',
"""        } else { // 'turn': quay đầu/thân nhìn về phía hành động chính""",
"""        } else if (crowdReact.kind === 'film') { // v34 giơ điện thoại quay (101 s10)
          m.ch.rotation.y += (0.15 - m.ch.rotation.y) * k;
          u.armL.rotation.x = -1.55 * k; u.armR.rotation.x = -1.55 * k;
          u.armL.rotation.z = 0.18 * k; u.armR.rotation.z = -0.18 * k;
          u.elbowL.rotation.x = -0.25 * k; u.elbowR.rotation.x = -0.25 * k;
          u.headG.rotation.y *= (1 - k);
          if (m.ch.userData.filmPhone) m.ch.userData.filmPhone.visible = k > 0.35;
        } else { // 'turn': quay đầu/thân nhìn về phía hành động chính""")
patch('envs.js',
"""    // v24 reaction overlay: sự kiện lan truyền lệch pha 0/0.03/0.06... theo người,""",
"""    if (m.ch.userData.filmPhone && !(crowdReact && crowdReact.kind === 'film')) m.ch.userData.filmPhone.visible = false;
    // v24 reaction overlay: sự kiện lan truyền lệch pha 0/0.03/0.06... theo người,""")

# --- s06: cả lớp thật, vỗ tay tranh việc tốt rồi thôi khi bạn ngã ---
by['s06']['props'] = {'crowd': 5, 'crowdZ': [-3.6, -3.0], 'crowdY': 0, 'crowdX': [-4.2, 0.6], 'crowdSeed': 106}
by['s06']['crowdReact'] = {'kind': 'clap', 'at': 0.05, 'until': 0.42}
# --- s07: mẹ vào khung hỏi, Nam im lặng buồn, bảng 40->55->ĐIỂM? ---
char('s07', 'me').update(x=-0.15, z=-2.0)
by['s07']['shots'][1] = {'preset': 'medium', 'target': 2, 'at_frac': 0.55, 'dur_frac': 0.45}
nam07 = char('s07', 'nam'); nam07.update(exprAt=0.8, expr2='sad')
by['s07']['event'].update(before='40 ĐIỂM', after='55 ĐIỂM', after2='ĐIỂM?', signAt=0.34, signAt2=0.62, signX=1.4) # spot QC: signX cũ crop ĐIỂM? frame cuối
by['s07']['crowdReact'] = {'kind': 'clap', 'at': 0.28, 'until': 0.58}
# --- s08: Nam ngủ, chăn phủ đùi ---
char('s08', 'nam').update(expr='sleepy')
by['s08']['event'].update(y=0.95, z=-1.88, scale=0.62) # spot QC: y0,68 chăn vẫn ngang chân
# --- s09: bảng 55->70->VÌ BẢNG?, Linh nói thật, Nam hết grin khi nghe ---
by['s09']['event'].update(before='55 ĐIỂM', after='70 ĐIỂM', after2='VÌ BẢNG?', signAt=0.22, signAt2=0.76)
char('s09', 'linh')['actions'] = [{'action': 'idle', 'at': 0.02, 'span': 0.52},
                                  {'action': 'nod', 'at': 0.56, 'span': 0.2},
                                  {'action': 'talk', 'at': 0.8, 'span': 0.2, 'talk': True}]
nam09 = char('s09', 'nam'); nam09.update(exprAt=0.8, expr2='sad')
by['s09']['crowdReact'] = {'kind': 'clap', 'at': 0.08, 'until': 0.45}
# --- s10: bảng 70->85->NHÌN BẢNG, crowd quay phim, eyeline đúng beat ---
by['s10']['event'].update(before='70 ĐIỂM', after='85 ĐIỂM', after2='NHÌN BẢNG', signAt=0.48, signAt2=0.78)
nam10 = char('s10', 'nam')
nam10.update(lookAtWho='npc', look2={'who': 'event', 'at': 0.72})
nam10['actions'] = [{'action': 'kneel_look', 'at': 0.02, 'span': 0.68, 'grip': 'repair'},
                    {'action': 'point', 'at': 0.74, 'span': 0.24}]
char('s10', 'npc').pop('look2', None)
by['s10']['crowdReact'] = {'kind': 'film', 'at': 0.16}
# --- s19: shot đầu target mẹ, hết crop nửa người giữa cảnh ---
by['s19']['shots'] = [{'preset': 'medium', 'target': 0, 'at_frac': 0, 'dur_frac': 0.5},
                      {'preset': 'medium', 'target': 1, 'at_frac': 0.5, 'dur_frac': 0.5}]

json.dump(ep, open(path, 'w'), ensure_ascii=False, indent=1)
print('v34 s07 sign', by['s07']['event']['before'], by['s07']['event']['after'], by['s07']['event']['after2'],
      '| s09 sign', by['s09']['event']['before'], by['s09']['event']['after'],
      '| s10 react', by['s10']['crowdReact'], '| s06 crowd', by['s06']['props']['crowd'])
