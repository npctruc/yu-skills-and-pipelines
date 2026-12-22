#!/usr/bin/env python3
"""Tập 101 vòng 3: tự QC vòng 2 + ý vòng 3 trong ep101-loop.md.

- Luật điểm theo đám đông (s03) giải thích nhảy điểm 10->40 (+30 s05), 55->70 (s09), 70->85 (+15 s10)
- Gieo Ông Tư quay mặt đi không nhìn bảng (s13) trước reveal s15; s01 Ông Tư buồn thay blank
- Rút s19 (38->31 từ, cảnh dài nhất 10,5s)
- Sign s20 'COMMENT!' ngắn, hết crop
- Nhân vật em bé thật (CAST emBe, scale 0.55) ở s11/s12/s14/s16/s17/s18, hết ôm khoảng trống
- SFX mới: bell (s11/s14/s18), rain (s14/s17), tick đếm ngược (s16)
Chạy sau gen_101_v2.py + annotate_101.py; cảnh đổi lời xóa mp3 để TTS lại.
"""
import json, os, shutil
SRC = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(SRC, 'episodes/101.json')
bak = os.path.join(SRC, 'episodes/101_v2.json.bak')
if not os.path.exists(bak):
    shutil.copy(path, bak)
ep = json.load(open(path))
by_id = {s['id']: s for s in ep['scenes']}

OV = {
 's03': ('Ông Tư nói luật ở Mười Ba: việc tốt có người thấy mới được điểm, càng đông người thấy điểm càng cao. Đủ một trăm đổi một ngày không đau cho người thân. Cổng đóng mà chưa đủ, điểm mất sạch.',
         '100 ĐIỂM', 'MẤT SẠCH!'),
 's05': ('Cậu nhặt ví trả người bán hàng trước đám đông, bảng cộng ba mươi, điểm nhảy lên bốn mươi. Linh hỏi: “Nếu không ai đứng đây, cậu có nhặt không?” Nam im lặng.',
         '+30 ĐIỂM', 'IM LẶNG'),
 's09': ('Bảng đã lên bảy mươi. Nam hứa với Linh: “Tớ sẽ đủ một trăm điểm, mẹ sẽ có một ngày không đau.” Linh nói: “Vậy đừng làm vì bảng nữa.”',
         '70 ĐIỂM', 'ĐỪNG VÌ BẢNG'),
 's10': ('Cậu sửa xe cho bác giao hàng giữa phố, mọi người quay phim, điểm cộng mười lăm, lên tám mươi lăm. Bác cảm ơn, nhưng Nam chỉ nhìn lên bảng.',
         '85 ĐIỂM', 'NHÌN BẢNG'),
 's13': ('Nam chạy về chợ, giúp ông bán hàng xếp thùng trước đám đông. Bảng nổ pháo giấy: chín mươi chín điểm, thiếu đúng một, cổng sắp đóng. Ông Tư quay mặt đi, không nhìn bảng.',
         '99 ĐIỂM', 'THIẾU 1!'),
 's19': ('Sáng hôm sau mẹ vẫn đau, nhưng múc bát cháo nóng chia cho Nam và Linh: “Hôm nay con không diễn cho ai xem.” Nam không nhìn lên bảng, chỉ đỡ lấy bát.',
         'BÁT CHÁO', 'KHÔNG DIỄN'),
 's20': (None, 'LÀM KHÔNG?', 'COMMENT!'),
}
changed = []
for sid, (narr, before, after) in OV.items():
    s = by_id[sid]
    if narr and s['narration'] != narr:
        changed.append(sid)
        s['narration'] = narr
    s['event']['before'] = before[:12]
    s['event']['after'] = after[:12]

# Ông Tư gieo buồn từ s01, quay mặt đi s13
for c in by_id['s01']['chars']:
    if c['who'] == 'ongTu':
        c['expr'], c['action'] = 'sad', 'idle'
for c in by_id['s13']['chars']:
    if c['who'] == 'ongTu':
        c['expr'], c['action'] = 'sad', 'back_away'

# Em bé thật: nhỏ, áo vàng, khóc -> cười ở s18
BABY = {'s11': ('cry', 'idle'), 's12': ('cry', 'idle'), 's14': ('cry', 'idle'),
        's16': ('cry', 'idle'), 's17': ('scared', 'idle'), 's18': ('smile', 'wave')}
for sid, (expr, action) in BABY.items():
    chars = by_id[sid]['chars']
    if not any(c['who'] == 'emBe' for c in chars):
        chars.append({'who': 'emBe', 'x': 0.15, 'z': -1.6, 'ry': -0.2,
                      'expr': expr, 'action': action, 'at': 0.2, 'span': 0.55, 'scale': 0.55})

# SFX chuông/mưa/đếm ngược
SFX = {
 's11': [{'name': 'bell', 'at_frac': 0.25}, {'name': 'whisper', 'at_frac': 0.6}],
 's14': [{'name': 'rain', 'at_frac': 0.05}, {'name': 'bell', 'at_frac': 0.45}],
 's16': [{'name': 'tick', 'at_frac': 0.15}, {'name': 'tick', 'at_frac': 0.45},
         {'name': 'tick', 'at_frac': 0.75}, {'name': 'sting', 'at_frac': 0.6}],
 's17': [{'name': 'rain', 'at_frac': 0.05}, {'name': 'whoosh', 'at_frac': 0.55}],
 's18': [{'name': 'bell', 'at_frac': 0.4}, {'name': 'whisper', 'at_frac': 0.65}],
}
for sid, cues in SFX.items():
    by_id[sid]['sfx'] = cues

ep['philosophyScore'] = 8.8
json.dump(ep, open(path, 'w'), ensure_ascii=False, indent=1)
print('101 v3 words', sum(len(s['narration'].split()) for s in ep['scenes']),
      'changed scenes (xóa mp3 để TTS lại):', ' '.join(changed))
