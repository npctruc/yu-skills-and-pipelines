#!/usr/bin/env python3
"""101 v23 — vòng 2 vòng lặp cartoon 12h (2026-12-15 ~01:31).
Tự QC v22 (sheet 20x3 + still lẻ s02/s06/s17):
1. Tay không chạm prop: bát s02/s19 bay trước bụng, giỏ s07 quai không trong
   tay, ví s05 bay trước ngực, chuông s18 bay cạnh tay mẹ em bé, s10 sửa xe
   tay không chạm xe, s13 thùng tĩnh. -> grip layer character.js (tray/basket/
   wallet/repair/support, áp sau blend) + player.js truyền grip theo segment,
   prop dời sát tay chủ, chuông followWho emBe (s11/s14/s18), thùng follow nam.
2. s06 bạn ngã ngoài khung (camera bám Nam) -> shot 2 target bạn ngã.
   s11/s16 em bé bị Linh che -> em bé ra tiền cảnh, shot 2 s11 target em bé.
   s17 cuối cảnh em bé ra khỏi khung -> chạy ngắn lại + shot 2 target em bé.
3. Foreground người đi ngang mâu thuẫn lời "không ai" (s11/s12/s14/s17/s18)
   và cắt qua hành động s15 -> bỏ foreground các cảnh vắng/quiet đó.
4. Sign s02 '0 ĐIỂM' crop mép phải ở close shot -> sign nhỏ lại, tâm dời trái.
ChatGPT vòng này: login wall lần nữa (01:33), chưa gửi — tự phản biện P0
grip/contact + blocking theo chatgpt-cartoon-theory.md.
"""
import json, os, shutil
SRC = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(SRC, 'episodes/101.json')
bak = os.path.join(SRC, 'episodes/101_v22.json.bak')
if not os.path.exists(bak):
    shutil.copy(path, bak)
ep = json.load(open(path)); by = {s['id']: s for s in ep['scenes']}

def char(sid, who):
    return [c for c in by[sid]['chars'] if c['who'] == who][0]

def sign_world_x(sid, target):
    ev = by[sid]['event']
    ev['signX'] = round((target - ev['x']) / ev['scale'], 3)

# --- grip: tay chạm prop ---
char('s02', 'me')['grip'] = 'tray'                 # mẹ bưng bát cháo hai tay
by['s02']['event'].update({'x': -2.55, 'z': -1.30})
sign_world_x('s02', -2.05)                          # hết crop mép phải
by['s02']['event']['signScale'] = 1.0

char('s04', 'nam')['grip'] = 'support'             # dìu bà cụ, tay dưới khuỷu

nam5 = char('s05', 'nam'); nam5['grip'] = 'wallet'
nam5['actions'][2]['grip'] = None                   # raise_hand: tay rời ví
by['s05']['event'].update({'x': -2.20, 'z': -1.28, 'y': 0.88})
sign_world_x('s05', -1.7)

nam7 = char('s07', 'nam'); nam7['grip'] = 'basket'
nam7['actions'][0]['action'] = 'idle'               # bỏ hug vô nghĩa, xách giỏ
by['s07']['event'].update({'x': -2.28, 'z': -1.34})
sign_world_x('s07', -1.7)

char('s10', 'nam')['grip'] = 'repair'               # hai tay chạm xe khi sửa

nam13 = char('s13', 'nam')
nam13['actions'][0]['grip'] = 'tray'                # chạy bê thùng
nam13['actions'][1]['grip'] = 'repair'              # xếp thùng, tay chạm thùng
nam13['actions'][2]['grip'] = None                  # cheer: buông thùng
ev13 = by['s13']['event']
ev13.update({'x': -2.78, 'z': -1.30, 'y': 0.55, 'followWho': 'nam'})
sign_world_x('s13', -1.7)

me19 = char('s19', 'me'); me19['grip'] = 'tray'     # mẹ bưng bát tới
me19['actions'][2]['action'] = 'talk'               # bỏ raise_hand rời bát
me19['actions'][2]['talk'] = True
nam19 = char('s19', 'nam')
nam19['actions'][1] = {'action': 'idle', 'at': 0.7, 'span': 0.26,
                       'grip': 'tray', 'hold': 'full'}  # Nam đỡ lấy bát hai tay
by['s19']['event'].update({'x': -2.18, 'z': -1.32})
sign_world_x('s19', -1.7)

# --- chuông gắn cổ em bé, theo em bé ---
for sid, bx, bz, byy in [('s11', -0.30, -1.38, 0.62),
                         ('s14', -1.08, -1.34, 1.02),
                         ('s18', -1.32, -1.30, 0.92)]:
    ev = by[sid]['event']
    ev.update({'x': bx, 'z': bz, 'y': byy, 'followWho': 'emBe'})
    sign_world_x(sid, -1.7)

# --- blocking: hậu quả/em bé phải trong khung ---
by['s06']['shots'][1] = {'preset': 'medium', 'target': 2,
                         'at_frac': 0.55, 'dur_frac': 0.45}
by['s06']['eventFocus'] = [-2.75, 0.9, -0.40]
npc6 = char('s06', 'npc')  # ngã ở tiền cảnh, không bị bàn ghế che
npc6.update({'x': -3.05, 'z': -0.40})
npc6['actions'][0].update({'toX': -2.75, 'toZ': -0.40})
sign_world_x('s06', -1.9)

char('s11', 'emBe').update({'x': -0.10, 'z': -1.40})
by['s11']['shots'][1] = {'preset': 'medium', 'target': 2,
                         'at_frac': 0.55, 'dur_frac': 0.45}
char('s14', 'emBe').update({'x': -1.18, 'z': -1.48})   # Linh ôm sát em bé
char('s16', 'emBe').update({'x': -0.42, 'z': -1.42})   # ra tiền cảnh cạnh Linh

for c in by['s17']['chars']:                            # chạy ngắn, giữ trong khung
    for a in c['actions']:
        if a['action'] == 'run':
            a['toX'] = -1.25 if c['who'] == 'nam' else -0.70
by['s17']['shots'][1] = {'preset': 'medium', 'target': 1,
                         'at_frac': 0.55, 'dur_frac': 0.45}
by['s17']['eventFocus'] = [-1.0, 1.9, -1.38]

# --- foreground mâu thuẫn "không ai"/cảnh quiet: bỏ ---
for sid in ['s11', 's12', 's14', 's15', 's17', 's18']:
    by[sid]['detail'] = [d for d in by[sid].get('detail', [])
                         if d != 'foreground']

json.dump(ep, open(path, 'w'), ensure_ascii=False, indent=1)
print('v23 grip', [(s['id'], c['who'], c.get('grip'))
                   for s in ep['scenes'] for c in s['chars'] if c.get('grip')],
      'follow', [s['id'] for s in ep['scenes']
                 if s['event'].get('followWho')])
