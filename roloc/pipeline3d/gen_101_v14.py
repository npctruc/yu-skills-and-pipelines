#!/usr/bin/env python3
"""Tập 101 vòng 12: lỗi tự QC sheet v10 (đủ 4 sheet) + ý vòng 11.

Vòng 11 (QC v10): sign s20 COMMENT! crop chữ C frame cuối, sign s01/s03 bị đầu
che; bát cháo dome đỏ như thạch (s02/s19); s05/s10/s13 lời 'đám đông/quay
phim' mà crowd 0-1 người; giỏ s07 đứng trước bà cụ thay vì tay Nam; chăn s08
rộng như ghế băng; Nam s04 cười khi đang tính toán tìm người thấy; Linh s19
đứng nhìn thay vì đỡ bát. Sửa: signDy/signX nâng+kéo trái sign cảnh sign/
door/footstep, food color kem, crowd=6 s05/s10/s13, giỏ x-1.72, chăn
scale0.72, Nam s04 determined, Linh s19 hug hold end.
Backup vòng 10: episodes/101_v10.json.bak, render-bundle_101_v10.zip,
mix_101_v10.zip, info_v10.json.

Lỗi v8 thấy rõ trên still:
- s06 bạn ngã KHÔNG THẤY trong khung (bàn ghế lớp che, npc x0.08 z-1.15 sau ghế
  xanh tiền cảnh) -> dời npc ra trước hẳn (x-0.30, z-0.95), Linh lùi trái.
- s17 áo khoác ở ngang hông em bé như váy/túi, đầu em bé trần dưới mưa
  -> nâng prop áo y0.48->0.92, scale 0.72, em bé sát Nam hơn (x-0.90).
- s18 mẹ ôm khoảng trống, em bé đứng riêng phía sau phải, chuông render thành
  đồng hồ to -> em bé vào lòng mẹ (x-0.70, y0.55, hug), envs.js tách 'bell'
  khỏi 'clock': chuông vàng nhỏ thật (s11/s12/s18).
- s16 Linh khóc to, em bé đứng tách -> Linh expr scared, em bé sát Linh (x-0.82).
- s08 Nam khóc nước mắt dù người đau là mẹ, mẹ quỳ không chạm chăn, chăn như
  khối gấp -> Nam expr sad, mẹ action hug (tay vươn đắp chăn), chăn envs mỏng/
  rộng hơn phủ đùi.
- s07 giỏ to che chân bà cụ, "mọi người vỗ tay" mà không ai vỗ, Nam cheer
  không cầm giỏ -> giỏ nhỏ lại scale0.62, Nam hug cầm giỏ, bà cụ cheer vỗ tay.
- s10 xe nhỏ xíu dưới chân, Nam grin khi sửa xe -> xe scale0.95, Nam determined.
- s02 Linh đứng trong nhà mẹ buổi sáng không lý do -> bỏ Linh khỏi s02
  (s19 Linh có mặt vì được chia cháo, giữ).
- s04 Linh angry -> sad (cô chứng kiến Nam nhìn quanh, không giận dữ).
- s19 Nam cry -> smile (kết ấm, đỡ bát cháo).
Không đổi lời thoại/sfx -> không TTS lại, mix giữ nguyên 169,8s.
Backup vòng 8 đã tạo trước khi chạy: episodes/101_v8.json.bak,
render-bundle_101_v8.zip, mix_101_v8.zip, info_v8.json, envs_v8.js.bak.
"""
import json, os, subprocess, sys
SRC = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(SRC, 'episodes/101.json')
ep = json.load(open(path)); by_id = {s['id']: s for s in ep['scenes']}

def char(sid, who):
    return next(c for c in by_id[sid]['chars'] if c['who'] == who)

