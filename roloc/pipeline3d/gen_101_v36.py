#!/usr/bin/env python3
"""101 v36 — vòng 15 vòng lặp cartoon 12h (2026-12-15 ~10:31).
ChatGPT (10:30, Chrome Ken, text only) phản biện v35: chưa xem footage nên
không chấm chính thức, dự kiến 61-66/100; v35 sửa triệu chứng chưa chứng
minh sửa hệ thống; tay-đạo cụ chưa chính xác là lỗi lớn; vòng 15 không thêm
hiệu ứng, sửa hệ điểm tiếp xúc + chuyển trọng lượng, 5 khoảnh khắc nguy
hiểm: mẹ bưng cháo (s02), nhân vật ngã (s06), trao nhận (bát s19), chăn+tay
(s08), đám đông+bảng LED (s10).
Tự QC v35 sheet1-2 (không tự chấm): s02 tay mẹ chưa đỡ dưới đáy bát, thân
thẳng khi đi; s06 bạn ngã nằm nhưng không có chuẩn bị/chống tay; s08 chăn
đọc như tấm ngang, tay mẹ không ép mép chăn; s10 điện thoại crowd giơ đồng
loạt cùng nhịp; s19 bát trao tay trượt ngang không có trọng lượng.
Sửa hệ thống (dùng lại mọi tập):
- character.js applyGrip(char,grip,o): điểm tiếp xúc theo loại prop
  (tray/tray_stoop tay xòe đỡ dưới vành bát, khuỷu gập; basket vai hạ +
  thân nghiêng bù; wallet/repair/support/carry tay chạm đúng điểm đỡ;
  grip 'phone' mới hai tay ôm điện thoại). tray_stoop khi walk: thân lắc
  chuyển trọng lượng theo bước + đầu bù ngược, bát không trượt khỏi tay.
- fall: anticipation khụy gối/vung tay lấy thăng bằng -> ngã -> một tay
  chống đất, nảy settle nhỏ, chân gập (không nằm đơ như tấm ván).
- tuck_blanket: hai tay ép mép chăn (arm -1.18, xòe ±0.34), mỗi nhịp vỗ
  thân dồn trọng lượng sang bên + hạ thấp = lực ép thấy được.
- envs.js crowd film/clap: lệch pha sâu hơn (idx%5)*0.06 + biên độ tay
  khác nhau theo người; chăn: vạt trước 3 đoạn rủ lệch độ dài + vạt bên
  + cuộn mép trên (trọng lượng vải, không còn tấm phẳng).
- player.js follow2 trao prop: cung nâng nhẹ giữa đường + lún nhận
  (weight dip) khi sang tay người nhận, sign vẫn đứng yên.
Backup v35: episodes/101_v35.json.bak, character/envs/player_v35.js.bak,
render-bundle_101_v35.zip, mix_101_v35.zip.
"""
import json, os, shutil
SRC = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(SRC, 'episodes/101.json')
for src, bak in [(path, 'episodes/101_v35.json.bak'),
                 ('character.js', 'character_v35.js.bak'),
                 ('envs.js', 'envs_v35.js.bak'),
                 ('player.js', 'player_v35.js.bak'),
                 ('render-bundle_101_visualfix.zip', 'render-bundle_101_v35.zip'),
                 ('mix_101.zip', 'mix_101_v35.zip')]:
    s = src if os.path.isabs(src) else os.path.join(SRC, src)
    b = os.path.join(SRC, bak)
    if os.path.exists(s) and not os.path.exists(b): shutil.copy(s, b)
ep = json.load(open(path)); by = {s['id']: s for s in ep['scenes']}
def patch(fname, old, new):
    p = os.path.join(SRC, fname); s = open(p).read()
    if new in s: return
    if old not in s: print('skip already-applied', fname, old[:40]); return
    open(p, 'w').write(s.replace(old, new, 1))

