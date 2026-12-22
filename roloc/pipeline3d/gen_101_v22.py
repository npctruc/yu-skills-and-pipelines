#!/usr/bin/env python3
"""101 v22 — vòng 1 vòng lặp cartoon 12h (2026-12-15).
Lỗi gốc tự QC v21 (20x3 still) + Ken chỉ s02:
1. Sign lật before->after cố định t=0,45 và 7 cảnh ngược thứ tự lời kể
   (s02 BÁT CHÁO hiện lúc phụ đề nói số không; s04/s08/s11/s12/s17/s18).
   -> event.signAt theo cue phụ đề từng cảnh (envs.js), đảo before/after
      các cảnh ngược, s02 sign phóng to hiện '0 ĐIỂM' đúng câu đó.
2. Prop không theo chủ: áo khoác s17 đứng yên khi Nam bế em chạy, giỏ/ví/bát
   tĩnh khi nhân vật đi. -> event.followWho (player.js, sign giữ chỗ).
3. Foreground v21 che hành động (s03/s09/s11/s13/s15) -> envs.js thu nhỏ.
4. s09 'trước đám đông' crowd=0; s06 không attention target, bạn ngã bị che.
ChatGPT lượt này: login wall, chưa gửi được — tự phản biện theo lý thuyết.
"""
import json, os, shutil
SRC = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(SRC, 'episodes/101.json')
bak = os.path.join(SRC, 'episodes/101_v21.json.bak')
if not os.path.exists(bak): shutil.copy(path, bak)  # không ghi đè backup v21 khi chạy lại
ep = json.load(open(path)); by = {s['id']: s for s in ep['scenes']}

# scene -> (before, after, signAt) khớp thứ tự + cue phụ đề
SIGN = {
 's01': ('99 ĐIỂM', 'AI VỖ TAY?', 0.78),
 's02': ('BÁT CHÁO', '0 ĐIỂM', 0.59),          # Ken 00:53: 0 ĐIỂM đúng câu số không
 's03': ('100 ĐIỂM', 'MẤT SẠCH!', 0.74),
 's04': ('AI THẤY?', '+10 ĐIỂM', 0.58),
 's05': ('+30 ĐIỂM', 'IM LẶNG', 0.82),
 's06': ('AI THẤY?', 'GÓC KHUẤT', 0.42),
 's07': ('55 ĐIỂM', 'ĐIỂM?', 0.53),
 's08': ('ĐẮP CHĂN', 'MẸ: 0', 0.52),
 's09': ('70 ĐIỂM', 'VÌ BẢNG?', 0.76),
 's10': ('85 ĐIỂM', 'NHÌN BẢNG', 0.64),
 's11': ('EM BÉ LẠC', 'KHÔNG AI', 0.36),
 's12': ('ĐƯA EM VỀ', 'SẮP ĐÓNG', 0.78),
 's13': ('99 ĐIỂM', 'THIẾU 1!', 0.55),
 's14': ('MƯA RƠI', 'CHUÔNG NHỎ', 0.18),
 's15': ('ÔNG TƯ: 0', 'TỪNG 100', 0.50),
 's16': ('10 GIÂY', 'DO DỰ', 0.54),
 's17': ('CHE MƯA', 'KHÔNG AI', 0.57),
 's18': ('CHUÔNG REO', 'ĐIỂM VỀ 0', 0.48),
 's19': ('BÁT CHÁO', 'KHÔNG DIỄN', 0.43),
 's20': ('LÀM KHÔNG?', 'COMMENT!', 0.78),
}
for sid, (b, a, at) in SIGN.items():
    ev = by[sid]['event']; ev['before'], ev['after'], ev['signAt'] = b, a, at

def sign_world_x(sid, target):
    """Đặt signX sao cho tâm sign ở world x=target (hết crop mép phải)."""
    ev = by[sid]['event']
    ev['signX'] = round((target - ev['x']) / ev['scale'], 3)

# s02: bát theo mẹ, sign to + vào giữa khung, hiện 0 ĐIỂM rõ
ev = by['s02']['event']
ev.update({'x': -2.35, 'followWho': 'me', 'signScale': 1.25})
sign_world_x('s02', -1.5)
ev['signDy'] = 0.18  # sign y world ~2,9, trên đầu nhưng trong khung

# prop theo chủ: đặt prop cạnh chủ lúc đầu, sign giữ world x cũ/-0,1
FOLLOW = {  # scene: (prop x mới, followWho, sign world x)
 's05': (-2.05, 'nam', -1.3),   # ví: nhặt -> trả người bán
 's07': (-2.15, 'nam', -1.3),   # giỏ: Nam xách đi cùng bà
 's17': (-2.00, 'emBe', -1.3),  # áo khoác trùm em bé, chạy theo em
 's19': (-1.95, 'me', -1.3),    # bát: mẹ bưng tới, Nam đỡ
}
for sid, (x, who, sx) in FOLLOW.items():
    ev = by[sid]['event']; ev['x'] = x; ev['followWho'] = who
    sign_world_x(sid, sx)

# sign mọi cảnh còn lại: tâm sign world x=-1,3 (giữa khung close_prop, hết crop)
for sid in ['s01', 's03', 's04', 's06', 's08', 's09', 's10', 's11', 's12',
            's13', 's14', 's15', 's16', 's18', 's20']:
    sign_world_x(sid, -1.3)

# s09: lời 'trước đám đông' phải có đám đông (hậu cảnh xa, không che)
by['s09'].setdefault('props', {}).update(
    {'crowd': 5, 'crowdZ': [-5.6, -4.8], 'crowdX': [-5.5, 5.5]})

# s06: attention target (tránh nhìn = cũng là attention), bạn ngã ra tiền cảnh
chars = {c['who']: c for c in by['s06']['chars']}
chars['nam']['lookAtWho'] = 'linh'
chars['linh']['lookAtWho'] = 'nam'
chars['npc']['lookAtWho'] = 'nam'
chars['npc'].update({'x': -0.2, 'z': -1.15})
chars['npc']['actions'][0].update({'toX': 0.1, 'toZ': -1.15})

# s03: Linh không idle chết cả cảnh — phản ứng lệch pha sau luật mất sạch
linh3 = [c for c in by['s03']['chars'] if c['who'] == 'linh'][0]
linh3['actions'] = [{'action': 'idle', 'at': 0.02, 'span': 0.55},
                    {'action': 'headshake', 'at': 0.6, 'span': 0.32}]

json.dump(ep, open(path, 'w'), ensure_ascii=False, indent=1)
print('v22 signAt', sum(1 for s in ep['scenes'] if 'signAt' in s['event']),
      'follow', [s['id'] for s in ep['scenes'] if s['event'].get('followWho')])

# s17: chạy ngắn lại để cuối cảnh Nam+em bé còn trong khung (QC v22: em bé ra khỏi khung)
for c in by['s17']['chars']:
    for a in c['actions']:
        if a['action'] == 'run':
            a['toX'] = -0.6 if c['who'] == 'nam' else -0.05
json.dump(ep, open(path, 'w'), ensure_ascii=False, indent=1)
print('v22 s02 sign + s17 run framing')