# --- sửa action/expr + bỏ Linh s02 (annotate không đụng các trường này) ---
by_id['s02']['chars'] = [c for c in by_id['s02']['chars'] if c['who'] != 'linh']
char('s04', 'linh')['expr'] = 'sad'
char('s07', 'nam').update({'action': 'hug', 'expr': 'smile', 'hold': 'full'})
char('s07', 'npc').update({'action': 'cheer', 'expr': 'smile'})
char('s08', 'me').update({'action': 'hug', 'expr': 'sad', 'hold': 'full'})
char('s08', 'nam')['expr'] = 'sad'
char('s10', 'nam')['expr'] = 'determined'
char('s16', 'linh')['expr'] = 'scared'
char('s18', 'emBe').update({'action': 'hug', 'expr': 'smile', 'hold': 'full'})
char('s19', 'nam')['expr'] = 'smile'
char('s04','nam')['expr']='determined'   # đang tính tìm người thấy, không cười
char('s19','linh').update({'action':'hug','hold':'end'})  # Linh cũng đỡ bát cháo
for sid in ('s02','s19'):
    by_id[sid]['event']['color']=0xf6e7c8  # cháo kem, hết dome đỏ như thạch
ep['philosophyScore'] = 8.8
# --- vòng 10 ---
char('s02','nam').update({'action':'idle','expr':'sad'})      # mẹ đau, Nam không chỉ tay sốc
char('s03','linh')['expr']='sad'
char('s06','nam').update({'action':'idle','expr':'sad'})      # không ai đỡ: Nam cũng đứng nhìn
char('s15','nam').update({'action':'idle','expr':'sad'})      # nghe Ông Tư thú nhận, không recoil
by_id['s17']['event']['effect']='glow'                        # áo hết float lệch sau đầu em bé
by_id['s14']['event'].update({'kind':'bell','effect':'shake'})# bỏ mây mưa rời; chuông gắn em bé, mưa thật từ weather
by_id['s13']['event'].update({'color':0xb08954,'lidColor':0x8a6a4a})  # thùng carton, hết giống hộp quà

json.dump(ep, open(path, 'w'), ensure_ascii=False, indent=1)

subprocess.run([sys.executable, os.path.join(SRC, 'annotate_101.py')], check=True)

# --- fixup sau annotate: giữ staging v8 + sửa v9 ---
ep = json.load(open(path)); by_id = {s['id']: s for s in ep['scenes']}
def place(sid, who, x, z=-1.65, y=None):
    c = next(c for c in by_id[sid]['chars'] if c['who'] == who)
    c['x'], c['z'] = x, z
    if y is None: c.pop('y', None)
    else: c['y'] = y

place('s02', 'me', -1.95, z=-1.7); place('s02', 'nam', -0.85, z=-1.85)
place('s06', 'nam', -2.05, z=-1.7); place('s06', 'linh', -1.25, z=-1.85)
place('s06', 'npc', -0.30, z=-0.95)
next(c for c in by_id['s06']['chars'] if c['who'] == 'npc')['ry'] = 1.25
place('s11', 'nam', -2.05); place('s11', 'linh', -1.05, z=-1.6); place('s11', 'emBe', -0.42, z=-1.5)
place('s12', 'nam', -2.05); place('s12', 'linh', -1.35);          place('s12', 'emBe', -0.85, z=-1.42, y=0.45)
place('s14', 'linh', -1.55);                                      place('s14', 'emBe', -1.02, z=-1.38, y=0.70)
place('s16', 'nam', -2.05); place('s16', 'linh', -1.25);          place('s16', 'emBe', -0.82, z=-1.42, y=0.55)
place('s17', 'nam', -1.55);                                       place('s17', 'emBe', -0.90, z=-1.45, y=0.82)
place('s18', 'nam', -2.0);  place('s18', 'me', -1.0);             place('s18', 'emBe', -0.70, z=-1.42, y=0.55)
for c in by_id['s18']['chars']:
    if c['who'] == 'me':
        c['palette'] = {'hair': 0x6b4423, 'hairStyle': 'long',
                        'top': 0x7a4a8e, 'topDark': 0x5e3870}

def prop(sid, x, y, z, scale):
    s = by_id[sid]; three = len(s['chars']) >= 3
    sign_wx, sign_wy, sign_ws = (0.40, 3.20, 0.46) if three else (0.36, 3.35, 0.5)
    s['event'].update({'x': x, 'y': y, 'z': z, 'scale': scale,
                       'signX': round((sign_wx - x) / scale, 3),
                       'signDy': round((sign_wy - y) / scale - 3.45, 3),
                       'signScale': round(sign_ws / scale, 3)})
    s['eventFocus'] = [x, round(y + 0.8, 2), z]

