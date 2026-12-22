#!/usr/bin/env python3
"""Tập 101 vòng 1: Bảng Điểm Tử Tế — triết lý ẩn 8.5/10."""
import json, os, shutil
SRC = os.path.dirname(os.path.abspath(__file__))
old = os.path.join(SRC, 'episodes/101.json')
bak = os.path.join(SRC, 'episodes/101_old_chia-khoa.json.bak')
if not os.path.exists(bak):
    shutil.copy(old, bak)

# env, narration, chars[(who,expr,action)], event(kind,before,after,effect), sfx
S = [
 ('market', 'Nam: “Chín mươi chín điểm! Chỉ một việc tốt nữa thôi!” Bảng điểm trên cổng chợ sáng rực, cả phố vỗ tay, còn Linh nhìn cậu rất lâu.',
  [('nam','grin','cheer'),('linh','sad','idle'),('ongTu','blank','idle')], ('sign','99 ĐIỂM','THIẾU 1!','glow'), 'ding'),
 ('living_room', 'Sáng hôm ấy, mẹ đau lưng vẫn nấu thêm một bát cháo, để dành cho bà cụ đầu ngõ. Bảng điểm của mẹ hiện số không tròn trĩnh.',
  [('me','sad','talk'),('nam','shock','point'),('linh','smile','idle')], ('food','0 ĐIỂM','BÁT CHÁO','glow'), 'whisper'),
 ('market', 'Ông Tư nói luật ở Mười Ba: việc tốt có người thấy thì được điểm, đủ một trăm đổi một ngày không đau cho người thân. Việc không ai thấy, không điểm.',
  [('ongTu','blank','talk'),('nam','shock','recoil'),('linh','scared','idle')], ('sign','LUẬT MỚI!','100 ĐIỂM','count'), 'sting'),
 ('street_day', 'Nam dìu bà cụ qua đường, quay lại ba lần cho chắc có người thấy. Bảng cộng mười điểm, bà cụ vẫn chưa qua hết nửa đường.',
  [('nam','grin','walk'),('linh','angry','point')], ('footstep','+10 ĐIỂM','AI THẤY?','move'), 'ding'),
 ('market', 'Cậu nhặt ví trả người bán hàng trước đám đông, điểm nhảy lên bốn mươi. Linh hỏi: “Nếu không ai đứng đây, cậu có nhặt không?” Nam im lặng.',
  [('nam','smile','raise_hand'),('linh','sad','talk')], ('stall','40 ĐIỂM','IM LẶNG','glow'), 'ding'),
 ('classroom', 'Từ hôm đó, cả lớp tranh nhau làm việc tốt trước bảng điểm. Một bạn ngã ở cuối lớp, không ai đỡ, vì góc ấy bảng không nhìn thấy.',
  [('nam','shock','point'),('linh','sad','kneel_look')], ('chair','AI THẤY?','GÓC KHUẤT','shake'), 'whisper'),
 ('supermarket', 'Nam mua sữa cho mẹ bằng điểm thưởng, bảng cộng thêm mười lăm. Về nhà, mẹ chỉ hỏi cậu đã ăn gì chưa, không hỏi điểm.',
  [('nam','grin','cheer'),('me','smile','talk')], ('stall','55 ĐIỂM','MẸ HỎI','glow'), 'ding'),
 ('house_front', 'Đêm ấy mẹ đau đến không ngủ được, vẫn gượng dậy đắp chăn cho Nam. Bảng điểm ngoài cổng vẫn ghi tên mẹ: không điểm.',
  [('me','sad','kneel_look'),('nam','cry','idle')], ('nameplate','MẸ: 0','ĐẮP CHĂN','appear'), 'whisper'),
 ('market', 'Nam hứa với Linh: “Tớ sẽ đủ một trăm điểm, mẹ sẽ có một ngày không đau.” Linh nói: “Vậy đừng làm vì bảng nữa.”',
  [('nam','determined','talk'),('linh','sad','headshake')], ('sign','70 ĐIỂM','ĐỪNG VÌ BẢNG','count'), 'whisper'),
 ('street_day', 'Cậu sửa xe cho bác giao hàng giữa phố, mọi người quay phim, điểm lên tám mươi lăm. Bác cảm ơn, nhưng Nam chỉ nhìn lên bảng.',
  [('nam','grin','kneel_look'),('linh','angry','point')], ('sign','85 ĐIỂM','NHÌN BẢNG','glow'), 'ding'),
 ('bus_stop', 'Một em bé đeo chuông nhỏ bị lạc, khóc ở bến xe vắng. Nam nhìn quanh, không một ai, bảng điểm im lìm không sáng.',
  [('nam','shock','recoil'),('linh','scared','kneel_look')], ('bell','KHÔNG AI','EM BÉ LẠC','shake'), 'whisper'),
 ('bus_stop', 'Linh nắm tay em bé, nói: “Đưa em về nhà trước đã.” Nam chần chừ, vì chợ sắp đóng, chỉ còn một việc tốt nữa là đủ điểm.',
  [('linh','sad','hug'),('nam','scared','back_away')], ('bell','CHỢ SẮP ĐÓNG','ĐƯA EM VỀ','shake'), 'sting'),
 ('market', 'Nam chạy về chợ, giúp ông bán hàng xếp thùng trước đám đông. Bảng nổ pháo giấy: chín mươi chín điểm, thiếu đúng một.',
  [('nam','grin','run'),('ongTu','blank','idle')], ('stall','99 ĐIỂM','THIẾU 1!','glow'), 'ding'),
 ('street_day', 'Trời đổ mưa. Tiếng chuông nhỏ của em bé vang lên từ con hẻm tối, yếu dần. Linh đã ướt sũng, vẫn ôm em bé chờ mẹ em.',
  [('linh','cry','hug'),('nam','shock','freeze')], ('rain','MƯA RƠI','CHUÔNG NHỎ','rain'), 'whoosh'),
 ('street_day', 'Ông Tư đứng dưới mái hiên, bảng điểm của ông cũng là số không. Ông nói: “Ta từng đủ một trăm. Rồi ta không dám làm việc tốt nữa.”',
  [('ongTu','sad','talk'),('nam','shock','recoil')], ('sign','ÔNG TƯ: 0','TỪNG 100','vanish'), 'whisper'),
 ('market', 'Cổng chợ bắt đầu khép, bảng đếm ngược mười giây. Chỉ cần Nam hét lên việc mình sắp làm, cả phố sẽ nhìn, một điểm cuối sẽ tới.',
  [('nam','scared','raise_hand'),('linh','cry','hug')], ('door','10 GIÂY','KÊU LÊN?','open'), 'sting'),
 ('street_day', 'Nam không hét. Cậu cởi áo khoác che mưa cho em bé, bế em chạy qua hẻm tối, không một ai nhìn thấy, bảng điểm tắt ngấm.',
  [('nam','determined','run'),('linh','smile','run')], ('umbrella','KHÔNG AI','CHE MƯA','move'), 'whoosh'),
 ('house_front', 'Mẹ em bé khóc, ôm con thật chặt. Chuông nhỏ reo một tiếng. Xa xa, cổng chợ đã đóng, điểm của Nam rơi về không.',
  [('nam','sad','bow'),('linh','smile','hug'),('me','smile','idle')], ('bell','ĐIỂM VỀ 0','CHUÔNG REO','shake'), 'whisper'),
 ('living_room', 'Sáng hôm sau mẹ vẫn đau, nhưng mẹ múc bát cháo nóng, chia cho Nam và Linh. Trên cổng chợ, bảng điểm hiện một dòng chưa từng có: không đo được.',
  [('me','smile','talk'),('nam','cry','hug'),('linh','smile','idle')], ('food','KHÔNG ĐO ĐC','BÁT CHÁO','glow'), 'whisper'),
 ('market', 'Nam hỏi bạn: nếu việc tốt không ai thấy thì không được điểm, bạn còn làm không? Comment nhé. Ở Mười Ba, không có gì miễn phí.',
  [('nam','smile','talk'),('linh','smile','wave'),('ongTu','smile','idle')], ('sign','LÀM KHÔNG?','COMMENT NHÉ','glow'), 'ding'),
]
POS = [(-1.5,-1.7,0.3),(-0.55,-2.0,0.1),(0.2,-2.3,-0.2)]
scenes = []
for i,(env,narr,chars,ev,sfx) in enumerate(S):
    scenes.append({
        'id': f's{i+1:02d}', 'env': env, 'narration': narr, 'subtitle': narr[:58],
        'chars': [{'who':w,'x':POS[j][0],'z':POS[j][1],'ry':POS[j][2],'expr':e,'action':a,'at':0.2,'span':0.55}
                  for j,(w,e,a) in enumerate(chars)],
        'autoShots': True, 'shotLen': 1.6, 'pad': 0.6,
        'sfx': [{'name': sfx, 'at_frac': 0.55}],
        'event': {'kind': ev[0], 'label': '', 'before': ev[1][:12], 'after': ev[2][:12],
                  'effect': ev[3], 'x': 0.95, 'z': -2.15, 'scale': 0.82},
    })
ep = {'id':'101','slug':'101_bang-diem-tu-te','title':'Bảng Điểm Tử Tế',
      'hook':'99 ĐIỂM, THIẾU 1!','rule':'LUẬT: Việc tốt có người thấy mới được điểm',
      'philosophy':'Thang đo tử tế chỉ đo số khán giả; lòng tốt thật bắt đầu khi không còn ai chấm điểm',
      'philosophyScore':8.5,'scenes':scenes}
json.dump(ep, open(old,'w'), ensure_ascii=False, indent=1)
print('101', ep['title'], len(scenes), 'words', sum(len(s['narration'].split()) for s in scenes))
