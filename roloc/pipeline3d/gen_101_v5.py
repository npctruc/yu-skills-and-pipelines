#!/usr/bin/env python3
"""Tập 101 vòng 5: ý vòng 5 trong ep101-loop.md (sau vòng 4, tự chấm 8,7).

- s07 logic ngược: mua sữa bằng điểm thưởng mà bảng lại cộng điểm
  -> Nam xách giỏ đồ giúp bà cụ giữa siêu thị đông người, +15 lên 55
  (khớp chuỗi 10->40->55), thêm npc bà cụ đúng vai, mẹ vẫn hỏi câu sưu tập điểm.
- s09 giải thích nhảy 55->70: thêm "vài việc tốt nữa trước đám đông".
- s16 làm rõ Nam quay lại chỗ Linh + em bé cạnh cổng chợ trước đếm ngược
  (continuity sau s14 Linh ôm em chờ, s15 Ông Tư dưới mái hiên).
- s17 prop ô đỏ dễ hiểu nhầm là ô thay áo khoác -> event kind 'rain'
  (mây mưa), sign vẫn KHÔNG AI -> CHE MƯA.
- s18 mẹ em bé đứng sát em bé hơn (tay ôm trúng hơn): me -1.15->-0.95,
  emBe -0.38->-0.30, nâng nhẹ y=0.25 như đang được ôm nhấc.
- Sign kéo trái tránh crop close shot: annotate_101 x 1.02->0.95 / 0.92->0.88.
Cảnh đổi lời (s07/s09/s16) xóa mp3 để TTS lại bằng produce3d.py prepare 101.
"""
import json, os, shutil, subprocess, sys
SRC = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(SRC, 'episodes/101.json')
bak = os.path.join(SRC, 'episodes/101_v4.json.bak')
if not os.path.exists(bak):
    shutil.copy(path, bak)
ep = json.load(open(path))
by_id = {s['id']: s for s in ep['scenes']}

NARR = {
 's07': 'Nam xách giỏ đồ giúp bà cụ giữa siêu thị, mọi người vỗ tay, bảng cộng mười lăm, lên năm mươi lăm. Mẹ hỏi: “Con giúp người, hay đang sưu tập điểm?” Nam im lặng.',
 's09': 'Thêm vài việc tốt nữa trước đám đông, bảng đã lên bảy mươi. Nam hứa với Linh: “Tớ sẽ đủ một trăm điểm, mẹ sẽ có một ngày không đau.” Linh nói: “Vậy đừng làm vì bảng nữa.”',
 's16': 'Nam quay lại chỗ Linh và em bé cạnh cổng chợ. Cổng khép dần, bảng đếm ngược mười giây. Nam định kêu lên lấy điểm cuối, rồi khựng lại nhìn em bé.',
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

# s07: bà cụ được xách giỏ đúng vai (tóc bạc búi, như bà cụ s04)
ensure('s07', 'npc', 'smile', 'bow', idx=1, scale=0.92,
       palette={'hair': 0xd8d8d8, 'hairStyle': 'bun', 'top': 0x8e6a7a, 'topDark': 0x705263})
ensure('s07', 'nam', 'grin', 'cheer')
ensure('s07', 'me', 'sad', 'talk')

# s17: bỏ ô, dùng mây mưa
by_id['s17']['event']['kind'] = 'rain'
by_id['s17']['event']['effect'] = 'rain'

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
place('s14', 'linh', -1.55); place('s14', 'emBe', -0.78, z=-1.5)
place('s17', 'nam', -1.5);  place('s17', 'emBe', -0.72, z=-1.45, y=0.78)
place('s18', 'nam', -2.0);  place('s18', 'me', -0.95); place('s18', 'emBe', -0.30, z=-1.5, y=0.25)
json.dump(ep, open(path, 'w'), ensure_ascii=False, indent=1)
print('101 v5 words', sum(len(s['narration'].split()) for s in ep['scenes']),
      'changed scenes (xóa mp3 để TTS lại):', ' '.join(changed) or '(none)')