prop('s02', -1.52, 0.72, -1.42, 0.60)   # bát cháo giữa mẹ và Nam (2 nhân vật)
prop('s05', -1.82, 1.02, -1.22, 0.55)
prop('s06', -0.15, 0.0, -2.70, 0.50)
prop('s07', -1.72, 0.30, -1.38, 0.62)   # giỏ nhỏ lại, tay Nam cầm quai
prop('s08', -0.82, 0.42, -1.50, 0.66)   # chăn mỏng rộng phủ đùi Nam
prop('s10', -1.38, 0.02, -1.32, 0.85)   # xe to rõ trước Nam quỳ sửa
prop('s13', -1.42, 0.05, -1.35, 0.80)
prop('s17', -0.90, 1.12, -1.30, 0.55)   # áo khoác nâng trùm đầu em bé
prop('s19', -1.12, 0.72, -1.30, 0.60)
prop('s11', -0.37, 0.52, -1.28, 0.32)   # chuông nhỏ trước ngực em bé
prop('s12', -0.80, 0.92, -1.22, 0.32)
prop('s14', -0.97, 1.12, -1.18, 0.32)
prop('s18', -0.65, 1.00, -1.22, 0.32)
# sign cảnh không-prop: nâng signDy + kéo signX trái, hết bị đầu che/crop frame cuối
# QC v11 lượt 1: kéo signX trái làm sign chui sau đầu (s20 còn 'NT!') -> bỏ
# kéo trái, chỉ nâng signDy 0.8 cho sign qua khỏi đầu nhân vật.
for sid in ('s01','s03','s04','s09','s15','s16','s20'):
    by_id[sid]['event'].update({'signX': -0.55, 'signDy': 2.3})
# đám đông thật cho cảnh lời có đám đông vỗ tay/quay phim/pháo giấy
for sid in ('s05','s10','s13'):
    by_id[sid].setdefault('props', {}).update({'crowd': 6, 'crowdZ': [-5.6, -4.8], 'crowdY': 0.18})
by_id['s07'].setdefault('props', {}).update({'crowd': 4, 'crowdZ': [-3.5, -3.0], 'crowdX': [-3.0, 3.0], 'crowdY': 0.18})  # 'mọi người vỗ tay' trong siêu thị

# --- vòng 13: sign s06 bị bảng lớp nuốt (xa z-2.7, nhỏ) -> phóng sign riêng;
# sign s08/s19 crop phải ở close shot -> sign nhỏ + kéo trái; crowd s07 ra
# trước kệ (crowdZ -3.5..-3.0) thay vì khuất sau kệ ở -5.6.
by_id['s06']['event'].update({'signX': 0.9, 'signDy': 2.35, 'signScale': 1.6})
by_id['s08']['event'].update({'signX': 1.139, 'signScale': 0.528})
by_id['s19']['event'].update({'signX': 1.7, 'signScale': 0.633})
json.dump(ep, open(path, 'w'), ensure_ascii=False, indent=1)

# --- vòng 14: QC sheet v13: s06 bạn ngã bị bàn che một phần -> ra tiền cảnh
# trái hơn; sign s08 ĐẮP CHĂN nhỏ frame cuối -> phóng signScale; xe s10 bánh
# quá khổ -> scale 0.85->0.72; chăn s08 màu xanh ngọc như ghế -> hồng nhạt.
place('s06', 'npc', -0.62, z=-0.72)
by_id['s08']['event'].update({'signScale': 0.72, 'color': 0xe8a0b4})
by_id['s10']['event']['scale'] = 0.72; by_id['s10']['event']['signScale'] = round(by_id['s10']['event']['signScale']*0.85/0.72,3)
json.dump(ep, open(path, 'w'), ensure_ascii=False, indent=1)

print('101 v14 words', sum(len(s['narration'].split()) for s in ep['scenes']))
for s in ep['scenes']:
    print(s['id'], s['event']['kind'], s['event']['x'], s['event']['y'], s['event']['scale'],
          [(c['who'], c['action'], c['expr']) for c in s['chars']])