# --- character.js: fall có anticipation + tay chống + settle ---
patch('character.js',
"""    case 'fall': { // comic pratfall with bounce settle
      const k = Ease.gentle(seg(p, 0.1, 0.9));
      u.body.rotation.x = -1.25 * k; u.body.position.y = -0.55 * k + pulse(p, 0.55, 0.8) * 0.10;
      u.armL.rotation.z = -2.4 * k; u.armR.rotation.z = 2.4 * k;
      u.legL.rotation.x = 0.5 * k; u.legR.rotation.x = -0.35 * k;
      u.kneeL.rotation.x = 0.6 * k; squash(u, 1 - land * 0.10); break; }""",
"""    case 'fall': { // v36: mất thăng bằng (khụy+vung tay) -> ngã -> tay chống đất, nảy settle
      const anti = pulse(p, 0.02, 0.30);              // anticipation: khụy gối, tay vung tìm thăng bằng
      const k = Ease.gentle(seg(p, 0.28, 0.78));      // thân đổ sau khi đã mất thăng bằng
      const brace = Ease.out(seg(p, 0.62, 0.9));      // tay phải chống xuống sàn đỡ trọng lượng
      u.body.rotation.x = -1.18 * k + 0.10 * anti;
      u.body.position.y = -0.52 * k - 0.10 * anti + pulse(p, 0.72, 0.92) * 0.05;
      u.body.position.x = 0.06 * k;                   // trọng lượng dồn sang phía tay chống
      u.armL.rotation.z = -2.2 * k - 0.9 * anti; u.armL.rotation.x = -0.6 * anti;
      u.armR.rotation.z = 2.2 * k * (1 - brace) + 0.55 * brace;
      u.armR.rotation.x = -0.9 * brace; u.elbowR.rotation.x = -0.25 * brace;
      u.legL.rotation.x = 0.55 * k - 0.35 * anti; u.legR.rotation.x = -0.30 * k - 0.2 * anti;
      u.kneeL.rotation.x = 0.85 * k + 0.5 * anti; u.kneeR.rotation.x = 0.45 * k + 0.4 * anti;
      u.headG.rotation.x = -0.25 * k; squash(u, 1 - land * 0.08); break; }""")

# --- character.js: tuck_blanket tay ép mép chăn + dồn trọng lượng ---
patch('character.js',
"""    case 'tuck_blanket': { // lean over bed, both hands reach down to blanket edge, pat twice, stay
      const reach=Ease.inOut(seg(p,0.02,0.4)), pat=pulse(p,0.45,0.65)+pulse(p,0.7,0.9);
      u.torso.rotation.x=0.34*reach; u.headG.rotation.x=0.3*reach;
      u.armL.rotation.x=-0.95*reach-0.12*pat; u.armR.rotation.x=-0.95*reach-0.12*pat;
      u.armL.rotation.z=-0.18*reach; u.armR.rotation.z=0.18*reach;
      u.elbowL.rotation.x=-0.25*reach; u.elbowR.rotation.x=-0.25*reach;
      u.body.position.y-=0.06*reach; squash(u,1-0.02*reach); break; }""",
"""    case 'tuck_blanket': { // v36: hai tay ÉP mép chăn, mỗi nhịp vỗ thân dồn trọng lượng qua tay
      const reach=Ease.inOut(seg(p,0.02,0.4));
      const pat1=pulse(p,0.45,0.65), pat2=pulse(p,0.7,0.92), pat=pat1+pat2;
      u.torso.rotation.x=0.38*reach+0.07*pat; u.headG.rotation.x=0.3*reach+0.05*pat;
      u.armL.rotation.x=-1.18*reach-0.10*pat1; u.armR.rotation.x=-1.18*reach-0.10*pat2;
      u.armL.rotation.z=-0.34*reach; u.armR.rotation.z=0.34*reach; // tay xòe hai điểm ép trên mép chăn
      u.elbowL.rotation.x=-0.18*reach; u.elbowR.rotation.x=-0.18*reach; // khuỷu gần thẳng = truyền lực ép
      u.body.position.y-=0.06*reach+0.035*pat;      // thân hạ xuống theo lực ép
      u.body.position.x=0.045*(pat1-pat2);           // trọng lượng dồn sang tay đang vỗ
      squash(u,1-0.02*reach-0.015*pat); break; }""")

# --- character.js: applyGrip hệ điểm tiếp xúc + chuyển trọng lượng ---
patch('character.js', "function applyGrip(char, grip) {",
      "function applyGrip(char, grip, o = {}) { // v36 điểm tiếp xúc theo prop + trọng lượng")
