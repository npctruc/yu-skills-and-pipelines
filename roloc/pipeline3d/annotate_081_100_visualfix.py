#!/usr/bin/env python3
"""081-100 visualfix theo chuẩn 076 v7 + triết lý ẩn. Idempotent, không đụng narration/TTS.
- event prop đúng nghĩa đen mỗi cảnh, sign ngắn <=12 ký tự, 1 lớp chữ chính
- bỏ ruleCard, handheld tắt, phụ đề thoại thật theo vị trí cue trong narration
- shot pattern đa dạng (không over_shoulder/punch), crowd<=1, cast không crop, mặt 3/4
- action theo động từ/cảm xúc narration (rest->action->dừng do character.js)
"""
import json, os, re, zipfile
SRC = os.path.dirname(os.path.abspath(__file__))
EPS = list(range(81, 101))

# ep: (philosophy, score, default kind, sign before, sign after, effect)
META = {
 81: ("Phần tối/bản ngã phải được thừa nhận trước khi bước vào đời sống; hy sinh giọng nói cho người thân", 7.5, 'shadow', 'BÓNG NGOÀI', 'BÓNG VÀO!', 'move'),
 82: ("Lời nói hữu hạn: dành những từ cuối cho người mình thương", 8.5, 'letter', 'CÒN 13 TỪ', 'HẾT TỪ!', 'fall'),
 83: ("Sự thật là cánh cửa duy nhất mở được nhà; điều chưa nói giữ người ta ngoài cửa", 8.0, 'door', 'CỬA ĐÓNG', 'NÓI THẬT!', 'open'),
 84: ("Giục giã làm thời gian quay ngược; chậm lại mới đi tới", 7.5, 'clock', 'NHANH LÊN!', 'CHẬM LẠI', 'count'),
 85: ("Không ai thật sự muốn ngồi một mình; cô đơn cần một người giữ ghế", 8.0, 'chair', 'GHẾ TRỐNG', 'NGỒI CÙNG!', 'shake'),
 86: ("Giận dữ là cơn mưa riêng: càng giữ càng ướt, buông mới tạnh", 7.0, 'rain', 'ĐANG GIẬN', 'TẠNH MƯA', 'rain'),
 87: ("Tiếng nói trong lòng luôn nói trước; chối nó thì hình bóng quay lưng", 8.0, 'mirror', 'GƯƠNG NÓI', 'NÓI THẬT!', 'open'),
 88: ("Đi đâu cũng do điều mình nghĩ mạnh nhất dẫn đường; phân tâm là lạc", 7.0, 'footstep', 'BƯỚC 12', 'BƯỚC 13!', 'move'),
 89: ("Lời hứa là sợi chỉ nối người với người; thất hứa thì bị kéo lại đối diện", 7.5, 'thread', 'ĐÃ HỨA', 'GIỮ LỜI!', 'grow'),
 90: ("Thời gian của một nhà chỉ chạy khi cả nhà còn cười thật với nhau", 8.0, 'clock', 'ĐỨNG YÊN', 'CƯỜI THẬT!', 'count'),
 91: ("Người thân bị quên khi ta thôi gọi tên nhau mỗi ngày", 8.5, 'cup', 'BA CỐC', 'AI ĐÂY?', 'vanish'),
 92: ("Ký ức thân thể nhớ người thương trước cả trí nhớ", 8.5, 'photo', 'NGƯỜI LẠ', 'MẸ ƠI!', 'appear'),
 93: ("Mọi ký ức bị nộp đều lấy đi một người trong ký ức đó", 9.0, 'box', 'HỘP ĐEN', 'MẤT RỒI', 'open'),
 94: ("Giấu ký ức vào người khác biến họ thành người thân", 8.5, 'bell', 'GIỮ HỘ', 'THÀNH NHÀ', 'glow'),
 95: ("Một người chỉ còn tồn tại khi có nhà gọi tên họ", 9.0, 'nameplate', 'MẤT TÊN', 'ÔNG TƯ!', 'appear'),
 96: ("Nơi trú ẩn khỏi luật cũng lấy đi đường về nhà", 8.0, 'tree', 'RỪNG GIỮ', 'LẠC ĐƯỜNG', 'shake'),
 97: ("Gia đình được công nhận khi không bỏ ai ngoài cửa", 8.5, 'door', 'CHỈ BA NGƯỜI', 'BỐN NGƯỜI!', 'open'),
 98: ("Không đổi một người lấy ký ức: luật thắng khi ta chấp nhận đánh đổi đó", 8.5, 'clock', 'GIỮ CHUÔNG', 'KHÔNG ĐỔI!', 'count'),
 99: ("Luật sinh ra vì sợ mất nhau rồi lại làm người ta mất nhau", 9.0, 'box', 'HỘP GỐC', 'VÌ THƯƠNG', 'open'),
 100: ("Gọi tên vì thương chứ không vì sợ: tình thân giữ ký ức", 8.5, 'cup', 'BỐN CỐC', 'VÌ THƯƠNG!', 'glow'),
}
REJECTED = {77: 5.0, 78: 6.5, 79: 5.0, 80: 6.0}

