#!/usr/bin/env python3
"""101 v30 — vòng 9 vòng lặp cartoon 12h (2026-12-15 ~06:47).
Tự QC v29 sheet1+2 (s01-s10) + ý vòng 9: (1) s06 bạn ngã tiền cảnh khóc
gây nhiễu, Nam/Linh nhìn nhau thay vì nhìn bạn ngã (attention sai), bảng
GÓC KHUẤT bị đầu che; (2) s08 chăn như khay ngang hông, bảng MẸ: 0 crop
phải; (3) s09 'thêm việc tốt trước đám đông' hình chỉ đứng nói; (4) s10
tay chưa chạm xe; (5) s18 vòng chuông mờ + áo ướt không giọt nước;
(6) s19 mặt Nam bị Linh che một phần.
ChatGPT vòng này: login wall lần nữa (06:47, auth/login Log in or sign up,
tab đã đóng, chưa gửi text) — tự phản biện P0 attention/blocking/grip.
Sửa code: envs.js bell 3 vòng to/dày/đậm hơn; player.js giọt nước rơi
lệch pha từ áo ướt s18.
Data: s06 attention Nam/Linh -> npc + npc lùi nhỏ lại + nâng bảng; s08
chăn hạ/nhỏ + bảng kéo trái nhỏ lại; s09 Nam cheer ăn mừng 70 trước đám
đông gần hơn, Linh gật trễ nhịp; s10 xe to/sát Nam + grip repair cả 2
beat + eyeline xe; s19 tách Nam/Linh lệch z thêm.
Backup v29: episodes/101_v29.json.bak, character/envs/player_v29.js.bak,
render-bundle_101_v29.zip, mix_101_v29.zip.
"""
import json, os, shutil
SRC = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(SRC, 'episodes/101.json')
bak = os.path.join(SRC, 'episodes/101_v29.json.bak')
if not os.path.exists(bak):
    shutil.copy(path, bak)
ep = json.load(open(path)); by = {s['id']: s for s in ep['scenes']}
def char(sid, who):
    return next(c for c in by[sid]['chars'] if c['who'] == who)

# s06: cả hai nhìn bạn ngã mà không đỡ (attention = hậu quả), npc bớt tiền cảnh
char('s06', 'nam')['lookAtWho'] = 'npc'
char('s06', 'linh')['lookAtWho'] = 'npc'
npc6 = char('s06', 'npc'); npc6.update(x=-2.9, z=-0.72)
npc6['actions'][0].update(toX=-2.62, toZ=-0.72)
by['s06']['event'].update(signDy=2.62)

# s08: chăn phủ đùi thấp/nhỏ hơn, bảng hết crop phải frame cuối
by['s08']['event'].update(y=0.5, scale=0.62, signX=0.30, signScale=0.679, signDy=0.85)  # QC spot: kéo trái làm bảng chui sau tóc Nam, nâng cao mới đọc được

# s09: việc tốt/70 điểm có hành động ăn mừng trước đám đông gần khung hơn
nam9 = char('s09', 'nam')
nam9['actions'] = [{'action': 'cheer', 'at': 0.02, 'span': 0.42},
                   {'action': 'point', 'at': 0.52, 'span': 0.4}]
nam9['expr'] = 'grin'
linh9 = char('s09', 'linh')
linh9['actions'] = [{'action': 'idle', 'at': 0.02, 'span': 0.5},
                    {'action': 'nod', 'at': 0.6, 'span': 0.3},
                    {'action': 'headshake', 'at': 0.86, 'span': 0.14}]
by['s09']['props'].update(crowdZ=[-4.2, -3.7])

# s10: xe to hơn sát tay Nam, grip repair giữ cả beat chỉ bảng, nhìn xe
by['s10']['event'].update(x=-1.55, scale=0.85)
nam10 = char('s10', 'nam')
for a in nam10['actions']:
    a['grip'] = 'repair'
nam10['look2'] = {'who': 'event', 'at': 0.15}

# s19: tách Nam (sau) / Linh (trước phải) lệch z, mặt cả hai thấy trọn
char('s19', 'nam').update(x=-1.48, z=-1.88)
char('s19', 'linh').update(x=-0.42, z=-1.1)

json.dump(ep, open(path, 'w'), ensure_ascii=False, indent=1)
print('v30 s06 look', char('s06','nam')['lookAtWho'], '| s09 nam', [a['action'] for a in nam9['actions']],
      '| s10 bike', by['s10']['event']['scale'], '| s19 linh', char('s19','linh')['x'], char('s19','linh')['z'])
