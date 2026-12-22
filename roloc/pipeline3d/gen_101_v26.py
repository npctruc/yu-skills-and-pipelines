#!/usr/bin/env python3
"""101 v26 — vòng 5 vòng lặp cartoon 12h (2026-12-15 ~03:47).
Tự QC v25 sheet1: tóc dài/váy Linh khối cứng không secondary; crowd hậu cảnh
khuất sau nhân vật chính; foreground cắt qua giữa khung s03.
ChatGPT vòng này: login wall lần nữa (03:47, auth/login), chưa gửi — tự phản
biện P2 secondary motion + P1 NPC groups theo chatgpt-cartoon-theory.md.
Sửa code: character.js hairPivot/skirtPivot + applySecondary trễ nhịp (rest
đứng yên); envs.js crowd edgeLanes hai mép + foreground làn mép; player.js
truyền crowdEdge. Data: crowdEdge + crowdZ gần hơn cho 8 cảnh crowdReact.
Backup v25: episodes/101_v25.json.bak, character/envs/player_v25.js.bak,
render-bundle_101_v25.zip, mix_101_v25.zip.
"""
import json, os, shutil
SRC = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(SRC, 'episodes/101.json')
bak = os.path.join(SRC, 'episodes/101_v25.json.bak')
if not os.path.exists(bak):
    shutil.copy(path, bak)
ep = json.load(open(path)); by = {s['id']: s for s in ep['scenes']}
for sid in ['s01', 's03', 's05', 's09', 's10', 's13', 's16', 's20']:
    p = by[sid].setdefault('props', {})
    p['crowdEdge'] = True
    p['crowdZ'] = [-4.5, -3.9]
json.dump(ep, open(path, 'w'), ensure_ascii=False, indent=1)
print('v26 crowdEdge', [s['id'] for s in ep['scenes']
                        if s.get('props', {}).get('crowdEdge')])
