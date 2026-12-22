#!/usr/bin/env python3
"""101 v31 — vòng 10 vòng lặp cartoon 12h (2026-12-15 ~07:31).
Tự QC v30 sheet3 (s11-s15): (1) s11 'bến xe vắng, không một ai' nhưng
streetExtras/busExtras tự thêm crowd nền 5+4 người, em bé bị Linh che;
(2) s12 'Linh nắm tay em bé' hình là ôm, Nam cười dù chần chừ;
(3) s13 bảng hiện 99 ĐIỂM từ đầu cảnh trước khi lời kể cộng 14 lên 99,
người xếp thùng giúp lẫn với Ông Tư quay mặt đi; (4) s14 Linh khóc to
dù chỉ ướt sũng ôm chờ; s15/s18 crowd nền streetExtras mâu thuẫn cảnh vắng.
ChatGPT vòng này: login wall (07:32, auth/login Log in or sign up, tab đã
đóng, chưa gửi text) — tự phản biện P0 narration-evidence/blocking/grip.
Sửa code envs.js: sign trạng thái 3 (after2/signAt2), spec.detailNoCrowd
tắt crowd tự thêm của market/street/busExtras.
Data: s08 shot cuối medium; s09 cheer kéo dài tới beat hứa; s11/s12/s15/s18
detailNoCrowd, em bé s11 tiền cảnh; s12 Linh nắm tay (grip support) + Nam
sad; s13 bảng 85->99->THIẾU 1! + thêm npc ông bán hàng riêng cúi cảm ơn
lệch pha, Ông Tư chỉ quay đi; s14 Linh sad thay cry.
Backup v30: episodes/101_v30.json.bak, character/envs/player_v30.js.bak,
render-bundle_101_v30.zip, mix_101_v30.zip.
"""
import json, os, shutil, copy
SRC = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(SRC, 'episodes/101.json')
bak = os.path.join(SRC, 'episodes/101_v30.json.bak')
if not os.path.exists(bak): shutil.copy(path, bak)
ep = json.load(open(path)); by = {s['id']: s for s in ep['scenes']}
def char(sid, who): return next(c for c in by[sid]['chars'] if c['who'] == who)

by['s08']['shots'][1]['preset'] = 'medium'  # bảng MẸ: 0 hết bị tóc che close shot
nam9 = char('s09','nam')
nam9['actions'] = [{'action':'cheer','at':0.02,'span':0.62},
                   {'action':'point','at':0.66,'span':0.3}]
for sid in ('s11','s12','s15','s18'): by[sid]['detailNoCrowd'] = True
char('s11','emBe').update(x=-0.30, z=-1.12)  # em bé tiền cảnh, hết bị Linh che
linh12 = char('s12','linh')
linh12['actions'] = [{'action':'idle','at':0.02,'span':0.92,'grip':'support'}]
char('s12','nam')['expr'] = 'sad'
ev13 = by['s13']['event']
ev13.update(before='85 ĐIỂM', after='99 ĐIỂM', signAt=0.48, after2='THIẾU 1!', signAt2=0.74)
if not any(c['who']=='npc' for c in by['s13']['chars']):
    vendor = copy.deepcopy(char('s13','ongTu'))
    vendor.update(who='npc', x=0.55, z=-2.05, expr='smile', lookAtWho='nam')
    vendor['actions'] = [{'action':'idle','at':0.02,'span':0.5},
                         {'action':'bow','at':0.58,'span':0.34}]
    vendor.pop('look2', None)
    by['s13']['chars'].append(vendor)
char('s14','linh')['expr'] = 'sad'
json.dump(ep, open(path,'w'), ensure_ascii=False, indent=1)
print('v31 s13 sign', ev13['before'], ev13['after'], ev13['after2'],
      '| s13 chars', [c['who'] for c in by['s13']['chars']],
      '| noCrowd', [s for s in ('s11','s12','s15','s18') if by[s].get('detailNoCrowd')])
