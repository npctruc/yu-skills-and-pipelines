#!/usr/bin/env python3
"""Tập 101 vòng 2: áp góp ý ChatGPT vòng 1 (8,2/10).

- Gieo bảng đo sai từ đầu (s01: bảng chỉ sáng khi có người vỗ tay; s02: cháo thật, 0 điểm)
- Nam nhìn quanh tìm người thấy trước khi giúp (s04, s11)
- Mẹ hỏi 'giúp người hay sưu tập điểm' (s07)
- Cảnh báo mất toàn bộ điểm nếu cổng đóng chưa đủ (s03, nhắc lại s13/s18)
- Do dự ở climax (s16 mở miệng rồi khựng lại)
- Mẹ múc cháo trước, nói 'hôm nay con không diễn cho ai xem' (s19)
- Nam không nhìn lên bảng ở cuối (s19)
- Bỏ câu khẩu hiệu cuối (s20 chỉ còn câu hỏi comment)
Chạy sau gen_101_v1.py; các cảnh đổi lời phải xóa mp3 cũ để TTS lại.
"""
import json, os, shutil
SRC = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(SRC, 'episodes/101.json')
bak = os.path.join(SRC, 'episodes/101_v1.json.bak')
if not os.path.exists(bak):
    shutil.copy(path, bak)
ep = json.load(open(path))
by_id = {s['id']: s for s in ep['scenes']}

# scene: (narration, event_before, event_after) ; None = giữ nguyên
OV = {
 's01': ('Nam: “Chín mươi chín điểm! Chỉ một việc tốt nữa thôi!” Bảng trên cổng chợ sáng rực theo tiếng vỗ tay. Linh nhìn bảng, rồi nhìn Nam rất lâu.',
         '99 ĐIỂM', 'AI VỖ TAY?'),
 's03': ('Ông Tư nói luật ở Mười Ba: việc tốt có người thấy mới được điểm, đủ một trăm đổi một ngày không đau cho người thân. Cổng chợ đóng mà chưa đủ, điểm mất sạch.',
         '100 ĐIỂM', 'MẤT SẠCH!'),
 's04': ('Trước khi chạm tay bà cụ, Nam nhìn quanh tìm người thấy, rồi mới dìu bà qua đường, quay lại ba lần. Bảng cộng mười điểm, bà cụ vẫn chưa qua hết nửa đường.',
         '+10 ĐIỂM', 'AI THẤY?'),
 's07': ('Nam mua sữa cho mẹ bằng điểm thưởng, bảng cộng thêm mười lăm. Mẹ hỏi: “Con giúp người, hay con đang sưu tập điểm?” Nam không trả lời được.',
         '55 ĐIỂM', 'SƯU TẬP?'),
 's11': ('Một em bé đeo chuông nhỏ bị lạc, khóc ở bến xe vắng. Nam nhìn quanh tìm người thấy trước, không một ai, bảng điểm im lìm không sáng.',
         'KHÔNG AI', 'EM BÉ LẠC'),
 's13': ('Nam chạy về chợ, giúp ông bán hàng xếp thùng trước đám đông. Bảng nổ pháo giấy: chín mươi chín điểm, thiếu đúng một, cổng sắp đóng.',
         '99 ĐIỂM', 'THIẾU 1!'),
 's16': ('Cổng chợ bắt đầu khép, bảng đếm ngược mười giây. Nam mở miệng định kêu lên, rồi khựng lại nhìn em bé. Chỉ một tiếng kêu, điểm cuối sẽ tới.',
         '10 GIÂY', 'DO DỰ...'),
 's19': ('Sáng hôm sau mẹ vẫn đau, nhưng mẹ múc bát cháo nóng trước, chia cho Nam và Linh. Mẹ nói: “Hôm nay con không diễn cho ai xem.” Nam không nhìn lên bảng, chỉ đỡ lấy bát cháo.',
         'BÁT CHÁO', 'KHÔNG DIỄN'),
 's20': ('Nam hỏi bạn: nếu việc tốt không ai thấy thì không được điểm, bạn còn làm không? Comment nhé.',
         'LÀM KHÔNG?', 'COMMENT NHÉ'),
}
# char tweaks: scene -> {who: (expr, action)}
CH = {
 's01': {'linh': ('sad', 'headshake')},
 's07': {'nam': ('shock', 'freeze'), 'me': ('sad', 'talk')},
 's16': {'nam': ('scared', 'freeze')},
 's19': {'nam': ('cry', 'hug'), 'me': ('smile', 'talk')},
 's20': {'nam': ('smile', 'talk'), 'linh': ('smile', 'wave'), 'ongTu': ('sad', 'idle')},
}
changed = []
for sid, (narr, before, after) in OV.items():
    s = by_id[sid]
    if s['narration'] != narr:
        changed.append(sid)
    s['narration'] = narr
    s['event']['before'] = before[:12]
    s['event']['after'] = after[:12]
for sid, tweaks in CH.items():
    for c in by_id[sid]['chars']:
        if c['who'] in tweaks:
            c['expr'], c['action'] = tweaks[c['who']]
ep['philosophyScore'] = 8.7
json.dump(ep, open(path, 'w'), ensure_ascii=False, indent=1)
print('101 v2 words', sum(len(s['narration'].split()) for s in ep['scenes']),
      'changed scenes (xóa mp3 để TTS lại):', ' '.join(changed))
