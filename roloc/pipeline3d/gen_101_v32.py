#!/usr/bin/env python3
"""101 v32 — vòng 11 vòng lặp cartoon 12h (2026-12-15 ~08:16).
Tự QC v31 sheet3+4 + zoom crop s11/s13/s16/s17/s19: (1) s11 frame đầu em bé
ngoài khung, chỉ bảng EM BÉ LẠC nói thay; (2) s13 ông bán hàng clone Ông Tư
áo xanh mặt buồn lẫn crowd; (3) s16 Linh hug tay che mặt, em bé đứng riêng
mép phải, Nam cười nhìn Linh; (4) s17 bảng KHÔNG AI bị đầu Nam che, em bé
lơ lửng cạnh Nam tay đỡ chưa rõ; (5) s19 'sáng hôm sau mẹ vẫn đau' nhưng cửa
sổ tối đen, mẹ cười thẳng, Linh crop nửa người, mặt Nam bị mẹ che, bát chưa
sang tay Nam; (6) s20 crowd vỗ tay + cười tươi lệch câu hỏi triết lý, Ông Tư
crop mép phải.
ChatGPT vòng này: login wall 08:18 (auth/login 'Log in or sign up', tab đã
đóng, chưa gửi text) — tự phản biện P0 narration-evidence/blocking/grip.
Code: envs.js windowUnit morning (trời sáng + mặt trời), player.js living_room
props.morning + event follow2 (prop trao tay mượt qua beat), character.js grip
carry hai tay nâng rõ hơn.
Data: s11 shot đầu wide target em bé; s13 vendor job tạp dề/mũ + tay chạm
thùng, Ông Tư lùi nền; s16 em bé giữa Nam-Linh, Linh nắm tay (support), Nam
scared->determined; s17 bảng nâng/dời khỏi đầu, em bé sát ngực Nam; s19
morning, mẹ sad->smile, tách 3 người, bát follow2 sang tay Nam 0.72; s20 bỏ
vỗ tay, Linh gật, Ông Tư vào khung.
Backup v31: episodes/101_v31.json.bak, character/envs/player_v31.js.bak,
render-bundle_101_v31.zip, mix_101_v31.zip.
"""
import json, os, shutil
SRC = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(SRC, 'episodes/101.json')
bak = os.path.join(SRC, 'episodes/101_v31.json.bak')
if not os.path.exists(bak): shutil.copy(path, bak)
ep = json.load(open(path)); by = {s['id']: s for s in ep['scenes']}
def char(sid, who): return next(c for c in by[sid]['chars'] if c['who'] == who)
def patch(fname, old, new):
    p = os.path.join(SRC, fname); s = open(p).read()
    if new in s: return
    assert old in s, (fname, old[:60])
    open(p, 'w').write(s.replace(old, new, 1))

# --- code: cửa sổ sáng sớm (s19 'sáng hôm sau' phải THẤY sáng) ---
patch('envs.js',
 "export function windowUnit({ lit = false, curtain = 0x7a4a6e } = {}) {",
 "export function windowUnit({ lit = false, curtain = 0x7a4a6e, morning = false } = {}) {")
patch('envs.js',
 """  const glass = new THREE.Mesh(new THREE.PlaneGeometry(1.66, 2.06),
    lit ? new THREE.MeshStandardMaterial({ color: 0x2a3a6e, emissive: 0x1c2c58, emissiveIntensity: 0.7 }) : mat(0x141c3e, 0.35));
  glass.position.z = 0.09; g.add(glass);""",
 """  const glass = new THREE.Mesh(new THREE.PlaneGeometry(1.66, 2.06),
    morning ? new THREE.MeshStandardMaterial({ color: 0xbfe3f2, emissive: 0x9fd0e8, emissiveIntensity: 0.85 })
    : lit ? new THREE.MeshStandardMaterial({ color: 0x2a3a6e, emissive: 0x1c2c58, emissiveIntensity: 0.7 }) : mat(0x141c3e, 0.35));
  glass.position.z = 0.09; g.add(glass);
  if (morning) { // v32 mặt trời + vệt mây sáng: sáng hôm sau đọc được tắt tiếng
    const sun = new THREE.Mesh(new THREE.CircleGeometry(0.30, 24),
      new THREE.MeshBasicMaterial({ color: 0xffd23e }));
    sun.position.set(-0.42, 0.55, 0.10); g.add(sun);
    for (const [cx, cy, cw] of [[0.35, 0.62, 0.85], [-0.15, -0.35, 1.1]]) {
      const cloud = rbox(cw, 0.16, 0.03, 0xffffff, 0.07);
      cloud.position.set(cx, cy, 0.10); g.add(cloud);
    }
  }""")
patch('player.js',
 "const win = E.windowUnit({}); win.position.set(-3.6, 2.9, -5.35); scene.add(win);",
 "const win = E.windowUnit({ morning: !!p.morning }); win.position.set(-3.6, 2.9, -5.35); scene.add(win); // v32 s19 sáng sớm")