patch('character.js',
"""  if (grip === 'tray') { // hai tay đỡ dưới bát/thùng trước bụng
    u.armL.rotation.set(-0.88, 0, -0.38); u.armR.rotation.set(-0.88, 0, 0.38);
    u.elbowL.rotation.x = -0.55; u.elbowR.rotation.x = -0.55;
    u.torso.rotation.x += 0.07;
  } else if (grip === 'tray_stoop') { // v33 bưng bát + khom lưng đau (101 s02 mẹ)
    u.armL.rotation.set(-0.88, 0, -0.38); u.armR.rotation.set(-0.88, 0, 0.38);
    u.elbowL.rotation.x = -0.55; u.elbowR.rotation.x = -0.55;
    u.torso.rotation.x += 0.24; u.headG.rotation.x += 0.10; // lưng khom, đầu cúi theo
    u.body.position.y -= 0.06;
  } else if (grip === 'basket') { // tay phía camera nắm quai giỏ bên hông
    u.armL.rotation.set(-0.12, 0, -0.58); u.elbowL.rotation.x = -0.30;
    u.torso.rotation.z += 0.05; // vai hạ phía giỏ nặng
  } else if (grip === 'wallet') { // tay phải cầm ví đưa về phía người bán
    u.armR.rotation.set(-1.08, 0, 0.22); u.elbowR.rotation.x = -0.32;
    u.armL.rotation.set(-0.45, 0, -0.30); u.elbowL.rotation.x = -0.55;
  } else if (grip === 'repair') { // hai tay chạm xe/thùng thấp phía trước
    u.armL.rotation.set(-1.02, 0, -0.30); u.armR.rotation.set(-1.02, 0, 0.30);
    u.elbowL.rotation.x = -0.22; u.elbowR.rotation.x = -0.22;
    u.torso.rotation.x += 0.16;
  } else if (grip === 'support') { // tay phải dưới khuỷu người kia, dìu đi
    u.armR.rotation.set(-0.92, 0, 0.42); u.elbowR.rotation.x = -0.68;
    u.torso.rotation.z += 0.04;
  } else if (grip === 'carry') { // v28 hai tay ôm đỡ em bé trước ngực (101 s17):
    // cẳng tay nâng ngang đỡ dưới lưng/mông em, thân nghiêng về phía em.
    u.armL.rotation.set(-0.98, 0, -0.34); u.armR.rotation.set(-0.98, 0, 0.34); // v32 tay nâng cao, cẳng tay ngang đỡ em
    u.elbowL.rotation.x = -1.18; u.elbowR.rotation.x = -1.18;
    u.torso.rotation.x += 0.13; u.torso.rotation.z += 0.03;
  }""",
"""  const walking = ['walk', 'run', 'march', 'sneak'].includes(o.action);
  const stepSway = walking ? Math.sin((o.lt ?? 0) * 5.0) : 0; // nhịp chuyển trọng lượng theo bước
  if (grip === 'tray') { // v36 hai bàn tay xòe đỡ DƯỚI vành bát, cẳng tay ngang chịu lực
    u.armL.rotation.set(-0.82, 0, -0.52); u.armR.rotation.set(-0.82, 0, 0.52);
    u.elbowL.rotation.x = -0.78; u.elbowR.rotation.x = -0.78;
    u.torso.rotation.x += 0.07; u.headG.rotation.x += 0.08; // mắt nhìn bát khi trao/nhận
  } else if (grip === 'tray_stoop') { // bưng bát + khom lưng đau, đi chậm dồn trọng lượng từng bước
    u.armL.rotation.set(-0.82, 0, -0.52); u.armR.rotation.set(-0.82, 0, 0.52);
    u.elbowL.rotation.x = -0.78; u.elbowR.rotation.x = -0.78;
    u.torso.rotation.x += 0.24 + Math.abs(stepSway) * 0.03;
    u.torso.rotation.z += stepSway * 0.045;          // thân lắc theo chân trụ
    u.headG.rotation.x += 0.10; u.headG.rotation.z -= stepSway * 0.03; // đầu bù ngược giữ bát thăng bằng
    u.body.position.y -= 0.06 + Math.abs(stepSway) * 0.02;
    u.body.position.x += stepSway * 0.03;
  } else if (grip === 'basket') { // tay nắm quai giỏ, vai hạ + thân nghiêng bù phía đối diện
    u.armL.rotation.set(-0.12, 0, -0.58); u.elbowL.rotation.x = -0.30;
    u.torso.rotation.z += 0.08 + stepSway * 0.02; u.headG.rotation.z -= 0.04;
    u.body.position.y -= 0.02;
  } else if (grip === 'wallet') { // tay phải cầm ví đưa ra, tay trái mở đón/chỉ
    u.armR.rotation.set(-1.08, 0, 0.22); u.elbowR.rotation.x = -0.32;
    u.armL.rotation.set(-0.45, 0, -0.30); u.elbowL.rotation.x = -0.55;
    u.torso.rotation.y -= 0.10; // thân xoay theo tay đưa ví
  } else if (grip === 'repair') { // hai tay chạm hai điểm trên xe/thùng, thân dồn lực về trước
    u.armL.rotation.set(-1.05, 0, -0.34); u.armR.rotation.set(-1.05, 0, 0.34);
    u.elbowL.rotation.x = -0.20; u.elbowR.rotation.x = -0.20;
    u.torso.rotation.x += 0.18; u.body.position.y -= 0.03;
  } else if (grip === 'support') { // tay phải dưới khuỷu người kia, thân nghiêng về phía người được dìu
    u.armR.rotation.set(-0.92, 0, 0.42); u.elbowR.rotation.x = -0.68;
    u.torso.rotation.z += 0.06 + stepSway * 0.02;
  } else if (grip === 'phone') { // v36 hai tay ôm hai cạnh điện thoại, đầu cúi nhìn màn hình
    u.armL.rotation.set(-0.95, 0, -0.30); u.armR.rotation.set(-0.95, 0, 0.30);
    u.elbowL.rotation.x = -0.85; u.elbowR.rotation.x = -0.85;
    u.headG.rotation.x += 0.28; u.torso.rotation.x += 0.06;
  } else if (grip === 'carry') { // hai cẳng tay ngang đỡ dưới lưng/mông em bé, thân nghiêng về phía em
    u.armL.rotation.set(-0.98, 0, -0.34); u.armR.rotation.set(-0.98, 0, 0.34);
    u.elbowL.rotation.x = -1.18; u.elbowR.rotation.x = -1.18;
    u.torso.rotation.x += 0.13 + Math.abs(stepSway) * 0.02; u.torso.rotation.z += 0.03 + stepSway * 0.03;
    u.body.position.y -= 0.03; // gối hơi chùng chịu trọng lượng em bé
  }""")
