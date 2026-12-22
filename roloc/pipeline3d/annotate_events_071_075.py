#!/usr/bin/env python3
"""Gắn spec.event {kind,label,before,after,effect} cho episodes 071-075 (visual specificity).
Mỗi cảnh 1 prop cụ thể + trạng thái trước/sau đọc được trên bảng dyn sign.
Chạy lại được (idempotent): ghi đè field event/eventFocus, không đụng narration/TTS."""
import json, os, re
SRC = os.path.dirname(os.path.abspath(__file__))

# (keywords, kind, label, before, after, effect)
RULES = [
 (['bóng chạm','bóng lao','bóng hai','bóng ai','bóng biến','bóng không','bóng của','bóng Nam','bóng Linh','bóng'], 'shadow','CÁI BÓNG','BÓNG CHƯA CHẠM','BÓNG CHẠM NHAU!','move'),
 (['đồng hồ','7 giờ','5 phút','đếm ngược','chuông'], 'clock','ĐỒNG HỒ','CHƯA TỚI GIỜ','ĐÚNG GIỜ!','count'),
 (['tóc dựng','tóc xanh','tóc hồng','tóc Nam','tóc Linh','tóc cậu','tóc xẹp','tóc'], 'hair','MÁI TÓC','NÓI THẬT: TÓC XẸP','NÓI DỐI: TÓC DỰNG!','grow'),
 (['bước chân','nhón chân','bước đi','bước nhẹ','bước đều','đi nhẹ','chạy','nhảy','đáp xuống','leo'], 'footstep','BƯỚC CHÂN','BƯỚC THƯỜNG','BƯỚC RA NHẠC!','move'),
 (['nốt nhạc','nhạc','đàn','lễ hội'], 'music','NỐT NHẠC','IM LẶNG','NHẠC VANG LÊN!','float'),
 (['ớt','kem','mật ong','chanh','gừng','kẹo','tỏi','bánh mì','nước lọc','quả dại','mù tạt','cháo','sữa','canh','bánh','ăn','món','giọng'], 'food','MÓN ĂN','CHƯA ĂN','GIỌNG ĐỔI RỒI!','glow'),
 (['cười','bay','lơ lửng','diều','dây','gió','hạ xuống','đỉnh tháp'], 'balloon','CƯỜI LÀ BAY','CHÂN CHẠM ĐẤT','BAY LÊN!','float'),
 (['xe buýt','xe sắp','lên xe'], 'bus','XE BUÝT','CHƯA TỚI','XE TỚI RỒI!','move'),
 (['chợ','túi','hộp cơm','siêu thị'], 'stall','SẠP CHỢ','CHƯA MUA','ĐÃ MUA!','glow'),
 (['thiệp','bảng luật','bài tập','bình hoa','rau'], 'letter','TỜ GIẤY','CHƯA MỞ','ĐÃ MỞ!','open'),
 (['gà','cặp','ghế','bàn'], 'chair','CHIẾC GHẾ','GHẾ TRỐNG','NGỒI XUỐNG!','shake'),
 (['cửa','sân','bếp','nhà'], 'door','CÁNH CỬA','CỬA ĐÓNG','CỬA MỞ!','open'),
]
EP_DEFAULT = {71:('shadow','CÁI BÓNG','BÓNG CHƯA CHẠM','ĐỔI CHỖ!','swap'),
              72:('hair','MÁI TÓC','NÓI THẬT: TÓC XẸP','NÓI DỐI: TÓC DỰNG!','grow'),
              73:('footstep','BƯỚC CHÂN','BƯỚC THƯỜNG','BƯỚC RA NHẠC!','move'),
              74:('food','MÓN ĂN','CHƯA ĂN','GIỌNG ĐỔI RỒI!','glow'),
              75:('balloon','CƯỜI LÀ BAY','CHÂN CHẠM ĐẤT','BAY LÊN!','float')}
# trạng thái đảo ngược khi narration nói thật/xẹp/hạ/im lặng
CALM = ['nói thật','thật thà','tóc xẹp','xẹp xuống','bình thường','hạ xuống','chạm đất','đứng yên','im lặng','nín cười','nghiêm','dịu','mềm rồi','trong veo','thoát rồi']

for n in range(71, 76):
    p = os.path.join(SRC, 'episodes', f'{n:03d}.json')
    d = json.load(open(p))
    for i, s in enumerate(d['scenes']):
        text = s.get('narration', '').replace('bong bóng','').replace('Bong bóng','').replace('bóng ma','').replace('Bóng ma','')
        kind, label, before, after, effect = EP_DEFAULT[n]
        for kws, k, lb, b, a, e in RULES:
            if any(kw.lower() in text.lower() for kw in kws):
                kind, label, before, after, effect = k, lb, b, a, e
                break
        if any(c in text.lower() for c in CALM) and kind in ('hair', 'balloon', 'music'):
            before, after = after, before
            effect = 'fall' if kind == 'balloon' else 'shrink'
        # scene 3 = rule reveal: sign shows rule state; scene 20 = comment: prop pulses
        if i == 2:
            before, after = 'LUẬT MỚI!', after
        s['event'] = {'kind': kind, 'label': label, 'before': before, 'after': after,
                      'effect': effect, 'x': 2.05, 'z': -2.15}
        s['eventFocus'] = [2.05, 1.5, -2.15]
        s['autoShots'] = True
    json.dump(d, open(p, 'w'), ensure_ascii=False, indent=1)
    kinds = [s['event']['kind'] for s in d['scenes']]
    print(n, d['title'], 'events', len(kinds), kinds)
print('DONE 071-075')
