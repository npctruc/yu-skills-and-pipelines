#!/usr/bin/env python3
"""076 Gương Nói Ngược: mirror prop chính 20/20 cảnh, before=lời người, after=gương nói ngược."""
import json, os
SRC=os.path.dirname(os.path.abspath(__file__))
# (label,before,after,effect)
E=[
 ('GƯƠNG','NAM: ĐẸP TRAI!','GƯƠNG: XẤU QUÁ!','shake'),
 ('GƯƠNG','LINH: VUI QUÁ!','GƯƠNG: BUỒN QUÁ!','shake'),
 ('GƯƠNG','LUẬT MỚI!','GƯƠNG NÓI NGƯỢC!','glow'),
 ('GƯƠNG','GƯƠNG ĐANG MỞ','PHỦ VẢI CHE GƯƠNG','vanish'),
 ('DÃY GƯƠNG','ĐỪNG NHÌN GƯƠNG','HÌNH MÉO MÓ!','shake'),
 ('GƯƠNG','GIƠ TAY PHẢI','GƯƠNG: TAY TRÁI!','swap'),
 ('GƯƠNG','VÁY ĐẸP KHÔNG?','GƯƠNG: XẤU LẮM!','shake'),
 ('GƯƠNG','GHÉT LUẬT NÀY!','GƯƠNG: YÊU LUẬT NÀY!','glow'),
 ('KÍNH XE','KÍNH XE = GƯƠNG','ĐỪNG NHÌN!','shake'),
 ('MẶT HỒ','MẶT HỒ NHƯ GƯƠNG','IM LẶNG!','glow'),
 ('GƯƠNG TIỆM','ĐI BÊN TRÁI','GƯƠNG: BÊN PHẢI!','swap'),
 ('GƯƠNG','CON NGOAN LẮM','GƯƠNG: CON HƯ LẮM!','shake'),
 ('GƯƠNG','TỰ CHÊ TRƯỚC','GƯƠNG SẼ KHEN!','glow'),
 ('GƯƠNG','HỌC DỞ QUÁ!','GƯƠNG: HỌC GIỎI QUÁ!','glow'),
 ('GƯƠNG','HÁT DỞ LẮM!','GƯƠNG: HÁT HAY LẮM!','glow'),
 ('GƯƠNG THÁP','GƯƠNG THÁP MẠNH NHẤT','TRÁNH XA!','grow'),
 ('GƯƠNG THÁP','THUA RỒI!','GƯƠNG: THẮNG RỒI!','shake'),
 ('GƯƠNG','GƯƠNG CHỊU THUA','BÌNH THƯỜNG RỒI!','glow'),
 ('GƯƠNG','TỰ KHEN THẬT','GƯƠNG CƯỜI THEO','glow'),
 ('GƯƠNG','BẠN NÓI GÌ?','COMMENT NHÉ!','glow'),
]
p=os.path.join(SRC,'episodes','076.json'); d=json.load(open(p))
assert len(d['scenes'])==20==len(E)
for s,(label,before,after,effect) in zip(d['scenes'],E):
    s['event']={'kind':'mirror','label':label,'before':before,'after':after,'effect':effect,'x':2.05,'z':-2.15}
    s['eventFocus']=[2.05,1.5,-2.15]; s['autoShots']=True
json.dump(d,open(p,'w'),ensure_ascii=False,indent=1)
print('076',d['title'],'events',len(E),'all mirror')
