#!/usr/bin/env python3
"""Tập 101 vòng 4: tự QC still vòng 3 (sheet1/3/4) + ý vòng 4 trong ep101-loop.md.

Lỗi vòng 3 nhìn thấy thật:
- s14 Nam còn đứng cạnh Linh dù đã chạy về chợ (continuity); lời "chờ mẹ em"
  mâu thuẫn s17 Nam bế em về nhà -> bỏ Nam khỏi s14, lời thành "chờ Nam quay lại".
- s17 Linh cười chạy cạnh, em bé đứng đất: lời là Nam cởi áo che mưa, bế em chạy
  -> bỏ Linh, em bé nâng cao sát Nam (đang được bế), Nam run.
- s18 mẹ em bé cười, không ôm con -> expr cry + hug, bỏ Linh (4 người chật, sign crop).
- s04 không có bà cụ được dìu, s05 không có người bán hàng nhận ví,
  s06 không có bạn ngã, s10 không có bác giao hàng (Linh thừa) -> thêm npc đúng vai.
- Sign bị đầu nhân vật che/crop nhiều cảnh -> annotate_101 nâng event y + đẩy phải.
- Mưa s14/s17 mờ trên nền hoàng hôn cam -> street_night + rainN 1900 (annotate_101).
- s03 11,4s + s13 10,5s dài nhất -> rút lời, giữ đủ luật/điểm/thiếu 1/Ông Tư quay mặt.
Chạy: script này tự gọi annotate_101.py ở giữa rồi fixup vị trí sau annotate.
Cảnh đổi lời (s03/s13/s14) xóa mp3 để TTS lại bằng produce3d.py prepare 101.
"""
import json, os, shutil, subprocess, sys
SRC = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(SRC, 'episodes/101.json')
bak = os.path.join(SRC, 'episodes/101_v3.json.bak')
if not os.path.exists(bak):
    shutil.copy(path, bak)
ep = json.load(open(path))
by_id = {s['id']: s for s in ep['scenes']}

NARR = {
 's03': 'Ông Tư nói luật: việc tốt có người thấy mới được điểm, càng đông điểm càng cao. Đủ một trăm đổi một ngày không đau cho người thân. Cổng đóng chưa đủ, mất sạch.',
 's13': 'Nam chạy về chợ, xếp thùng giúp ông bán hàng trước đám đông. Bảng nổ pháo giấy: chín mươi chín, thiếu đúng một. Ông Tư quay mặt đi.',
 's14': 'Trời đổ mưa. Tiếng chuông nhỏ của em bé vang lên từ con hẻm tối, yếu dần. Linh đã ướt sũng, vẫn ôm em bé chờ Nam quay lại.',
}
changed = []
for sid, narr in NARR.items():
    if by_id[sid]['narration'] != narr:
        changed.append(sid)
        by_id[sid]['narration'] = narr

def ensure(sid, who, expr, action, idx=None, **kw):
    chars = by_id[sid]['chars']
    c = next((c for c in chars if c['who'] == who), None)
    if c is None:
        c = {'who': who, 'x': 0, 'z': -1.7, 'ry': 0.15, 'at': 0.15, 'span': 0.6}
        chars.insert(len(chars) if idx is None else idx, c)
    c['expr'], c['action'] = expr, action
    c.update(kw)
    return c

def drop(sid, who):
    by_id[sid]['chars'] = [c for c in by_id[sid]['chars'] if c['who'] != who]

# Nhân vật đúng động từ (npc phụ, palette/job phân biệt vai)
ensure('s04', 'npc', 'sad', 'walk', idx=1, scale=0.92,
       palette={'hair': 0xd8d8d8, 'hairStyle': 'bun', 'top': 0x7a6a8e, 'topDark': 0x5e5270})
ensure('s05', 'npc', 'smile', 'bow', idx=1, job='vendor')
ensure('s06', 'npc', 'cry', 'fall', idx=2, scale=0.95, job='student')
drop('s10', 'linh')
ensure('s10', 'npc', 'smile', 'bow', idx=1,
       palette={'hair': 0x2a211c, 'top': 0x2f7fe0, 'topDark': 0x1f5fae, 'pants': 0x3a4a5a})
# Continuity mưa/climax
drop('s14', 'nam')
ensure('s14', 'linh', 'cry', 'hug')
ensure('s14', 'emBe', 'cry', 'idle', scale=0.55)
drop('s17', 'linh')
ensure('s17', 'nam', 'determined', 'run')
ensure('s17', 'emBe', 'scared', 'hug', scale=0.55)
drop('s18', 'linh')
ensure('s18', 'me', 'cry', 'hug')
ensure('s18', 'emBe', 'smile', 'wave', scale=0.55)
ensure('s18', 'nam', 'sad', 'bow')

ep['philosophyScore'] = 8.8
json.dump(ep, open(path, 'w'), ensure_ascii=False, indent=1)

# Phụ đề + shots + sign/mưa theo annotate mới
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
place('s14', 'linh', -1.55); place('s14', 'emBe', -0.78, z=-1.5)
place('s17', 'nam', -1.5);  place('s17', 'emBe', -0.72, z=-1.45, y=0.78)  # đang được bế
place('s18', 'nam', -2.0);  place('s18', 'me', -1.15); place('s18', 'emBe', -0.38, z=-1.5)
json.dump(ep, open(path, 'w'), ensure_ascii=False, indent=1)
print('101 v4 words', sum(len(s['narration'].split()) for s in ep['scenes']),
      'changed scenes (xóa mp3 để TTS lại):', ' '.join(changed) or '(none)')