for old, new in [
  ("poseRest(char, o); applyGrip(char, o.grip); applySecondary(char, { ...o, action: act });",
   "poseRest(char, o); applyGrip(char, o.grip, o); applySecondary(char, { ...o, action: act });"),
  ("poseRest(char, o); applyGrip(char, o.grip); applySecondary(char, { ...o, action: 'idle' });",
   "poseRest(char, o); applyGrip(char, o.grip, o); applySecondary(char, { ...o, action: 'idle' });"),
  ("applyGrip(char, o.grip); // v23: tay giữ vật xuyên suốt action",
   "applyGrip(char, o.grip, o); // v36: tay giữ đúng điểm tiếp xúc xuyên suốt action"),
]:
    patch('character.js', old, new)

# --- envs.js: chăn rủ 3 đoạn lệch + vạt bên + cuộn mép (trọng lượng vải) ---
patch('envs.js',
"""      add(rbox(1.7,0.78,0.07,bc,0.02),0,0.13,0.53);
      for(const fx of [-0.55,0,0.55]) add(box(0.09,0.74,0.03,bl),fx,0.13,0.58);
      add(box(1.72,0.10,0.08,C.cream),0,-0.24,0.53); break; } // v35 vạt chăn hồng + nếp gấp""",
"""      // v36 vạt trước 3 đoạn rủ lệch độ dài/góc (vải nặng, không tấm phẳng)
      for(const [fx,fh,fr] of [[-0.57,0.66,0.06],[0,0.80,0],[0.57,0.70,-0.06]]){
        const flap=add(rbox(0.56,fh,0.07,bc,0.02),fx,0.52-fh/2,0.53); flap.rotation.x=fr; flap.rotation.z=fr*0.6;
        add(box(0.09,fh-0.06,0.03,bl),fx,0.52-fh/2,0.58);
        add(box(0.58,0.09,0.08,C.cream),fx,0.52-fh,0.53); }
      for(const sx of [-1,1]){ const side=add(rbox(0.07,0.55,0.95,bc,0.02),0.85*sx,0.25,0.05);
        side.rotation.z=0.08*sx; } // vạt bên rủ hai hông đùi
      const roll=cyl(0.09,0.09,1.7,bl,0,0.57,-0.42); roll.rotation.z=Math.PI/2; // cuộn mép trên chỗ tay ép
      break; } // v36 chăn có trọng lượng/rủ""")

