#!/usr/bin/env python3
"""Tập 101 vòng 8: sửa lỗi tự QC sheet v7.

Gốc rễ 1 — prop đứng cạnh nhân vật (event x=0.72 tách khỏi người, scale 0.46
nên prop nhỏ): envs.js v8 tách sign khỏi prop (signX/signDy/signScale), gen này
đặt prop đúng tay/người: bát cháo trước mẹ (s02/s19), ví giữa Nam–người bán
(s05), giỏ cạnh Nam (s07), chăn trên đùi Nam (s08), xe trước Nam quỳ (s10),
thùng trước Nam (s13), áo khoác trùm đầu em bé khi float lên (s17), ghế góc
lớp dời ra sau khỏi che bạn ngã (s06). Sign giữ nguyên chỗ/cỡ v7.

Gốc rễ 2 — action trạng thái tự về rest cuối cảnh (bạn ngã đứng dậy, ôm thả
ra, ngồi đứng lên): character.js v8 thêm hold='end'/'full', player.js truyền
cs.hold. Áp: s06 npc fall hold end; s08 nam sit + me kneel hold full;
s11 linh kneel hold end; s12/s14/s16 linh hug hold full; s17 emBe hug full;
s18 me hug full; s19 nam hug hold end.

Staging ôm/bế sát nhau thật: s11 Linh quỳ cạnh em bé, s12 Linh nắm/bế em bé
(trước đây hug ở x=-2.05 còn em bé x=-0.15), s16 Linh ôm em bé cạnh cổng,
s18 mẹ em bé sát con + Nam bỏ bow (frame giữa quay lưng lạ) -> idle sad.
Mưa: envs.js rain() hạt điểm -> vệt dài (still v7 trông như tuyết).
Không đổi lời thoại/sfx -> không TTS lại, mix giữ nguyên 169,8s.
Backup vòng 7 đã tạo trước khi chạy: episodes/101_v7.json.bak,
render-bundle_101_v7.zip, mix_101_v7.zip, info_v7.json, envs/character/player_v7.js.bak.
"""
import json, os, subprocess, sys
SRC = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(SRC, 'episodes/101.json')
ep = json.load(open(path)); by_id = {s['id']: s for s in ep['scenes']}

def char(sid, who):
    return next(c for c in by_id[sid]['chars'] if c['who'] == who)

# --- hold trạng thái + sửa action/expr (annotate không đụng các trường này) ---
char('s06', 'npc')['hold'] = 'end'
char('s08', 'nam')['hold'] = 'full'; char('s08', 'me')['hold'] = 'full'
char('s11', 'linh')['hold'] = 'end'
for sid in ('s12', 's14', 's16'):
    char(sid, 'linh')['hold'] = 'full'
char('s17', 'emBe')['hold'] = 'full'
char('s18', 'me')['hold'] = 'full'
char('s19', 'nam')['hold'] = 'end'
char('s18', 'nam').update({'action': 'idle', 'expr': 'sad'})  # bỏ bow quay lưng
char('s04', 'nam')['expr'] = 'smile'  # grin khi nhìn quanh tìm người thấy là sai cảm xúc
ep['philosophyScore'] = 8.8
json.dump(ep, open(path, 'w'), ensure_ascii=False, indent=1)

subprocess.run([sys.executable, os.path.join(SRC, 'annotate_101.py')], check=True)

# --- fixup sau annotate (annotate spread x nhân vật + đặt event x/y/scale) ---
ep = json.load(open(path)); by_id = {s['id']: s for s in ep['scenes']}
def place(sid, who, x, z=-1.65, y=None):
    c = next(c for c in by_id[sid]['chars'] if c['who'] == who)
    c['x'], c['z'] = x, z
    if y is None: c.pop('y', None)
    else: c['y'] = y

place('s11', 'nam', -2.05); place('s11', 'linh', -1.05, z=-1.6); place('s11', 'emBe', -0.42, z=-1.5)
place('s12', 'nam', -2.05); place('s12', 'linh', -1.35);          place('s12', 'emBe', -0.85, z=-1.42, y=0.45)
place('s14', 'linh', -1.55);                                      place('s14', 'emBe', -1.02, z=-1.38, y=0.70)
place('s16', 'nam', -2.05); place('s16', 'linh', -1.25);          place('s16', 'emBe', -0.62, z=-1.5, y=0.40)
place('s17', 'nam', -1.55);                                       place('s17', 'emBe', -0.78, z=-1.45, y=0.82)
place('s18', 'nam', -2.0);  place('s18', 'me', -1.0);             place('s18', 'emBe', -0.48, z=-1.5, y=0.38)
place('s06', 'linh', -0.95, z=-1.85); place('s06', 'npc', 0.08, z=-1.15)
next(c for c in by_id['s06']['chars'] if c['who']=='npc')['ry'] = 1.25  # ngã nằm nghiêng, thấy profile  # bạn ngã ra trước, khỏi ghế/bàn che
for c in by_id['s18']['chars']:
    if c['who'] == 'me':
        c['palette'] = {'hair': 0x6b4423, 'hairStyle': 'long',
                        'top': 0x7a4a8e, 'topDark': 0x5e3870}

# --- prop gắn vào người, sign giữ nguyên vị trí/cỡ v7 ---
# sign world v7: 3 người (0.72, 2.367) scale chữ 0.46; 2 người (0.66, 2.545) 0.5
def prop(sid, x, y, z, scale):
    s = by_id[sid]; three = len(s['chars']) >= 3
    sign_wx, sign_wy, sign_ws = (0.72, 2.367, 0.46) if three else (0.66, 2.545, 0.5)
    s['event'].update({'x': x, 'y': y, 'z': z, 'scale': scale,
                       'signX': round((sign_wx - x) / scale, 3),
                       'signDy': round((sign_wy - y) / scale - 3.45, 3),
                       'signScale': round(sign_ws / scale, 3)})
    s['eventFocus'] = [x, round(y + 0.8, 2), z]  # mắt nhìn vào prop, không nhìn sign

prop('s02', -1.62, 0.72, -1.42, 0.60)   # bát cháo trước tay mẹ
prop('s05', -1.52, 0.95, -1.42, 0.55)   # ví giữa Nam và người bán hàng
prop('s06', -0.15, 0.0, -2.70, 0.50)    # ghế góc lớp ra sau, hết che bạn ngã
prop('s07', -1.58, 0.28, -1.38, 0.80)   # giỏ cạnh chân/tay Nam
prop('s08', -0.82, 0.42, -1.50, 0.85)   # chăn trên đùi Nam đang ngồi
prop('s10', -1.32, 0.08, -1.32, 0.72)   # xe trước Nam quỳ sửa
prop('s13', -1.42, 0.05, -1.35, 0.80)   # thùng trước Nam xếp
prop('s17', -0.78, 0.48, -1.32, 0.68)   # áo khoác float lên trùm đầu em bé
prop('s19', -1.58, 0.72, -1.42, 0.60)   # bát cháo giữa mẹ và Nam
json.dump(ep, open(path, 'w'), ensure_ascii=False, indent=1)
print('101 v8 words', sum(len(s['narration'].split()) for s in ep['scenes']))
for s in ep['scenes']:
    print(s['id'], s['event']['kind'], s['event']['x'], s['event']['y'], s['event']['scale'],
          [(c['who'], c.get('hold')) for c in s['chars'] if c.get('hold')])