# keyword -> kind (specific first)
RULES = [
 (['sợi chỉ', 'chỉ đỏ'], 'thread'), (['đám mây', 'mưa rơi', 'mưa xối', 'mưa lớn', 'tạnh mưa', 'ướt'], 'rain'),
 (['gương'], 'mirror'), (['bóng của', 'cái bóng', 'bóng nam', 'bóng linh', 'bóng cậu', 'bóng người'], 'shadow'),
 (['ghế'], 'chair'), (['cánh cửa', 'cửa nhà', 'cửa lớp', 'cửa bếp', 'cửa siêu thị', 'cửa xe', 'cửa kho', 'cửa tháp', 'cửa chính', 'ổ khóa', 'khe cửa'], 'door'),
 (['đồng hồ', '19:00', '18:5', 'bảy giờ', 'chuông tháp', 'kim đồng hồ', 'tháp đồng hồ'], 'clock'),
 (['chuông nhỏ', 'tiếng chuông'], 'bell'),
 (['hộp đen', 'chiếc hộp', 'hộp ký ức', 'hộp cuối'], 'box'),
 (['chiếc cốc', 'ba chiếc cốc', 'bốn chiếc cốc', 'cốc thứ'], 'cup'),
 (['ảnh gia đình', 'bức ảnh', 'bức tranh'], 'photo'),
 (['tờ giấy', 'bài văn', 'viết lên', 'ghi sẵn', 'tấm thẻ', 'bảng ghi', 'danh sách', 'lá thư'], 'letter'),
 (['chiếc nơ', 'nơ hồng'], 'gift'), (['chiếc bánh', 'bánh sinh nhật', 'bánh hình', 'ăn bánh'], 'food'),
 (['xe buýt', 'bến xe'], 'bus'), (['rừng', 'cây'], 'tree'), (['điện thoại', 'gọi điện', 'loa thành phố', 'tiếng loa'], 'phone'),
 (['chợ', 'quầy', 'người bán'], 'stall'), (['bước thứ', 'bước chân', 'đếm bước'], 'footstep'),
 (['tên mình', 'gọi tên', 'biển tên', 'mất tên'], 'nameplate'),
]
SIGNS = {  # kind -> (before, after, effect) ngắn
 'shadow': ('BÓNG NGOÀI', 'BÓNG VÀO!', 'move'), 'door': ('CỬA ĐÓNG', 'CỬA MỞ!', 'open'),
 'clock': ('ĐỨNG YÊN', 'CHẠY RỒI!', 'count'), 'bell': ('IM LẶNG', 'CHUÔNG REO!', 'shake'),
 'chair': ('GHẾ TRỐNG', 'NGỒI CÙNG!', 'shake'), 'rain': ('ĐANG GIẬN', 'TẠNH MƯA', 'rain'),
 'mirror': ('GƯƠNG NÓI', 'NÓI THẬT!', 'open'), 'thread': ('ĐÃ HỨA', 'GIỮ LỜI!', 'grow'),
 'box': ('HỘP ĐÓNG', 'HỘP MỞ!', 'open'), 'cup': ('CỐC TRỐNG', 'CÓ NGƯỜI!', 'glow'),
 'photo': ('MỜ DẦN', 'RÕ LẠI!', 'appear'), 'letter': ('CHƯA VIẾT', 'ĐÃ VIẾT!', 'open'),
 'gift': ('CHƯA TẶNG', 'TẶNG RỒI!', 'appear'), 'food': ('CHƯA ĂN', 'NGON QUÁ!', 'glow'),
 'bus': ('CHƯA TỚI', 'XE TỚI!', 'move'), 'tree': ('RỪNG SÂU', 'CÓ ĐƯỜNG!', 'shake'),
 'phone': ('CHƯA GỌI', 'GỌI RỒI!', 'glow'), 'stall': ('CHƯA MUA', 'ĐÃ MUA!', 'glow'),
 'footstep': ('BƯỚC 12', 'BƯỚC 13!', 'move'), 'nameplate': ('MẤT TÊN', 'CÓ TÊN!', 'appear'),
 'sign': ('CHƯA RÕ', 'RÕ RỒI!', 'glow'),
}
PATTERNS = [
 [('wide',0),('medium',0),('close_prop',0),('medium',1),('close_face',0),('wide',0)],
 [('medium',0),('wide',0),('close_prop',0),('medium',0),('medium',1),('wide',0)],
 [('wide',0),('close_prop',0),('medium',0),('medium',1),('close_prop',0),('wide',0)],
 [('medium',1),('medium',0),('close_prop',0),('wide',0),('close_face',1),('medium',0)],
]
FRACS = [(0,.18),(.18,.24),(.42,.22),(.64,.16),(.8,.12),(.92,.08)]
DETAIL = {'living_room':['rug','frames','lampGlow'], 'house_front':['plants','windowLight'],
 'hallway':['frames','lampGlow'], 'clock_tower':['towerExtras','dust'], 'classroom':['classroomExtras','books'],
 'supermarket':['carts','priceTags'], 'street_day':['streetExtras','plants'], 'forest':['forestExtras','dust'],
 'bedroom':['rug','lampGlow'], 'bus_stop':['busExtras','streetExtras'], 'market':['marketExtras','priceTags']}

