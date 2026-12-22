#!/usr/bin/env python3
"""101 v24 — vòng 3 vòng lặp cartoon 12h (2026-12-15 ~02:16).
Tự QC v23 sheet1-2: crowd hậu cảnh đứng yên/trò chuyện kể cả khi lời kể
'đám đông vỗ tay' (s01/s05/s09/s13); phản ứng phụ đồng pha hành động chính
(s05 npc cúi đúng lúc Nam giơ tay, s18 hai mẹ con ôm cùng frame, s13 Ông Tư
quay đi trước lúc Nam ăn mừng); eyeline chỉ nhìn người, không nhìn prop lúc
trao/nhận (ví s05, giỏ s07, bát s19, chuông s18).
ChatGPT vòng này: login wall lần nữa (02:17), chưa gửi — tự phản biện P0
action chain/reaction delay + NPC groups theo chatgpt-cartoon-theory.md.
Sửa: envs.js crowdReact (clap/turn lệch pha từng người, trừ tiền cảnh),
player.js look2 chuyển eyeline theo beat + setCrowdReact mỗi frame.
"""
import json, os, shutil
SRC = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(SRC, 'episodes/101.json')
bak = os.path.join(SRC, 'episodes/101_v23.json.bak')
if not os.path.exists(bak):
    shutil.copy(path, bak)
ep = json.load(open(path)); by = {s['id']: s for s in ep['scenes']}

def char(sid, who):
    return [c for c in by[sid]['chars'] if c['who'] == who][0]

def act(sid, who, name):
    return [a for a in char(sid, who)['actions'] if a['action'] == name][0]

# --- crowd phản ứng sự kiện, lệch pha (chỉ cảnh có crowd hậu cảnh) ---
for sid, kind, at in [('s01', 'clap', 0.05),   # 99 điểm, đám đông vỗ tay
                      ('s03', 'turn', 0.74),   # MẤT SẠCH! crowd quay nhìn
                      ('s05', 'clap', 0.58),   # trả ví xong +30
                      ('s09', 'clap', 0.30),   # việc tốt trước đám đông
                      ('s10', 'clap', 0.60),   # sửa xe xong 85 điểm
                      ('s13', 'clap', 0.72),   # Nam ăn mừng 99
                      ('s16', 'turn', 0.54),   # đếm ngược, crowd quay nhìn cổng
                      ('s20', 'clap', 0.65)]:  # kết, vỗ tay nhẹ
    by[sid]['crowdReact'] = {'kind': kind, 'at': at}

# --- reaction delay: phản ứng phụ trễ 0,1-0,8s sau hành động chính ---
act('s01', 'linh', 'headshake')['at'] = 0.52   # sau Nam point 0.45
act('s01', 'ongTu', 'nod')['at'] = 0.68
act('s03', 'nam', 'recoil')['at'] = 0.14       # nghe Ông Tư nói rồi mới giật
act('s03', 'linh', 'headshake')['at'] = 0.72
act('s05', 'npc', 'bow')['at'] = 0.74          # sau Nam raise_hand 0.65
talk5 = act('s05', 'linh', 'talk'); talk5.update({'at': 0.78, 'span': 0.18})
act('s10', 'npc', 'bow')['at'] = 0.66          # sau Nam point 0.56
act('s13', 'ongTu', 'turn')['at'] = 0.78       # quay đi khi Nam cheer 0.72
act('s18', 'me', 'hug')['at'] = 0.52           # em bé ôm trước 0.44, mẹ trễ nhịp
act('s19', 'linh', 'nod')['at'] = 0.78         # sau Nam đỡ bát 0.70
act('s20', 'ongTu', 'nod')['at'] = 0.30        # sau Linh wave 0.05

# --- eyeline chuyển sang prop đúng beat trao/nhận ---
char('s02', 'nam')['look2'] = {'who': 'event', 'at': 0.59}  # nhìn bát lúc '0 ĐIỂM'
char('s05', 'npc')['look2'] = {'who': 'event', 'at': 0.34}  # nhìn ví Nam đưa
char('s07', 'me')['look2'] = {'who': 'event', 'at': 0.53}   # nhìn giỏ lúc 'ĐIỂM?'
char('s10', 'npc')['look2'] = {'who': 'event', 'at': 0.20}  # nhìn xe đang sửa
char('s18', 'nam')['look2'] = {'who': 'event', 'at': 0.48}  # nhìn chuông em bé
char('s19', 'linh')['look2'] = {'who': 'event', 'at': 0.65} # nhìn bát được đỡ

json.dump(ep, open(path, 'w'), ensure_ascii=False, indent=1)
print('v24 crowdReact', [(s['id'], s['crowdReact']) for s in ep['scenes']
                         if s.get('crowdReact')],
      'look2', [(s['id'], c['who']) for s in ep['scenes'] for c in s['chars']
                if c.get('look2')])
