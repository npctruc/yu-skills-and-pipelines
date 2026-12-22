#!/usr/bin/env python3
"""101 v21: áp lý thuyết cartoon (research + ChatGPT 2026-12-14).
- attention target: lookAtWho cho từng nhân vật (mắt nhìn bạn diễn).
- foreground: người đi ngang gần camera ở cảnh ngoài trời (3 lớp sâu).
- detail sinh hoạt bổ sung theo env."""
import json, os, shutil
SRC = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(SRC, 'episodes/101.json')
shutil.copy(path, os.path.join(SRC, 'episodes/101_v20.json.bak'))
ep = json.load(open(path))

LOOK = {  # scene -> {who: lookAtWho}
 's01': {'nam': 'linh', 'linh': 'nam', 'ongTu': 'nam'},
 's02': {'me': 'nam', 'nam': 'me'},
 's03': {'ongTu': 'nam', 'nam': 'ongTu', 'linh': 'nam'},
 's04': {'nam': 'npc', 'npc': 'nam', 'linh': 'nam'},
 's05': {'nam': 'npc', 'npc': 'nam', 'linh': 'nam'},
 's07': {'nam': 'me', 'npc': 'nam', 'me': 'nam'},
 's08': {'me': 'nam', 'nam': 'me'},
 's09': {'nam': 'linh', 'linh': 'nam'},
 's10': {'nam': 'npc', 'npc': 'nam'},
 's11': {'nam': 'emBe', 'linh': 'emBe', 'emBe': 'linh'},
 's12': {'linh': 'emBe', 'nam': 'linh', 'emBe': 'linh'},
 's13': {'nam': 'ongTu', 'ongTu': 'nam'},
 's14': {'linh': 'emBe', 'emBe': 'linh'},
 's15': {'ongTu': 'nam', 'nam': 'ongTu'},
 's16': {'nam': 'emBe', 'linh': 'nam', 'emBe': 'linh'},
 's17': {'nam': 'emBe', 'emBe': 'nam'},
 's18': {'nam': 'me', 'me': 'emBe', 'emBe': 'me'},
 's19': {'me': 'nam', 'nam': 'me', 'linh': 'nam'},
 's20': {'linh': 'nam', 'ongTu': 'nam'},
}
OUTDOOR = {'market', 'street_day', 'street_night', 'bus_stop', 'house_front'}
EXTRA = {'living_room': ['books', 'plants', 'dust'], 'bedroom': ['books', 'frames'],
         'classroom': ['frames'], 'supermarket': ['carts'], 'house_front': ['streetExtras']}

for s in ep['scenes']:
    look = LOOK.get(s['id'], {})
    for c in s['chars']:
        if c['who'] in look:
            c['lookAtWho'] = look[c['who']]
    detail = list(s.get('detail') or [])
    if s['env'] in OUTDOOR and 'foreground' not in detail:
        detail.append('foreground')
    for d in EXTRA.get(s['env'], []):
        if d not in detail:
            detail.append(d)
    s['detail'] = detail

json.dump(ep, open(path, 'w'), ensure_ascii=False, indent=1)
print('v21 lookAt', sum(1 for s in ep['scenes'] for c in s['chars'] if c.get('lookAtWho')),
      'foreground scenes', sum(1 for s in ep['scenes'] if 'foreground' in s['detail']))