def subtitles(narr):
    cues = []
    for m in re.finditer(r'(?:^|[.!?]\s)(Nam|Linh|Mẹ|Ông Tư)(?:\s+(?:nói|hỏi|hét|gọi|thì thầm|đọc|kêu|thú nhận|đáp|cười|khóc))?\s*:\s*“([^”]+)”', narr):
        cues.append((m.start(), f"{m.group(1)}: {m.group(2).strip()}"))
    if not cues:
        for m in re.finditer(r'“([^”]{4,60})”', narr):
            cues.append((m.start(), m.group(1).strip()))
    if not cues:
        first = re.split(r'(?<=[.!?])\s', narr)[0][:58]
        return [{'at': 0.0, 'text': first}]
    cues = cues[:3]
    out = []
    for pos, text in cues:
        at = min(0.78, max(0.0, pos / max(1, len(narr)) * 0.9))
        out.append({'at': round(at, 2), 'text': text[:64]})
    if out[0]['at'] > 0.25: out[0]['at'] = 0.0
    return out

def action_for(ch, narr, i):
    who = ch['who']; low = narr.lower()
    # chỉ đổi action yếu (idle/point/wave) khi narration có động từ rõ cho cảnh
    if ch.get('action') not in ('idle', 'point', 'wave', None):
        return ch['action']
    if i == 0:  # lead actor theo động từ cảnh
        for kws, act in [(['ôm'], 'hug'), (['khóc', 'bật khóc', 'nước mắt'], 'cry'),
                         (['cười lớn', 'bật cười', 'cùng cười'], 'laugh'), (['chạy', 'lao vào', 'lao tới'], 'run'),
                         (['gõ cửa', 'gõ nhẹ', 'đập cửa', 'đập mạnh', 'đập bàn'], 'knock'),
                         (['nắm tay', 'nắm chặt tay'], 'hug'), (['ngồi xuống', 'ngồi chen', 'cùng ngồi'], 'sit'),
                         (['giơ tay', 'giơ ngón'], 'raise_hand'), (['lắc đầu'], 'headshake'),
                         (['gật đầu'], 'nod'), (['che miệng', 'bịt miệng'], 'facepalm'),
                         (['vẫy'], 'wave'), (['chỉ vào', 'chỉ tay'], 'point')]:
            if any(k in low for k in kws): return act
        expr = ch.get('expr')
        if expr in ('cry', 'sad'): return 'cry'
        if expr == 'laugh': return 'laugh'
        if expr == 'shock': return 'shockjump'
        if expr == 'scared': return 'recoil'
        if expr == 'love': return 'heart_hands'
        return 'talk'
    expr = ch.get('expr')
    if expr in ('cry',): return 'cry'
    if expr == 'laugh': return 'laugh'
    if expr == 'shock': return 'recoil'
    return ch.get('action') or 'idle'