# --- code: event follow2 — prop trao sang chủ mới mượt qua beat (bát cháo s19) ---
patch('player.js',
 """          const bx = spec.event.x ?? 2.05, bz = spec.event.z ?? -2.15;
          ud.eventProp.position.x = bx + dx; ud.eventProp.position.z = bz + dz;""",
 """          const bx = spec.event.x ?? 2.05, bz = spec.event.z ?? -2.15;
          let px = bx + dx, pz = bz + dz;
          const f2 = spec.event.follow2; // v32 trao prop: chủ 1 -> chủ 2, blend 0.14
          if (f2 && t >= (f2.at ?? 0.7)) {
            const o2 = chars.find(c => c.spec.who === f2.who);
            if (o2) {
              const k = ease(clamp01((t - (f2.at ?? 0.7)) / 0.14));
              px = px + ((spec.event.x2 ?? bx) + (o2.ch.position.x - o2.x0) - px) * k;
              pz = pz + ((spec.event.z2 ?? bz) + (o2.ch.position.z - o2.z0) - pz) * k;
            }
          }
          ud.eventProp.position.x = px; ud.eventProp.position.z = pz;""")
patch('player.js',
 "if (sg) sg.position.x = (spec.event.signX || 0) - dx / (spec.event.scale || 1);",
 "if (sg) sg.position.x = (spec.event.signX || 0) - (px - bx) / (spec.event.scale || 1); // v32 sign đứng yên khi prop trao tay")
# --- code: grip carry nâng rõ hai tay đỡ dưới em bé ---
patch('character.js',
 """    u.armL.rotation.set(-0.78, 0, -0.52); u.armR.rotation.set(-0.78, 0, 0.52);
    u.elbowL.rotation.x = -1.02; u.elbowR.rotation.x = -1.02;""",
 """    u.armL.rotation.set(-0.98, 0, -0.34); u.armR.rotation.set(-0.98, 0, 0.34); // v32 tay nâng cao, cẳng tay ngang đỡ em
    u.elbowL.rotation.x = -1.18; u.elbowR.rotation.x = -1.18;""")

# --- data s11: wide establishing target em bé, em bé tiền cảnh giữa khung ---
by['s11']['shots'][0] = {'preset': 'wide', 'target': 0, 'at_frac': 0, 'dur_frac': 0.55}
char('s11', 'emBe').update(x=-0.55, z=-1.0)
# --- data s13: vendor đúng nghề, Ông Tư lùi nền quay đi ---
vend = char('s13', 'npc')
vend.update(job='vendor', x=-0.35, z=-1.95, expr='smile')
vend['actions'] = [{'action': 'idle', 'at': 0.02, 'span': 0.5, 'grip': 'repair'},
                   {'action': 'bow', 'at': 0.58, 'span': 0.34}]
char('s13', 'ongTu').update(x=0.45, z=-2.5)
# --- data s16: em bé giữa, Linh nắm tay, Nam khựng -> quyết ---
char('s16', 'emBe').update(x=-0.72, z=-1.28, y=0.18)
linh16 = char('s16', 'linh')
linh16.update(expr='scared', lookAtWho='emBe')
linh16['actions'] = [{'action': 'idle', 'at': 0.02, 'span': 0.92, 'grip': 'support'}]
nam16 = char('s16', 'nam'); nam16.update(expr='scared', exprAt=0.68, expr2='determined')
# --- data s17: bảng khỏi đầu Nam, em bé sát ngực ---
ev17 = by['s17']['event']; ev17.update(signX=2.6, signDy=0.9)
em17 = char('s17', 'emBe'); em17.update(x=-2.25, z=-1.35)
em17['actions'][1].update(toX=-0.9, toZ=-1.35)
# --- data s19: sáng sớm, mẹ đau -> cười, tách người, bát sang tay Nam ---
by['s19'].setdefault('props', {})['morning'] = True
me19 = char('s19', 'me'); me19.update(x=-2.7, expr='sad', exprAt=0.43, expr2='smile')
char('s19', 'nam').update(x=-1.35, z=-1.5)
char('s19', 'linh').update(x=-0.55, z=-2.0)
ev19 = by['s19']['event']
ev19.update(follow2={'who': 'nam', 'at': 0.72}, x2=-1.6, z2=-1.22)
# --- data s20: hết ăn mừng, Ông Tư vào khung ---
by['s20'].pop('crowdReact', None)
by['s20']['props']['crowd'] = 4
char('s20', 'ongTu').update(x=0.05, z=-2.15)
linh20 = char('s20', 'linh')
linh20['actions'] = [{'action': 'nod', 'at': 0.3, 'span': 0.6}]

json.dump(ep, open(path, 'w'), ensure_ascii=False, indent=1)
print('v32 s11 shot', by['s11']['shots'][0], '| s13 vendor job', vend.get('job'),
      '| s17 sign', ev17['signX'], ev17['signDy'], '| s19 morning', by['s19']['props'].get('morning'),
      'follow2', ev19.get('follow2'), '| s20 crowdReact', by['s20'].get('crowdReact'))