# --- envs.js: crowd phản ứng lệch pha sâu + biên độ khác nhau ---
patch('envs.js',
"      let k = Math.max(0, Math.min(1, (t - crowdReact.at - (idx % 5) * 0.035) / 0.08));",
"      let k = Math.max(0, Math.min(1, (t - crowdReact.at - (idx % 5) * 0.06) / 0.10)); // v36 lan truyền lệch pha rõ")
patch('envs.js',
"""          u.armL.rotation.x = -1.55 * k; u.armR.rotation.x = -1.55 * k;""",
"""          const raise = 1.35 + (idx % 3) * 0.18; // v36 mỗi người giơ điện thoại cao thấp khác nhau
          u.armL.rotation.x = -raise * k; u.armR.rotation.x = -raise * k;""")

# --- player.js: trao prop có cung nâng + lún nhận trọng lượng ---
patch('player.js',
"""            if (o2) {
              const k = ease(clamp01((t - (f2.at ?? 0.7)) / 0.14));
              px = px + ((spec.event.x2 ?? bx) + (o2.ch.position.x - o2.x0) - px) * k;
              pz = pz + ((spec.event.z2 ?? bz) + (o2.ch.position.z - o2.z0) - pz) * k;
            }""",
"""            if (o2) {
              const rawK = clamp01((t - (f2.at ?? 0.7)) / 0.14);
              const k = ease(rawK);
              px = px + ((spec.event.x2 ?? bx) + (o2.ch.position.x - o2.x0) - px) * k;
              pz = pz + ((spec.event.z2 ?? bz) + (o2.ch.position.z - o2.z0) - pz) * k;
              // v36 trao nhận có trọng lượng: nâng cung nhẹ giữa đường, lún xuống khi tay nhận đỡ
              ud.eventProp.position.y = (spec.event.y ?? 0) + Math.sin(rawK * Math.PI) * 0.10
                - Math.sin(Math.min(1, Math.max(0, (rawK - 0.75) / 0.25)) * Math.PI) * 0.05;
            }""")

json.dump(ep, open(path, 'w'), ensure_ascii=False, indent=1)
print('v36 ok: fall/tuck/grip-contact/blanket-drape/crowd-stagger/handoff-weight')

# --- spot QC v36 lượt 1: tay tray xòe ±0.52 quá rộng, bát lơ lửng cạnh thân
# s02 -> tay hội tụ dưới đáy bát: arm x -0.68, z ±0.24, khuỷu -0.98 ---
for _ in range(2):
    _p=os.path.join(SRC,'character.js'); _s=open(_p).read()
    if '-0.82, 0, -0.52' in _s:
        open(_p,'w').write(_s.replace('-0.82, 0, -0.52','-0.68, 0, -0.24').replace('-0.82, 0, 0.52','-0.68, 0, 0.24').replace('u.elbowL.rotation.x = -0.78; u.elbowR.rotation.x = -0.78;','u.elbowL.rotation.x = -0.98; u.elbowR.rotation.x = -0.98; // cẳng tay ngang, hai tay gặp nhau dưới đáy bát'))
    patch('character.js',
    """    u.armL.rotation.set(-0.82, 0, -0.52); u.armR.rotation.set(-0.82, 0, 0.52);
    u.elbowL.rotation.x = -0.78; u.elbowR.rotation.x = -0.78;""",
    """    u.armL.rotation.set(-0.68, 0, -0.24); u.armR.rotation.set(-0.68, 0, 0.24);
    u.elbowL.rotation.x = -0.98; u.elbowR.rotation.x = -0.98; // cẳng tay ngang, hai tay gặp nhau dưới đáy bát""")
print('v36b tray hands converge under bowl')