# backup nguyên trạng trước annotate (chỉ tạo 1 lần)
bak = os.path.join(SRC, 'backup_081_100_pre_visualfix.zip')
if not os.path.exists(bak):
    with zipfile.ZipFile(bak, 'w', zipfile.ZIP_DEFLATED) as z:
        for n in EPS:
            z.write(os.path.join(SRC, 'episodes', f'{n:03d}.json'), f'episodes/{n:03d}.json')
    print('backup', bak, os.path.getsize(bak))

for n in EPS:
    path = os.path.join(SRC, 'episodes', f'{n:03d}.json')
    ep = json.load(open(path)); phil, score, dkind, db, da, deff = META[n]
    ep['philosophy'] = phil; ep['philosophyScore'] = score
    for i, s in enumerate(ep['scenes']):
        low = s['narration'].lower()
        for filler in ('bóng người kéo dài trên nền', 'bóng người kéo dài', 'tiếng chuông xa vang lên lạnh lẽo',
                       'tiếng chuông xa xa vang lên', 'gương mặt', 'chuông tháp vang', 'chuông tháp đổ'):
            low = low.replace(filler, '')
        kind = dkind
        for kws, k in RULES:
            if any(kw in low for kw in kws): kind = k; break
        before, after, effect = SIGNS.get(kind, SIGNS['sign'])
        if i == 2: before, after, effect = 'LUẬT MỚI!', da, deff
        if i in (0, 1, 16, 17, 18, 19) and kind == dkind: before, after, effect = db, da, deff
        s['event'] = {'kind': kind, 'label': '', 'before': before[:12], 'after': after[:12],
                      'effect': effect, 'x': 0.95, 'z': -2.15, 'scale': 0.82}
        s['eventFocus'] = [0.95, 1.4, -2.15]
        s.pop('ruleCard', None); s['handheld'] = False; s['autoShots'] = False
        s['detail'] = DETAIL.get(s['env'], ['plants', 'dust']); s['detailSeed'] = n * 100 + i
        s['subtitles'] = subtitles(s['narration']); s['subtitle'] = s['subtitles'][0]['text']
        pat = PATTERNS[(i + n) % 4]
        s['shots'] = [{'preset': p, 'target': min(t, len(s['chars']) - 1), 'at_frac': a, 'dur_frac': d}
                      for (p, t), (a, d) in zip(pat, FRACS)]
        props = dict(s.get('props') or {})
        props['crowd'] = 1 if s['env'] in ('street_day', 'market', 'bus_stop', 'clock_tower') and i % 3 == 0 else 0
        s['props'] = props
        for j, c in enumerate(s['chars']):
            c['action'] = action_for(c, s['narration'], j)
            c.setdefault('at', 0.2); c.setdefault('span', 0.55)
            if c['x'] > 0.2: c['x'] = 0.2
            if c['x'] < -2.1: c['x'] = -2.1
            c['z'] = max(-2.45, min(-1.35, c.get('z', -1.8)))
            if c.get('action') not in ('turn', 'march', 'sneak', 'run') and abs(c.get('ry', 0)) > 0.35:
                c['ry'] = 0.35 if c['ry'] > 0 else -0.35
        # tránh chồng chéo: tách x tối thiểu 0.75 theo thứ tự
        xs = sorted(range(len(s['chars'])), key=lambda j: s['chars'][j]['x'])
        for a, b in zip(xs, xs[1:]):
            if s['chars'][b]['x'] - s['chars'][a]['x'] < 0.75:
                s['chars'][b]['x'] = min(0.2, s['chars'][a]['x'] + 0.75)
    json.dump(ep, open(path, 'w'), ensure_ascii=False, indent=1)
    print(n, ep['title'], 'score', score, 'events', [s['event']['kind'] for s in ep['scenes']])
print('DONE 081-100 visualfix')
