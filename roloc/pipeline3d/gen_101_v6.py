#!/usr/bin/env python3
"""Tập 101 vòng 6: ý vòng 6 trong ep101-loop.md + lỗi tự QC sheet v5.

- Sign 'after' dài crop mép phải ở shot cuối cảnh (SƯU TẬP? s07, ĐỪNG VÌ BẢNG s09,
  DO DỰ... s16, CHỢ SẮP ĐÓNG s12, KHÔNG DIỄN s19): rút chữ sign phụ
  (ĐIỂM? / VÌ BẢNG? / DO DỰ / SẮP ĐÓNG / KHÔNG DIỄN giữ vì là câu chốt, bù bằng
  annotate_101 kéo sign trái + scale nhỏ hơn).
- s13 nhảy 85->99 chưa giải thích: thêm "cộng mười bốn" explicit.
- s07 dài nhất (10,28s): rút lời, giữ nhịp "Nam im lặng" đối xứng s05.
- Lỗi continuity tự thấy ở sheet v5: s18 mẹ em bé dùng nguyên look của mẹ Nam
  (áo xanh ngọc, búi đen) -> khán giả dễ tưởng mẹ Nam ôm em bé. Đổi palette
  riêng: tóc nâu dài, áo tím.
- s14 lời "ôm em bé chờ" nhưng em bé đứng đất cạnh Linh: nâng emBe y=0,55 sát Linh
  như đang được bế (đối xứng s17 Nam bế).
Cảnh đổi lời (s07/s13) xóa mp3 để TTS lại bằng produce3d.py prepare 101.
"""
import json, os, shutil, subprocess, sys
SRC = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(SRC, 'episodes/101.json')
bak = os.path.join(SRC, 'episodes/101_v5.json.bak')
if not os.path.exists(bak):
    shutil.copy(path, bak)
ep = json.load(open(path))
by_id = {s['id']: s for s in ep['scenes']}

NARR = {
 's07': 'Nam xách giỏ giúp bà cụ giữa siêu thị, mọi người vỗ tay, bảng cộng mười lăm lên năm mươi lăm. Mẹ hỏi: “Con giúp người, hay đang sưu tập điểm?” Nam im lặng.',
 's13': 'Nam chạy về chợ, xếp thùng giúp ông bán hàng trước đám đông. Bảng cộng mười bốn, nổ pháo giấy: chín mươi chín, thiếu đúng một. Ông Tư quay mặt đi.',
}
changed = []
for sid, narr in NARR.items():
    if by_id[sid]['narration'] != narr:
        changed.append(sid)
        by_id[sid]['narration'] = narr

# Sign phụ rút ngắn để hết crop (câu chốt dài giữ nguyên, annotate bù vị trí/scale)
SIGN = {  # sid: (before, after) — None = giữ
 's07': (None, 'ĐIỂM?'),
 's09': (None, 'VÌ BẢNG?'),
 's12': ('SẮP ĐÓNG', None),
 's16': (None, 'DO DỰ'),
}
for sid, (before, after) in SIGN.items():
    if before: by_id[sid]['event']['before'] = before
    if after: by_id[sid]['event']['after'] = after

# s18: mẹ em bé khác hẳn mẹ Nam (tóc nâu dài, áo tím)
for c in by_id['s18']['chars']:
    if c['who'] == 'me':
        c['palette'] = {'hair': 0x6b4423, 'hairStyle': 'long',
                        'top': 0x7a4a8e, 'topDark': 0x5e3870}

ep['philosophyScore'] = 8.8
json.dump(ep, open(path, 'w'), ensure_ascii=False, indent=1)

subprocess.run([sys.executable, os.path.join(SRC, 'annotate_101.py')], check=True)

# Fixup sau annotate (annotate spread x theo số người, ghi đè các cặp ôm/bế)
ep = json.load(open(path)); by_id = {s['id']: s for s in ep['scenes']}
def place(sid, who, x, z=-1.65, y=None):
    for c in by_id[sid]['chars']:
        if c['who'] == who:
            c['x'], c['z'] = x, z
            if y is None:
                c.pop('y', None)
            else:
                c['y'] = y
place('s14', 'linh', -1.55); place('s14', 'emBe', -0.85, z=-1.5, y=0.55)
place('s17', 'nam', -1.5);  place('s17', 'emBe', -0.72, z=-1.45, y=0.78)
place('s18', 'nam', -2.0);  place('s18', 'me', -0.95); place('s18', 'emBe', -0.30, z=-1.5, y=0.25)
json.dump(ep, open(path, 'w'), ensure_ascii=False, indent=1)
print('101 v6 words', sum(len(s['narration'].split()) for s in ep['scenes']),
      'changed scenes (xóa mp3 để TTS lại):', ' '.join(changed) or '(none)')
