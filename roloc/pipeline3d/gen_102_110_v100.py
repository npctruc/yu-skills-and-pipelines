#!/usr/bin/env python3
"""102-110 theo chuan v100 Ken duyet 2026-12-16: staging doi dien, actions
nghia den, pill thang do, audio chi giong doc (sfx=[] moi canh)."""
import json, os
ROOT=os.path.dirname(os.path.abspath(__file__))
# scene: (env, narration, chars, event_kind, before, after, effect)
# chars: who:expr:action|who:expr:action  (2-3 nguoi, doi dien nhau)
EPS=[]
EPS.append(dict(id='102',slug='102_loi-hua-100-giay',title='Mỗi Lời Hứa Chỉ Sống 100 Giây',
 hook='CÒN 3 GIÂY NỮA LÀ MẤT!',rule='LUẬT: Lời hứa không giữ trong 100 giây sẽ biến mất',
 philosophy='Hứa thì dễ và được khen ngay; giữ lời mới tốn thời gian thật, nên người ta thích hứa hơn làm',
 philosophyScore=8.5,pill=('⏳ GIÂY CÒN LẠI',100),
 score=[(3,0),(100,0),(100,0),(72,-28),(45,-27),(18,-27),(96,0),(60,-36),(30,-30),(8,-22),(100,0),(55,-45),(20,-35),(6,-14),(100,0),(40,-60),(12,-28),(0,-12),(100,0),(100,0)],
 scenes=[
 ('market','Nam hét lên giữa chợ: “Ba giây nữa thôi!” Đồng hồ trên đầu cậu chỉ còn ba giây, còn Linh thì đang chạy tới với chiếc hộp trên tay.','nam:scared:point|linh:determined:run|ongTu:blank:nod','clock','3 GIÂY','HẾT GIỜ','count'),
 ('living_room','Sáng ấy mẹ hứa để dành bát cháo cho bà cụ đầu ngõ, rồi lặng lẽ mang đi ngay, không chờ ai khen. Đồng hồ của mẹ chẳng bao giờ hiện số.','me:tender:walk|nam:blank:idle','food','BÁT CHÁO','ĐÃ GIỮ LỜI','glow'),
 ('market','Ông Tư giảng luật của thị trấn Mười Ba: mỗi lời hứa chỉ sống một trăm giây, không giữ kịp là nó tan như bong bóng. Ai hứa càng to, đồng hồ càng kêu càng nhanh.','ongTu:blank:talk|nam:confused:think|linh:worried:idle','clock','100 GIÂY','TAN BIẾN','count'),
 ('classroom','Nam hứa cho cả lớp mượn vở, hứa giúp bạn trực nhật, hứa đá bóng sau giờ học. Ba đồng hồ cùng lúc đếm ngược trên đầu cậu.','nam:grin:raise_hand|linh:worried:headshake|npc:smile:cheer','sign','3 LỜI HỨA','ĐẾM NGƯỢC','glow'),
 ('street_day','Cậu chạy như bay trả vở cho bạn, đồng hồ dừng ở bảy mươi hai giây. Bạn cười cảm ơn, nhưng hai đồng hồ kia vẫn đang chạy.','nam:determined:run|npc:smile:wave|linh:worried:point','book','72 GIÂY','CÒN 2 CÁI','move'),
 ('school_hall','Nam quét lớp thay bạn trực nhật, mồ hôi ướt áo, đồng hồ thứ hai dừng ở mười tám giây. Ngoài sân, trận bóng đã bắt đầu mà không có cậu.','nam:sleepy:walk|linh:sad:idle','sign','18 GIÂY','LỠ TRẬN BÓNG','glow'),
 ('street_sunset','Chiều đó Nam hứa với Linh một điều rất nhỏ: mai sẽ đến sớm, mang theo chiếc hộp đựng thư của lớp. Linh nhìn cậu, không cười, chỉ gật đầu.','nam:smile:talk|linh:hesitant:nod','box','HỨA VỚI LINH','100 GIÂY','open'),
 ('supermarket','Nhưng mẹ nhờ Nam mua thuốc, người bán hàng nhờ cậu xếp thùng, ai cũng nói chỉ một phút thôi. Đồng hồ của Linh tụt xuống sáu mươi giây.','nam:worried:walk|me:sad:talk|npc:blank:point','basket','60 GIÂY','AI CŨNG NHỜ','move'),
 ('market','Nam hứa thêm với ông bán hàng sẽ quay lại trả tiền thừa, rồi lại hứa với bác bảo vệ trông xe giúp. Mỗi lời hứa mới lại ăn mất giây của lời hứa cũ.','nam:hesitant:talk|npc:angry:point|ongTu:worried:headshake','wallet','30 GIÂY','HỨA CHỒNG HỨA','shake'),
 ('street_night','Đêm xuống, đồng hồ của Linh chỉ còn tám giây mà Nam vẫn kẹt giữa chợ. Cậu nhìn chiếc hộp trong tay, lần đầu tiên thấy sợ một lời hứa nhỏ.','nam:scared:freeze|linh:sad:idle','clock','8 GIÂY','SẮP TAN','count'),
 ('living_room','Mẹ đặt tay lên vai Nam, nói mẹ chưa từng hứa điều gì to tát, chỉ làm xong điều đã nói. Rồi mẹ đưa cậu chiếc áo khoác, không hỏi thêm.','me:tender:talk|nam:sad:nod','jacket','MẸ KHÔNG HỨA','MẸ LÀM','glow'),
 ('street_day','Sáng hôm sau Nam lại hứa với cả lớp sẽ mang hộp thư đến đúng giờ, đồng hồ mới hiện một trăm giây. Linh đứng xa, ôm chiếc hộp, chờ cậu thật.','nam:determined:raise_hand|linh:worried:idle|npc:smile:cheer','box','100 GIÂY','LINH ĐANG CHỜ','open'),
 ('market','Giữa đường, một em bé khóc vì lạc mẹ, níu áo Nam không buông. Đồng hồ tụt còn hai mươi giây, còn Linh thì vẫn đang chờ ở cổng chợ.','nam:hesitant:kneel_look|emBe:cry:cry|linh:worried:point','bell','20 GIÂY','EM BÉ LẠC','shake'),
 ('market','Nam nhìn đồng hồ sáu giây, nhìn em bé, rồi nhìn về phía Linh. Ba giây cuối cùng, cậu hét lên như cảnh đầu tiên bạn đã thấy.','nam:scared:point|linh:determined:run|emBe:cry:idle','clock','6 GIÂY','3 GIÂY','count'),
 ('street_day','Ông Tư đi ngang, nói ông từng hứa với vợ sẽ về ăn cơm đúng giờ, suốt bốn mươi năm chưa lỡ một lần. Đồng hồ của ông không hiện số, vì ông chưa từng hứa cho ai nghe.','ongTu:bittersweet:talk|nam:blank:nod','sign','40 NĂM','KHÔNG ĐỒNG HỒ','glow'),
 ('market','Cổng chợ sắp đóng, Linh giơ chiếc hộp lên, chỉ cần Nam chạy tới là kịp. Nhưng em bé vẫn níu chặt áo cậu, khóc không thành tiếng.','linh:worried:raise_hand|nam:hesitant:back_away|emBe:cry:hug','door','40 GIÂY','CỔNG SẮP ĐÓNG','shake'),
 ('street_day','Nam quỳ xuống, bế em bé lên, chạy ngược về phía mẹ của em, mặc đồng hồ của Linh đếm về mười hai giây. Cậu không hét nữa, chỉ chạy.','nam:determined:run|emBe:cry:hug|linh:shock:recoil','footstep','12 GIÂY','CHẠY NGƯỢC','move'),
 ('house_front','Mẹ em bé ôm con khóc, đồng hồ trên đầu Nam tan thành bong bóng, lời hứa với Linh chính thức biến mất. Linh đứng ở cổng chợ, chiếc hộp vẫn chưa được trao.','nam:sad:bow|npc:cry:hug|linh:sad:headshake','clock','0 GIÂY','LỜI HỨA TAN','vanish'),
 ('street_sunset','Chiều hôm sau Nam đến sớm hơn mọi người, lặng lẽ đặt chiếc hộp trước mặt Linh, không hứa thêm câu nào. Linh mở hộp, bên trong là thư của cả lớp, còn nguyên.','nam:hesitant:bow|linh:bittersweet:talk','box','KHÔNG HỨA','ĐÃ ĐẾN SỚM','open'),
 ('market','Nam hỏi bạn: nếu lời hứa của bạn chỉ sống một trăm giây, bạn sẽ hứa ít đi, hay chạy nhanh hơn? Comment nhé.','nam:smile:point|linh:smile:wave|ongTu:smile:nod','sign','HỨA ÍT ĐI?','COMMENT!','glow'),
]))
EPS.append(dict(id='103',slug='103_gia-tren-dau',title='Ai Cũng Có Giá Trên Đầu',
 hook='MẸ CÓ GIÁ 0 ĐỒNG?!',rule='LUẬT: Giá trên đầu tăng theo số người nhìn bạn',
 philosophy='Thị trường định giá con người bằng sự chú ý; người lặng lẽ chăm sóc người khác thường bị định giá bằng không',
 philosophyScore=8.8,pill=('💰 GIÁ CỦA NAM',1000),
 score=[(900,0),(0,0),(100,0),(250,150),(480,230),(700,220),(850,150),(920,70),(990,70),(1000,10),(0,0),(1000,0),(640,-360),(300,-340),(0,0),(120,120),(45,-75),(0,-45),(13,13),(13,0)],
 scenes=[
 ('market','Giá trên đầu Nam nhảy lên chín trăm, cả chợ vỗ tay quay phim cậu. Còn mẹ đứng ngay cạnh, giá trên đầu mẹ là số không tròn trĩnh.','nam:grin:cheer|me:blank:idle|linh:worried:headshake','sign','900','MẸ: 0 ĐỒNG','glow'),
 ('living_room','Sáng ấy mẹ dậy từ bốn giờ nấu cháo, giặt áo, rồi đi làm, không ai nhìn thấy. Giá của mẹ vẫn là không, như mọi ngày.','me:tender:walk|nam:sad:idle','food','4 GIỜ SÁNG','GIÁ: 0','glow'),
 ('market','Ông Tư nói luật thị trấn: ai được nhiều người nhìn, giá càng cao, đủ một nghìn sẽ được đổi một điều ước. Người không ai nhìn thì giá bằng không.','ongTu:blank:talk|nam:confused:think|linh:worried:idle','sign','1000 = ƯỚC','0 = VÔ HÌNH','glow'),
 ('classroom','Nam đứng lên phát biểu thật to, cả lớp quay lại nhìn, giá nhảy lên hai trăm năm mươi. Linh ngồi cạnh, giá của Linh chỉ có mười ba.','nam:proud:raise_hand|linh:blank:idle|npc:smile:clap','sign','250','LINH: 13','glow'),
 ('street_day','Cậu giúp bác giao hàng sửa xe giữa phố, người qua đường dừng lại xem, giá lên bốn trăm tám mươi. Bác cảm ơn, nhưng Nam chỉ nhìn con số trên đầu mình.','nam:determined:kneel_look|npc:smile:bow|linh:worried:point','bike','480','AI ĐANG XEM?','shake'),
 ('supermarket','Trong siêu thị, Nam xách giỏ cho bà cụ trước hàng người, giá vọt lên bảy trăm. Bà cụ nói cảm ơn cháu, cậu nghe mà mắt vẫn dán vào bảng giá.','nam:grin:walk|npc:tender:nod|linh:sad:headshake','basket','700','BÀ CỤ CẢM ƠN','move'),
 ('market','Nam biểu diễn tung hứng giữa chợ, đám đông reo hò, giá lên tám trăm năm mươi. Mẹ đi ngang xách túi rau, không ai quay lại nhìn mẹ.','nam:grin:cheer|me:blank:walk|linh:worried:idle','stall','850','MẸ ĐI NGANG','spin'),
 ('school_hall','Ở trường, Nam được mời lên sân khấu, giá chín trăm hai mươi, bạn bè xin chụp hình chung. Linh đứng cuối hành lang, giá vẫn mười ba.','nam:proud:wave|linh:sad:idle|npc:smile:cheer','sign','920','LINH: 13','glow'),
 ('market','Chỉ còn mười nữa là đủ một nghìn, Nam hứa sẽ ước cho mẹ một ngày không đau lưng. Mẹ nghe vậy chỉ cười, bảo mẹ không cần điều ước.','nam:determined:talk|me:tender:headshake|linh:worried:nod','sign','990','THIẾU 10','glow'),
 ('street_night','Đêm đó giá của Nam chạm một nghìn, bảng giá trên cổng chợ sáng rực. Cậu chạy về nhà, muốn ước ngay cho mẹ.','nam:grin:run|linh:worried:run','sign','1000','ĐỦ RỒI!','glow'),
 ('living_room','Nhưng mẹ đang sốt, nằm co trên giường, giá trên đầu mẹ vẫn là không. Nam đứng ở cửa, điều ước trong tay bỗng nặng như đá.','me:sleepy:freeze|nam:shock:recoil','blanket','MẸ SỐT','GIÁ VẪN 0','glow'),
 ('market','Bảng giá hỏi Nam muốn ước gì, đám đông chờ cậu nói điều gì thật lớn. Linh nắm tay cậu, nói nhỏ: ước cho mẹ đi, đừng nhìn họ nữa.','nam:hesitant:think|linh:worried:talk|ongTu:blank:nod','sign','ƯỚC GÌ?','ĐỪNG NHÌN HỌ','glow'),
 ('street_night','Nam quay lưng lại với đám đông, chạy về nhà chăm mẹ, giá tụt xuống sáu trăm bốn mươi. Tiếng vỗ tay sau lưng nhỏ dần, rồi tắt hẳn.','nam:determined:run|linh:smile:run','footstep','640','QUAY LƯNG','move'),
 ('living_room','Cậu đắp chăn cho mẹ, nấu cháo, ngồi cạnh giường cả đêm, giá còn ba trăm. Mẹ tỉnh dậy, nắm tay cậu, không biết giá của con đang rơi.','nam:tender:tuck_blanket|me:sleepy:smile','blanket','300','ĐẮP CHĂN CHO MẸ','glow'),
 ('street_day','Ông Tư nói giá của ông cũng là không, từ ngày ông thôi đứng giữa chợ. Ông bảo người ta chỉ định giá được thứ họ nhìn thấy, không định giá được thứ giữ họ sống.','ongTu:bittersweet:talk|nam:blank:nod','sign','ÔNG TƯ: 0','GIỮ NGƯỜI SỐNG','glow'),
 ('market','Sáng hôm sau mẹ khỏe hơn, đi chợ cùng Nam, có người hỏi thăm mẹ một câu. Giá trên đầu mẹ nhích lên một trăm hai mươi, lần đầu tiên không phải số không.','me:smile:walk|nam:smile:walk|npc:smile:wave','basket','MẸ: 120','CÓ NGƯỜI HỎI','move'),
 ('living_room','Nam ở nhà rửa bát, phơi áo, làm những việc không ai nhìn, giá của cậu còn bốn mươi lăm. Cậu nhìn con số, rồi quay lại rửa tiếp.','nam:blank:walk|me:tender:nod','cup','45','RỬA BÁT TIẾP','move'),
 ('house_front','Chiều ấy giá của Nam về không, đúng bằng giá của mẹ ngày trước. Hai mẹ con nhìn nhau cười, chẳng ai thấy buồn.','nam:bittersweet:smile|me:smile:hug|linh:smile:nod','sign','NAM: 0','GIỐNG MẸ','vanish'),
 ('market','Hôm sau bà cụ ở siêu thị gọi tên Nam, hỏi thăm mẹ cậu đã khỏe chưa. Giá trên đầu Nam hiện mười ba, nhỏ thôi, nhưng là lần đầu cậu thấy nó đẹp.','npc:tender:talk|nam:smile:bow|linh:smile:wave','sign','13','ĐẸP LẦN ĐẦU','glow'),
 ('market','Nam hỏi bạn: nếu giá trên đầu bạn tăng theo số người nhìn, bạn sẽ sống cho đám đông, hay cho người giá không đồng? Comment nhé.','nam:smile:point|linh:smile:nod|me:smile:wave','sign','GIÁ BAO NHIÊU?','COMMENT!','glow'),
]))
EPS.append(dict(id='104',slug='104_noi-that-tre-lai',title='Nói Thật Thì Trẻ Lại, Nói Dối Thì Già Đi',
 hook='NAM GIÀ ĐI 30 TUỔI!',rule='LUẬT: Nói dối một câu, già thêm một tuổi',
 philosophy='Sự thật thường làm người ta khó chịu trước mắt; nói dối mua được yên ổn ngắn hạn bằng cái giá dài hạn',
 philosophyScore=8.2,pill=('🎂 TUỔI TRÊN MẶT',80),
 score=[(47,0),(17,0),(17,0),(18,1),(21,3),(26,5),(24,-2),(31,7),(38,7),(45,7),(17,0),(52,7),(58,6),(63,5),(80,0),(66,-14),(59,-7),(47,-12),(30,-17),(17,-13)],
 scenes=[
 ('classroom','Nam vừa nói dối cô giáo xong, mặt cậu già đi thấy rõ, tóc bạc trắng một mảng. Cả lớp im phăng phắc, Linh nhìn cậu như nhìn ông cụ.','nam:shock:recoil|linh:scared:back_away|npc:shock:point','hair','17 TUỔI','47 TUỔI','grow'),
 ('living_room','Sáng ấy mẹ nói thật với bà bán rau là nhà mình hết tiền, xin mua chịu một bó. Mặt mẹ vẫn trẻ như mọi ngày, chẳng thêm nếp nhăn nào.','me:tender:talk|nam:blank:idle','basket','MẸ NÓI THẬT','VẪN TRẺ','glow'),
 ('market','Ông Tư giảng luật: ở thị trấn Mười Ba, nói dối một câu là già thêm một tuổi, nói thật một câu khó nghe thì trẻ lại một tuổi. Ai cũng cười, tưởng luật này dễ.','ongTu:blank:talk|nam:grin:cheer|linh:worried:headshake','sign','DỐI +1 TUỔI','THẬT -1 TUỔI','glow'),
 ('classroom','Nam nói dối là đã làm bài tập, mặt già thêm một tuổi, mười tám. Cậu cười trừ, bảo một tuổi thì có sao đâu.','nam:embarrassed:shrug|linh:worried:point','book','18 TUỔI','CÓ SAO ĐÂU','grow'),
 ('street_day','Cậu nói dối bạn là bận, nói dối bác bảo vệ là đi muộn vì xe hỏng, nói dối Linh là không sao. Ba câu, ba tuổi, mặt cậu thành hai mươi mốt.','nam:hesitant:talk|linh:sad:headshake|npc:blank:nod','sign','21 TUỔI','3 CÂU DỐI','grow'),
 ('supermarket','Trong siêu thị Nam nói dối mẹ là đã mua thuốc, thật ra cậu mải chơi quên mất. Mặt cậu già thành hai mươi sáu, lưng bắt đầu còng xuống.','nam:scared:back_away|me:worried:point','basket','26 TUỔI','QUÊN MUA THUỐC','grow'),
 ('living_room','Nam thú thật với mẹ là mình quên, mẹ giận, nhưng mặt cậu trẻ lại hai tuổi. Cậu nhận ra nói thật đau một lúc, còn nói dối đau lâu hơn.','nam:sad:bow|me:angry:point','sign','24 TUỔI','THÚ THẬT','shrink'),
 ('school_hall','Ở trường, bạn bè rủ Nam nói dối cô để cả lớp được nghỉ, cậu gật đầu theo đám đông. Bảy câu dối trong một buổi, mặt cậu thành ba mươi mốt.','nam:hesitant:nod|npc:grin:cheer|linh:angry:headshake','sign','31 TUỔI','THEO ĐÁM ĐÔNG','grow'),
 ('market','Nam nói dối người bán hàng là mình không làm rơi thùng, dù ai cũng thấy. Mặt cậu già thành ba mươi tám, tóc bạc nửa đầu.','nam:embarrassed:back_away|npc:angry:point|ongTu:worried:nod','box','38 TUỔI','KHÔNG PHẢI CON','grow'),
 ('street_night','Đêm đó Nam nói dối Linh là mình ổn, thật ra cậu sợ đến không ngủ được. Mặt cậu thành bốn mươi lăm, Linh nhìn cậu rất lâu rồi bỏ đi.','nam:sad:talk|linh:sad:turn','sign','45 TUỔI','CON ỔN','grow'),
 ('living_room','Mẹ vẫn mười bảy tuổi trên mặt dù đã ngoài bốn mươi, vì mẹ chưa từng nói dối để được yên thân. Mẹ bảo trẻ hay già không nằm ở mặt, nằm ở gánh nặng mình mang.','me:tender:talk|nam:blank:nod','photo','MẸ: 17','KHÔNG GÁNH NẶNG','glow'),
 ('classroom','Hôm sau Nam nói dối cô là Linh làm vỡ kính, để mình khỏi bị phạt. Mặt cậu vọt lên năm mươi hai, còn Linh bị gọi lên bảng.','nam:scared:point|linh:cry:bow|npc:shock:idle','mirror','52 TUỔI','LINH BỊ PHẠT','shake'),
 ('school_hall','Linh không nói gì, chỉ nhìn Nam già đi từng ngày vì những câu dối nhỏ. Mặt cậu thành năm mươi tám, bạn bè bắt đầu gọi cậu là ông.','linh:sad:headshake|nam:sad:walk|npc:grin:point','sign','58 TUỔI','GỌI LÀ ÔNG','grow'),
 ('street_day','Nam muốn thú thật nhưng sợ mất mặt, lại nói thêm một câu dối nữa để che câu trước. Sáu mươi ba tuổi, cậu đi chậm như người già thật.','nam:sleepy:walk|linh:worried:walk','footstep','63 TUỔI','CHE CÂU TRƯỚC','move'),
 ('market','Ông Tư tám mươi tuổi trên mặt, nhưng ông nói ông già vì sống lâu, không phải vì nói dối. Ông bảo mặt già mà lòng nhẹ thì vẫn ngủ ngon.','ongTu:bittersweet:talk|nam:blank:nod','sign','ÔNG TƯ: 80','LÒNG NHẸ','glow'),
 ('classroom','Nam đứng lên giữa lớp, nói thật là mình làm vỡ kính, Linh không liên quan. Mặt cậu trẻ lại mười bốn tuổi trong một câu nói.','nam:determined:raise_hand|linh:shock:recoil|npc:blank:nod','mirror','66 TUỔI','CON LÀM VỠ','shrink'),
 ('living_room','Về nhà Nam thú thật với mẹ mọi câu dối trong tuần, mẹ giận rồi lại ôm cậu. Mặt cậu còn năm mươi chín, nhẹ đi thấy rõ.','nam:cry:bow|me:tender:hug','sign','59 TUỔI','THÚ THẬT HẾT','shrink'),
 ('street_sunset','Nam xin lỗi Linh, nói thật là mình sợ, mình ích kỷ, mình không ổn chút nào. Mặt cậu trẻ lại còn bốn mươi bảy, đúng tuổi lúc đầu câu chuyện.','nam:sad:bow|linh:bittersweet:nod','sign','47 TUỔI','MÌNH KHÔNG ỔN','shrink'),
 ('market','Suốt tuần sau Nam nói thật từng câu khó nghe, mặt trẻ dần về ba mươi, rồi mười bảy. Tóc đen lại, lưng thẳng lại, cậu cười như chưa từng già.','nam:smile:cheer|linh:smile:clap|me:smile:wave','hair','17 TUỔI','TÓC ĐEN LẠI','shrink'),
 ('classroom','Nam hỏi bạn: nếu mỗi câu nói dối làm bạn già thêm một tuổi, hôm nay mặt bạn bao nhiêu tuổi? Comment nhé.','nam:smile:point|linh:smile:nod','sign','BẠN BAO TUỔI?','COMMENT!','glow'),
]))
EPS.append(dict(id='105',slug='105_nho-13-dieu',title='Mỗi Người Chỉ Được Nhớ 13 Điều',
 hook='MẸ QUÊN TÊN NAM!',rule='LUẬT: Mỗi người chỉ nhớ được 13 điều',
 philosophy='Trí nhớ là lựa chọn: ta quên điều quan trọng vì đã dùng chỗ nhớ cho điều ồn ào hơn',
 philosophyScore=8.9,pill=('🧠 Ô NHỚ ĐÃ DÙNG',13),
 score=[(13,0),(12,0),(13,0),(13,0),(13,0),(13,0),(13,0),(13,0),(13,0),(13,0),(5,0),(13,0),(13,0),(13,0),(13,0),(12,-1),(11,-1),(10,-1),(9,-1),(9,0)],
 scenes=[
 ('living_room','Mẹ nhìn Nam, mỉm cười hỏi: cháu là ai, sao vào nhà cô vậy? Mười ba ô nhớ của mẹ đã đầy, và tên của Nam vừa bị đẩy ra ngoài.','me:confused:talk|nam:shock:recoil|linh:scared:point','photo','13/13 Ô','QUÊN TÊN NAM','vanish'),
 ('living_room','Trước đó mẹ vẫn nhớ mười hai điều: ngày giỗ ông, món cháo Nam thích, số nhà bà cụ đầu ngõ. Ô nhớ cuối cùng mẹ để trống, phòng khi cần.','me:tender:talk|nam:smile:nod','food','12/13 Ô','ĐỂ TRỐNG 1 Ô','glow'),
 ('market','Ông Tư giảng luật: mỗi người ở thị trấn Mười Ba chỉ nhớ được mười ba điều, nhớ thêm điều mới là quên điều cũ nhất. Ai cũng phải chọn mình sẽ quên ai.','ongTu:blank:talk|nam:confused:think|linh:worried:idle','sign','13 ĐIỀU','QUÊN ĐIỀU CŨ','glow'),
 ('classroom','Nam nhớ mật khẩu game, nhớ tên mười vị tướng, nhớ lịch đá bóng, đủ mười ba ô. Cậu quên mất hôm nay là ngày họp phụ huynh của mẹ.','nam:grin:phone|me:sad:idle|linh:worried:headshake','phone','13/13 Ô','QUÊN HỌP PHỤ HUYNH','shake'),
 ('street_day','Linh nhắc Nam ngày sinh nhật mẹ, cậu vội nhớ, và lập tức quên mất đường về nhà. Cậu đứng giữa phố quen mà như người lạ.','linh:worried:talk|nam:confused:turn','sign','NHỚ SINH NHẬT','QUÊN ĐƯỜNG VỀ','spin'),
 ('supermarket','Trong siêu thị mẹ nhớ giá từng bó rau, nhớ ai nợ mình năm nghìn, nhớ cả tiếng ho của bà cụ. Mẹ quên mất mình đã ăn cơm chưa.','me:blank:walk|nam:sad:walk','basket','NHỚ GIÁ RAU','QUÊN ĂN CƠM','move'),
 ('school_hall','Bạn bè khoe nhau nhớ hết tên người nổi tiếng, nhớ hết bài hát đang hot. Không ai nhớ tên bác bảo vệ trường, dù bác chào họ mỗi sáng.','npc:grin:cheer|nam:blank:idle|linh:sad:point','sign','NHỚ NGƯỜI HOT','QUÊN BÁC BẢO VỆ','glow'),
 ('market','Nam nhớ thêm một chiêu game mới, và quên mất lời hứa với Linh chiều nay. Linh chờ ở cổng chợ đến tối, chiếc hộp thư vẫn chưa được trao.','nam:grin:phone|linh:sad:idle','box','NHỚ CHIÊU GAME','QUÊN LỜI HỨA','shake'),
 ('living_room','Mẹ bắt đầu quên những điều nhỏ: quên tắt bếp, quên chìa khóa, quên mình vừa nói gì. Nam sợ, nhưng vẫn không chịu bỏ bớt điều nào trong đầu.','me:confused:turn|nam:worried:point','door','QUÊN TẮT BẾP','NAM KHÔNG BỎ','shake'),
 ('street_night','Đêm đó mẹ nhớ thêm tin tức trên điện thoại, một vụ cãi nhau của người lạ. Sáng hôm sau, mẹ quên tên Nam, như cảnh đầu tiên bạn đã thấy.','me:blank:phone|nam:shock:recoil','phone','NHỚ TIN NGƯỜI LẠ','QUÊN TÊN CON','vanish'),
 ('market','Ông Tư chỉ nhớ năm điều: tên vợ, ngày cưới, món cháo vợ nấu, tiếng cười của vợ, và đường về nhà. Ông bảo nhớ ít thôi, nhưng nhớ cho đáng.','ongTu:bittersweet:talk|nam:blank:nod','sign','ÔNG TƯ: 5 ĐIỀU','NHỚ CHO ĐÁNG','glow'),
 ('living_room','Nam ngồi viết ra mười ba điều mình đang nhớ, toàn game, điểm số, và những chuyện ồn ào. Không điều nào có mẹ trong đó.','nam:sad:kneel_look|linh:worried:nod','letter','13 ĐIỀU CỦA NAM','KHÔNG CÓ MẸ','open'),
 ('classroom','Cậu quyết định quên mật khẩu game, quên tên vị tướng thứ mười, để nhớ tiếng mẹ gọi mình ăn cơm. Đầu cậu nhẹ đi, như bỏ được một viên đá.','nam:determined:think|linh:smile:nod','sign','BỎ MẬT KHẨU','NHỚ TIẾNG MẸ','shrink'),
 ('street_day','Nam học nhớ tên bác bảo vệ, nhớ ngày giỗ ông, nhớ bà cụ đầu ngõ thích cháo loãng. Mỗi điều mới vào, một điều ồn ào lại ra đi.','nam:smile:bow|npc:tender:wave|linh:smile:nod','sign','NHỚ BÁC BẢO VỆ','BỎ ĐIỀU ỒN ÀO','glow'),
 ('living_room','Nhưng mẹ vẫn chưa nhớ lại tên Nam, mẹ chỉ nhớ có một cậu bé hay ngồi cạnh bếp. Nam cười, bảo vậy cũng được, con ngồi đây chờ mẹ nhớ.','me:confused:talk|nam:bittersweet:nod','food','CẬU BÉ BÊN BẾP','CON CHỜ MẸ','glow'),
 ('market','Nam ra chợ mua đúng bó rau mẹ thích, về nấu cháo loãng như mẹ từng nấu cho bà cụ. Mùi cháo bay lên, mẹ đứng ở cửa bếp nhìn rất lâu.','nam:determined:walk|me:blank:idle','basket','MÙI CHÁO LOÃNG','MẸ NHÌN LÂU','move'),
 ('living_room','Mẹ nếm một muỗng cháo, rồi buột miệng gọi: Nam, ăn cơm chưa con? Một ô nhớ của mẹ vừa trống ra, vì mẹ quên mất vụ cãi nhau của người lạ.','me:shock:talk|nam:cry:hug','food','NAM!','MẸ NHỚ LẠI','appear'),
 ('house_front','Hai mẹ con ngồi trước hiên, Nam kể mẹ nghe mười ba điều cậu chọn nhớ từ nay. Điều đầu tiên là tên mẹ, điều thứ hai là tiếng mẹ gọi.','nam:smile:talk|me:tender:nod|linh:smile:wave','sign','ĐIỀU ĐẦU TIÊN','TÊN MẸ','glow'),
 ('street_sunset','Chiều ấy Nam quên mất mật khẩu game thật, bạn bè cười cậu. Cậu cười theo, vì trong đầu còn chỗ cho những điều đáng nhớ hơn.','nam:smile:shrug|npc:grin:point|linh:smile:nod','phone','QUÊN MẬT KHẨU','CÒN CHỖ TRỐNG','shrink'),
 ('living_room','Nam hỏi bạn: nếu chỉ nhớ được mười ba điều, bạn sẽ giữ điều gì, và bỏ điều gì ra khỏi đầu? Comment nhé.','nam:smile:point|me:smile:wave','sign','13 ĐIỀU CỦA BẠN','COMMENT!','glow'),
]))
EPS.append(dict(id='106',slug='106_cuoi-them-mot-ngay',title='Cười Thật Một Lần, Được Thêm Một Ngày',
 hook='ÔNG TƯ CÒN 1 NGÀY!',rule='LUẬT: Nụ cười thật đổi được một ngày sống',
 philosophy='Niềm vui không sản xuất hàng loạt được; cười để diễn và cười vì thật lòng là hai thứ khác nhau',
 philosophyScore=8.4,pill=('😊 NGÀY CỦA ÔNG TƯ',100),
 score=[(1,0),(100,0),(50,0),(49,-1),(48,-1),(47,-1),(46,-1),(45,-1),(44,-1),(30,-14),(29,-1),(28,-1),(20,-8),(12,-8),(5,-7),(2,-3),(1,-1),(2,1),(3,1),(3,0)],
 scenes=[
 ('market','Bảng trên cổng chợ hiện số một: ông Tư chỉ còn một ngày nữa. Cả thị trấn im lặng, còn ông Tư thì cười, bảo một ngày là đủ dài rồi.','ongTu:bittersweet:smile|nam:shock:point|linh:cry:idle','sign','CÒN 1 NGÀY','ĐỦ DÀI RỒI','glow'),
 ('living_room','Mẹ cười mỗi sáng khi nấu cháo, cười khi Nam làm rơi bát, cười cả khi đau lưng. Số ngày của mẹ lúc nào cũng đầy một trăm.','me:smile:walk|nam:smile:nod','food','MẸ: 100 NGÀY','CƯỜI MỖI SÁNG','glow'),
 ('market','Ông Tư giảng luật: ở thị trấn Mười Ba, mỗi nụ cười thật lòng đổi được một ngày sống, cười giả thì không tính. Ông nói xong, số ngày của ông là năm mươi.','ongTu:blank:talk|nam:confused:think|linh:worried:idle','sign','CƯỜI THẬT +1','CƯỜI GIẢ: 0','glow'),
 ('classroom','Nam cố cười thật to trước lớp để kiếm thêm ngày cho ông Tư, nhưng bảng không nhúc nhích. Linh nói cậu đang diễn, không phải đang vui.','nam:grin:cheer|linh:worried:headshake|npc:blank:idle','sign','CƯỜI TO','KHÔNG TÍNH','shake'),
 ('street_day','Cậu thuê người kể chuyện cười, mua bóng bay, múa giữa phố cho ông Tư xem. Ông Tư cười lịch sự, số ngày vẫn tụt xuống bốn mươi tám.','nam:determined:dance|ongTu:blank:nod|linh:sad:point','balloon','48 NGÀY','CƯỜI LỊCH SỰ','float'),
 ('supermarket','Nam mua đủ thứ ngon mang đến cho ông Tư, mong ông cười một cái thật lòng. Ông cảm ơn, ăn một miếng, rồi lại nhìn ra cửa sổ.','nam:hesitant:walk|ongTu:sad:idle','basket','47 NGÀY','NHÌN RA CỬA SỔ','move'),
 ('house_front','Linh hỏi ông Tư lần cuối ông cười thật là khi nào, ông bảo từ ngày vợ ông còn sống. Bà hay giấu dép của ông, rồi cười trước cả ông.','ongTu:bittersweet:talk|linh:tender:nod|nam:blank:idle','photo','LẦN CUỐI CƯỜI THẬT','BÀ GIẤU DÉP','glow'),
 ('market','Cả chợ tổ chức lễ hội cười, ai cũng cười, bảng ngày của mọi người đều tăng. Chỉ riêng ông Tư ngồi ở góc chợ, số ngày tụt còn bốn mươi lăm.','npc:grin:cheer|ongTu:sad:idle|nam:worried:point','stall','45 NGÀY','GÓC CHỢ','spin'),
 ('street_night','Nam giận, nói luật này bất công, người buồn nhất lại là người cần ngày nhất. Linh nắm tay cậu, bảo niềm vui không ép được đâu.','nam:angry:point|linh:worried:talk','sign','44 NGÀY','KHÔNG ÉP ĐƯỢC','shake'),
 ('living_room','Mẹ kể ngày xưa ông Tư từng cười đến rơi nước mắt vì một bát cháo loãng của vợ. Mẹ nói ông không thiếu chuyện cười, ông thiếu người để cười cùng.','me:tender:talk|nam:blank:nod','food','THIẾU NGƯỜI CƯỜI CÙNG','BÁT CHÁO LOÃNG','glow'),
 ('house_front','Nam đến nhà ông Tư mỗi chiều, không mang quà, chỉ ngồi nghe ông kể chuyện cũ. Số ngày vẫn tụt, nhưng ông bắt đầu kể nhiều hơn.','nam:smile:nod|ongTu:blank:talk','chair','29 NGÀY','NGỒI NGHE KỂ','glow'),
 ('street_day','Một hôm Nam làm rơi chiếc dép xuống mương, lội xuống vớt, ướt sũng như chuột. Ông Tư nhìn, khóe miệng nhích lên, nhưng chưa thành nụ cười.','nam:embarrassed:fall|ongTu:blank:point|linh:smile:clap','footstep','28 NGÀY','ƯỚT SŨNG','fall'),
 ('market','Số ngày của ông Tư còn hai mươi, cả chợ bắt đầu lo lắng thật sự. Nam hứa sẽ làm ông cười trước khi hết ngày, dù phải làm trò gì đi nữa.','nam:determined:raise_hand|ongTu:sad:headshake|linh:worried:nod','sign','20 NGÀY','NAM HỨA','glow'),
 ('classroom','Nam tập kể chuyện cười cả tuần, kể cho lớp nghe, ai cũng cười trừ ông Tư. Ông bảo chuyện cười của cháu hay, nhưng ông nghe bằng tai, không nghe bằng lòng.','nam:grin:talk|ongTu:blank:nod|npc:smile:cheer','sign','12 NGÀY','NGHE BẰNG TAI','glow'),
 ('street_sunset','Còn năm ngày, ông Tư tự tay sửa lại chiếc ghế cũ của vợ, đặt cạnh ghế của mình. Ông nói nếu còn ít ngày, ông muốn ngồi đúng chỗ cũ.','ongTu:tender:kneel_look|nam:sad:idle','chair','5 NGÀY','GHẾ CỦA BÀ','glow'),
 ('house_front','Còn hai ngày, Nam mang đến bát cháo loãng nấu theo cách của mẹ, đặt trước mặt ông Tư. Ông nếm một muỗng, tay run run, mắt đỏ lên.','nam:hesitant:bow|ongTu:cry:idle','food','2 NGÀY','CHÁO LOÃNG','glow'),
 ('market','Ngày cuối cùng, bảng trên cổng chợ hiện số một, cả thị trấn nín thở. Ông Tư ngồi giữa chợ, chiếc ghế của bà đặt ngay bên cạnh.','ongTu:blank:idle|nam:scared:point|linh:cry:nod','sign','1 NGÀY','NÍN THỞ','glow'),
 ('market','Nam chạy đến, dép văng một chiếc, ngã sõng soài trước mặt ông Tư đúng như bà ngày xưa giấu dép. Ông Tư bật cười thật to, nước mắt chảy xuống, bảng nhảy lên hai ngày.','nam:embarrassed:fall|ongTu:grin:laugh|linh:smile:cheer','sign','2 NGÀY','CƯỜI THẬT RỒI','appear'),
 ('house_front','Chiều ấy ông Tư cười thêm lần nữa khi Linh giấu chiếc dép còn lại của Nam. Số ngày thành ba, ít thôi, nhưng là ba ngày ông tự cười mà có.','ongTu:smile:laugh|linh:grin:wave|nam:smile:shrug','chair','3 NGÀY','TỰ CƯỜI MÀ CÓ','glow'),
 ('market','Nam hỏi bạn: lần cuối bạn cười thật lòng, không diễn cho ai xem, là khi nào? Comment nhé.','nam:smile:point|ongTu:smile:nod','sign','CƯỜI THẬT LẦN CUỐI','COMMENT!','glow'),
]))
EPS.append(dict(id='107',slug='107_goi-ten',title='Được Gọi Tên Càng Nhiều, Sống Càng Lâu',
 hook='BÀ CỤ KHÔNG CÓ TÊN!',rule='LUẬT: Mỗi lần được gọi tên, thêm một ngày sống',
 philosophy='Được nhớ tên là được công nhận tồn tại; người vô hình trong xã hội thường là người giữ xã hội vận hành',
 philosophyScore=8.7,pill=('📣 LẦN BÀ ĐƯỢC GỌI TÊN',100),
 score=[(0,0),(100,0),(10,0),(10,0),(10,0),(10,0),(10,0),(11,1),(12,1),(13,1),(13,0),(20,7),(35,15),(50,15),(65,15),(80,15),(92,12),(100,8),(100,0),(100,0)],
 scenes=[
 ('street_dawn','Bà cụ quét chợ từ bốn giờ sáng, ai đi qua cũng gọi bà là bà quét rác. Bảng gọi tên của bà hiện số không, vì chưa ai gọi đúng tên bà.','npc:sad:walk|nam:blank:idle|linh:worried:point','sign','0 LẦN','BÀ QUÉT RÁC','glow'),
 ('living_room','Mẹ gọi Nam ăn cơm, gọi Linh vào nhà, gọi bà cụ đầu ngõ bằng tên thật của bà. Mẹ bảo gọi tên người ta là cách nhớ họ còn tồn tại.','me:tender:talk|nam:smile:nod|linh:smile:wave','food','GỌI ĐÚNG TÊN','NHỚ HỌ TỒN TẠI','glow'),
 ('market','Ông Tư giảng luật: ở thị trấn Mười Ba, mỗi lần được gọi đúng tên là thêm một ngày sống, đủ một trăm lần sẽ được một điều ước. Người không ai gọi tên sẽ mờ dần.','ongTu:blank:talk|nam:confused:think|linh:worried:idle','sign','100 LẦN = ƯỚC','MỜ DẦN','glow'),
 ('market','Nam được gọi tên cả ngày, ở chợ, ở trường, trên bảng thông báo, bảng của cậu đầy nhanh chóng. Cậu chưa từng nghĩ có người không được gọi tên lần nào.','nam:proud:wave|npc:smile:cheer|linh:blank:nod','stall','NAM ĐẦY BẢNG','AI KHÔNG ĐƯỢC GỌI','glow'),
 ('classroom','Trong lớp, cô giáo gọi tên từng bạn, trừ bạn ngồi cuối lớp hay nghỉ học vì đi làm thêm. Bạn ấy cúi đầu, bảng gọi tên gần như trống.','npc:sad:idle|nam:worried:point|linh:sad:nod','sign','BẠN CUỐI LỚP','BẢNG TRỐNG','glow'),
 ('supermarket','Bác bảo vệ siêu thị đứng cả ngày, ai cũng gọi bác là anh bảo vệ, không ai hỏi tên. Nam đi qua, gật đầu chào, rồi lại quên mất.','npc:blank:idle|nam:hesitant:wave','sign','ANH BẢO VỆ','KHÔNG AI HỎI TÊN','glow'),
 ('street_day','Linh hỏi Nam tên bà cụ quét chợ là gì, cậu lắc đầu, chỉ biết bà quét chợ mười năm nay. Linh nói mười năm mà không ai biết tên, buồn thật.','linh:worried:talk|nam:embarrassed:shrug','sign','10 NĂM QUÉT CHỢ','KHÔNG BIẾT TÊN','shake'),
 ('street_dawn','Sáng hôm sau Nam dậy sớm, chạy ra chợ hỏi bà cụ tên gì, bà cười bảo lâu rồi không ai hỏi. Bà tên là Sáu, bà Sáu, bảng của bà hiện số một.','nam:determined:run|npc:shock:talk|linh:smile:nod','sign','BÀ SÁU','1 LẦN','appear'),
 ('market','Nam gọi bà Sáu thật to giữa chợ, người bán hàng quay lại nhìn, có người gọi theo. Bảng của bà lên hai, bà cười đến run tay cầm chổi.','nam:grin:wave|npc:smile:wave|linh:smile:clap','stall','2 LẦN','RUN TAY CẦM CHỔI','glow'),
 ('living_room','Mẹ nấu thêm bát cháo, bảo Nam mang cho bà Sáu, nhớ gọi tên bà khi trao. Bà Sáu nhận cháo, gọi tên Nam và tên mẹ, bảng của cả nhà cùng sáng.','me:tender:talk|nam:smile:nod|npc:tender:bow','food','3 LẦN','GỌI TÊN NHAU','glow'),
 ('house_front','Ông Tư nói tên ông là Tư, nhưng vợ ông ngày xưa gọi ông là anh Tư Còm, nghe thương hơn. Từ ngày bà mất, không ai gọi ông như vậy nữa.','ongTu:bittersweet:talk|nam:blank:nod','photo','ANH TƯ CÒM','KHÔNG AI GỌI NỮA','glow'),
 ('classroom','Nam bắt đầu gọi tên bạn cuối lớp mỗi sáng, hỏi bạn hôm nay có đi làm thêm không. Bạn ấy ngẩng lên, cười lần đầu tiên trong lớp.','nam:smile:wave|npc:shock:smile|linh:smile:nod','sign','20 LẦN','CƯỜI LẦN ĐẦU','appear'),
 ('supermarket','Cậu hỏi tên bác bảo vệ siêu thị, bác tên là Hùng, bác Hùng. Từ hôm đó ai vào siêu thị cũng chào bác Hùng, bảng của bác sáng dần.','nam:smile:bow|npc:smile:wave','sign','35 LẦN','BÁC HÙNG','glow'),
 ('market','Cả chợ học gọi tên nhau: bà Sáu, bác Hùng, chị bán rau tên Mận, anh sửa xe tên Đức. Bảng gọi tên của mọi người cùng tăng, chợ nghe ấm hơn hẳn.','npc:smile:wave|nam:grin:cheer|linh:smile:clap','stall','50 LẦN','CHỢ ẤM HƠN','glow'),
 ('street_day','Bà Sáu bắt đầu khỏe hơn, quét chợ nhanh hơn, còn dạy Nam cách buộc chổi cho chặt. Bà nói được gọi tên, người ta thấy mình còn cần cho đời.','npc:smile:talk|nam:smile:nod','sign','65 LẦN','CÒN CẦN CHO ĐỜI','glow'),
 ('school_hall','Ở trường, bảng gọi tên bạn cuối lớp đầy dần, bạn ấy được mời vào đội bóng của lớp. Nam nhận ra gọi tên một người tốn chưa đến ba giây.','npc:grin:cheer|nam:smile:wave|linh:smile:nod','sign','80 LẦN','CHƯA ĐẾN 3 GIÂY','glow'),
 ('market','Bảng của bà Sáu lên chín mươi hai, cả chợ chờ ngày bà đủ một trăm để ước một điều. Bà bảo bà chẳng ước gì lớn, chỉ ước chợ sạch và mọi người nhớ tên nhau.','npc:tender:talk|nam:smile:nod|ongTu:smile:nod','sign','92 LẦN','ƯỚC CHỢ SẠCH','glow'),
 ('market','Sáng hôm ấy, một em bé chạy đến gọi bà Sáu thật to, bảng chạm một trăm. Bà Sáu khóc, ước rằng không ai trong thị trấn phải vô hình nữa.','emBe:smile:run|npc:cry:hug|nam:smile:cheer','sign','100 LẦN','KHÔNG AI VÔ HÌNH','appear'),
 ('street_sunset','Chiều xuống, ông Tư đi ngang, Linh gọi ông là anh Tư Còm như bà ngày xưa. Ông Tư đứng sững, rồi cười, mắt đỏ hoe.','linh:smile:wave|ongTu:bittersweet:smile|nam:smile:nod','sign','ANH TƯ CÒM','ÔNG CƯỜI','glow'),
 ('market','Nam hỏi bạn: có người nào quanh bạn mà bạn chưa từng gọi đúng tên họ không? Comment nhé.','nam:smile:point|linh:smile:wave|npc:smile:nod','sign','CHƯA GỌI TÊN AI','COMMENT!','glow'),
]))
EPS.append(dict(id='108',slug='108_dien-thoai-an-tuoi-tho',title='Điện Thoại Ăn Mất Tuổi Thọ',
 hook='LƯỚT 1 GIỜ, MẤT 1 NGÀY!',rule='LUẬT: Lướt điện thoại một giờ, mất một ngày sống',
 philosophy='Sự chú ý là thời gian sống thật; ta trả bằng ngày tháng cho những thứ không nhớ nổi sau năm phút',
 philosophyScore=8.6,pill=('📱 NGÀY CÒN LẠI',100),
 score=[(13,0),(100,0),(100,0),(92,-8),(84,-8),(75,-9),(66,-9),(57,-9),(48,-9),(39,-9),(100,0),(30,-9),(21,-9),(13,-8),(90,0),(13,0),(14,1),(20,6),(35,15),(35,0)],
 scenes=[
 ('bedroom','Nam nằm lướt điện thoại đến hai giờ sáng, bảng ngày còn lại tụt xuống mười ba. Cậu vẫn lướt tiếp, vì video tiếp theo trông có vẻ hay hơn.','nam:sleepy:phone|linh:worried:point','phone','13 NGÀY','VIDEO TIẾP THEO','shake'),
 ('living_room','Mẹ không có điện thoại thông minh, tối nào mẹ cũng ngồi vá áo, nghe đài, nhìn ra sân. Số ngày của mẹ lúc nào cũng đầy một trăm.','me:tender:idle|nam:blank:nod','lampGlow','MẸ: 100 NGÀY','VÁ ÁO NGHE ĐÀI','glow'),
 ('market','Ông Tư giảng luật: ở thị trấn Mười Ba, lướt điện thoại một giờ là mất một ngày sống, không ai ngoại lệ. Ai cũng cười, rồi lại cúi xuống màn hình.','ongTu:blank:talk|nam:grin:phone|linh:worried:headshake','phone','1 GIỜ = 1 NGÀY','CÚI XUỐNG MÀN HÌNH','glow'),
 ('classroom','Trong lớp, Nam lướt dưới gầm bàn suốt buổi, mất tám ngày mà không nhớ mình đã xem gì. Linh hỏi cậu vừa xem gì, cậu không trả lời được.','nam:embarrassed:phone|linh:angry:point|npc:blank:phone','phone','92 NGÀY','KHÔNG NHỚ XEM GÌ','shake'),
 ('street_day','Đi bộ về nhà, Nam vừa đi vừa lướt, suýt đâm vào cột điện, mất thêm tám ngày. Cậu ngẩng lên, trời đã tối mà cậu không hay.','nam:shock:recoil|linh:scared:point','phone','84 NGÀY','SUÝT ĐÂM CỘT ĐIỆN','shake'),
 ('supermarket','Trong siêu thị, cả nhà mỗi người một màn hình, không ai nói với ai câu nào. Bảng ngày của mọi người cùng tụt, chỉ mẹ là không.','npc:blank:phone|nam:blank:phone|me:sad:idle','phone','75 NGÀY','KHÔNG AI NÓI','glow'),
 ('living_room','Bữa cơm tối, Nam vừa ăn vừa lướt, mẹ gắp thức ăn cho cậu mà cậu không thấy. Mẹ đặt đũa xuống, bữa cơm im lặng đến lạ.','me:sad:idle|nam:blank:phone','food','66 NGÀY','BỮA CƠM IM LẶNG','glow'),
 ('school_hall','Bạn bè khoe nhau ai lướt lâu hơn, ai xem nhiều video hơn, như một cuộc thi. Nam thắng cuộc thi đó, và mất thêm chín ngày.','npc:grin:phone|nam:proud:phone|linh:sad:headshake','phone','57 NGÀY','THẮNG CUỘC THI','spin'),
 ('street_night','Đêm đó Nam lướt đến sáng, mắt đỏ, đầu đau, bảng còn bốn mươi tám ngày. Cậu tự hỏi mình đã đổi gần nửa đời lấy cái gì.','nam:sleepy:phone|linh:worried:nod','phone','48 NGÀY','ĐỔI LẤY CÁI GÌ','shake'),
 ('market','Ra chợ, Nam vừa đi vừa lướt, không nghe bà Sáu gọi tên mình ba lần. Bà Sáu buồn, còn bảng của cậu tụt xuống ba mươi chín.','npc:sad:wave|nam:blank:phone|linh:angry:point','stall','39 NGÀY','KHÔNG NGHE GỌI TÊN','glow'),
 ('house_front','Ông Tư không dùng điện thoại, chiều nào cũng ngồi trước hiên nhìn người qua lại. Ông bảo ông giàu thời gian, vì ông không bán nó cho ai.','ongTu:bittersweet:talk|nam:blank:nod','chair','ÔNG TƯ: 100','GIÀU THỜI GIAN','glow'),
 ('bedroom','Nam hứa sẽ bỏ điện thoại một ngày, nhưng mới mười phút đã cầm lên kiểm tra. Bảng tụt xuống ba mươi, cậu thấy tay mình tự động như cái máy.','nam:hesitant:phone|linh:worried:headshake','phone','30 NGÀY','TAY TỰ ĐỘNG','shake'),
 ('classroom','Linh rủ Nam chơi bóng sau giờ học, cậu bảo bận, rồi ngồi lướt một mình trong lớp trống. Ngoài sân tiếng cười vang lên, bảng của cậu còn hai mươi mốt.','linh:sad:turn|nam:blank:phone','phone','21 NGÀY','LƯỚT MỘT MÌNH','glow'),
 ('living_room','Mẹ ốm, nằm trên giường gọi Nam lấy nước, cậu đang đeo tai nghe lướt video nên không nghe. Khi cậu quay lại, mẹ đã tự dậy lấy nước, tay run run.','me:sleepy:walk|nam:shock:recoil','cup','13 NGÀY','MẸ TỰ LẤY NƯỚC','shake'),
 ('street_day','Ông Tư nói số ngày mất đi không lấy lại được, nhưng số ngày còn lại thì sống cho đáng. Ông chỉ cho Nam cách nhìn trời mà không cần màn hình.','ongTu:tender:point|nam:blank:nod','sign','SỐNG CHO ĐÁNG','NHÌN TRỜI','glow'),
 ('living_room','Nam đặt điện thoại vào hộp, khóa lại, đưa chìa khóa cho mẹ giữ một ngày. Tay cậu trống trơn, lần đầu tiên sau nhiều tháng.','nam:determined:bow|me:smile:nod|linh:smile:clap','box','KHÓA ĐIỆN THOẠI','TAY TRỐNG TRƠN','open'),
 ('market','Ngày không điện thoại đầu tiên, Nam nghe rõ tiếng chợ, gọi tên bà Sáu, xách giỏ giúp mẹ. Bảng ngày nhích lên mười bốn, lần đầu tiên tăng.','nam:smile:walk|me:smile:walk|npc:smile:wave','basket','14 NGÀY','NGHE RÕ TIẾNG CHỢ','move'),
 ('street_sunset','Chiều ấy Nam chơi bóng với Linh đến tối, cười đến đau bụng, không chụp một tấm hình nào. Bảng lên hai mươi, cậu thấy ngày hôm nay dài hơn mọi ngày.','nam:grin:cheer|linh:grin:clap','balloon','20 NGÀY','NGÀY DÀI HƠN','float'),
 ('living_room','Một tuần sau, bảng của Nam lên ba mươi lăm, mẹ cười bảo con trai mẹ trở lại rồi. Điện thoại vẫn trong hộp, thỉnh thoảng cậu mới mở ra xem.','me:smile:hug|nam:smile:nod|linh:smile:wave','box','35 NGÀY','CON TRAI TRỞ LẠI','open'),
 ('market','Nam hỏi bạn: hôm nay bạn đã đổi bao nhiêu ngày sống lấy màn hình rồi? Comment nhé.','nam:smile:point|linh:smile:nod','phone','ĐỔI BAO NHIÊU NGÀY','COMMENT!','glow'),
]))
EPS.append(dict(id='109',slug='109_xin-loi-nang-mot-kilo',title='Mỗi Lời Xin Lỗi Nặng Một Kilo',
 hook='NAM GÁNH 99 KILO!',rule='LUẬT: Chưa xin lỗi, vai nặng thêm một kilo mỗi ngày',
 philosophy='Lời xin lỗi bị trì hoãn không biến mất, nó tích lại thành gánh nặng mang theo khắp nơi',
 philosophyScore=8.5,pill=('⚖️ KILO TRÊN VAI',100),
 score=[(99,0),(0,0),(10,0),(15,5),(22,7),(30,8),(38,8),(47,9),(55,8),(64,9),(0,0),(72,8),(80,8),(88,8),(95,7),(99,4),(80,-19),(45,-35),(13,-32),(13,0)],
 scenes=[
 ('street_day','Nam đi lom khom giữa phố, vai gánh chín mươi chín kilo vô hình, chân run như sắp ngã. Linh đi cạnh, hỏi cậu định gánh đến bao giờ nữa.','nam:sleepy:walk|linh:worried:talk|ongTu:blank:nod','box','99 KILO','GÁNH ĐẾN BAO GIỜ','shake'),
 ('living_room','Mẹ xin lỗi bà cụ đầu ngõ ngay khi lỡ lời, nhẹ nhàng như không có chuyện gì. Vai mẹ chẳng bao giờ nặng, mẹ đi thẳng lưng suốt ngày.','me:tender:bow|nam:blank:idle','food','MẸ: 0 KILO','ĐI THẲNG LƯNG','glow'),
 ('market','Ông Tư giảng luật: ở thị trấn Mười Ba, mỗi lời xin lỗi chưa nói sẽ nặng thêm một kilo mỗi ngày trên vai. Xin lỗi thật lòng thì gánh nặng tan ngay.','ongTu:blank:talk|nam:confused:think|linh:worried:idle','sign','CHƯA XIN LỖI +1KG','XIN LỖI THẬT: TAN','glow'),
 ('classroom','Nam làm vỡ kính của bạn, không xin lỗi, vai nặng mười lăm kilo. Cậu bảo để mai nói cũng được, mai rồi lại mai.','nam:embarrassed:back_away|npc:sad:point|linh:worried:headshake','mirror','15 KILO','ĐỂ MAI NÓI','shake'),
 ('street_day','Cậu lỡ hẹn với Linh, không xin lỗi, lại nói dối là bận. Vai nặng hai mươi hai kilo, cậu đi chậm dần mà không hiểu vì sao.','nam:hesitant:walk|linh:sad:turn','footstep','22 KILO','ĐI CHẬM DẦN','move'),
 ('supermarket','Trong siêu thị Nam va vào bà cụ, làm rơi túi rau, rồi bỏ đi không nói một câu. Vai nặng ba mươi kilo, bà cụ nhìn theo, không giận, chỉ buồn.','nam:embarrassed:run|npc:sad:idle','basket','30 KILO','BỎ ĐI KHÔNG NÓI','fall'),
 ('living_room','Nam cãi mẹ, đóng sầm cửa, cả đêm không xin lỗi. Sáng hôm sau vai nặng ba mươi tám kilo, cậu không nhấc nổi cặp sách.','me:sad:idle|nam:sleepy:walk','door','38 KILO','KHÔNG NHẤC NỔI CẶP','shake'),
 ('school_hall','Bạn bè bắt đầu tránh Nam, vì cậu nặng nề, hay cáu, không ai muốn đi cạnh. Vai cậu nặng bốn mươi bảy kilo, hành lang dài như không có cuối.','npc:blank:back_away|nam:sad:walk|linh:worried:nod','sign','47 KILO','BẠN BÈ TRÁNH','move'),
 ('market','Nam làm rơi thùng hàng của ông bán hàng, lại đổ lỗi cho người khác. Vai nặng năm mươi lăm kilo, cậu ngồi bệt xuống giữa chợ, thở không ra hơi.','nam:sleepy:fall|npc:angry:point|ongTu:worried:nod','box','55 KILO','NGỒI BỆT GIỮA CHỢ','fall'),
 ('street_night','Đêm đó Nam nằm mơ thấy mình gánh một ngọn núi, tỉnh dậy vai nặng sáu mươi bốn kilo. Cậu bắt đầu sợ ngày mai.','nam:scared:freeze|linh:worried:idle','sign','64 KILO','GÁNH NGỌN NÚI','shake'),
 ('house_front','Ông Tư vai nhẹ tênh, ông nói ông xin lỗi ngay trong ngày, không để qua đêm. Ông bảo lời xin lỗi để lâu sẽ cứng lại như đá.','ongTu:bittersweet:talk|nam:blank:nod','chair','ÔNG TƯ: 0 KILO','CỨNG LẠI NHƯ ĐÁ','glow'),
 ('classroom','Nam thử xin lỗi bạn bị vỡ kính, nhưng nói qua loa cho xong, vai không nhẹ đi chút nào. Linh bảo xin lỗi mà không thật lòng thì đá vẫn là đá.','nam:hesitant:bow|npc:blank:headshake|linh:worried:talk','mirror','72 KILO','XIN LỖI QUA LOA','shake'),
 ('street_day','Vai nặng tám mươi kilo, Nam không chạy nổi nữa, bạn bè đá bóng mà cậu chỉ ngồi nhìn. Cậu nhớ mình từng nhẹ nhàng thế nào.','nam:sad:idle|npc:grin:cheer|linh:sad:nod','balloon','80 KILO','CHỈ NGỒI NHÌN','float'),
 ('market','Bà cụ ở siêu thị đi ngang, Nam muốn gọi lại xin lỗi nhưng miệng cứng đờ. Vai nặng tám mươi tám kilo, cơ hội trôi qua ngay trước mắt.','npc:blank:walk|nam:hesitant:point|linh:worried:headshake','basket','88 KILO','MIỆNG CỨNG ĐỜ','move'),
 ('living_room','Mẹ đặt tay lên vai Nam, nói mẹ biết con đang gánh nhiều thứ, mẹ không giận đâu. Nam khóc, vai nặng chín mươi lăm kilo, gần như không đứng nổi.','me:tender:talk|nam:cry:bow','sign','95 KILO','MẸ KHÔNG GIẬN','shake'),
 ('street_day','Sáng hôm sau vai Nam nặng chín mươi chín kilo, đúng như cảnh đầu tiên bạn đã thấy. Linh hỏi cậu định gánh đến bao giờ, lần này cậu không trả lời được.','nam:sleepy:walk|linh:worried:talk|ongTu:blank:nod','box','99 KILO','KHÔNG TRẢ LỜI ĐƯỢC','shake'),
 ('living_room','Nam quỳ xuống trước mẹ, xin lỗi thật lòng vì đã cãi mẹ, đóng sầm cửa. Vai nhẹ đi mười chín kilo ngay lập tức, cậu thở phào như trút được đá.','nam:cry:bow|me:tender:hug','sign','80 KILO','TRÚT ĐƯỢC ĐÁ','shrink'),
 ('market','Cậu chạy ra chợ xin lỗi bà cụ, xin lỗi ông bán hàng, xin lỗi từng người một. Mỗi lời xin lỗi thật lòng, vai nhẹ đi một tảng lớn.','nam:determined:run|npc:tender:nod|linh:smile:clap','stall','45 KILO','XIN LỖI TỪNG NGƯỜI','move'),
 ('classroom','Cuối cùng Nam xin lỗi bạn bị vỡ kính, đền bằng tiền tiết kiệm của mình. Vai còn mười ba kilo, cậu nhảy lên được, cười như trẻ con.','nam:smile:jump|npc:smile:hug|linh:smile:cheer','mirror','13 KILO','NHẢY LÊN ĐƯỢC','appear'),
 ('street_sunset','Nam hỏi bạn: trên vai bạn đang gánh bao nhiêu kilo lời xin lỗi chưa nói? Comment nhé.','nam:smile:point|linh:smile:nod','sign','BẠN GÁNH BAO NHIÊU','COMMENT!','glow'),
]))
EPS.append(dict(id='110',slug='110_buoc-chan-thu-13',title='Bước Chân Thứ 13 Đưa Bạn Về Quá Khứ',
 hook='NAM QUAY VỀ 10 NĂM TRƯỚC!',rule='LUẬT: Bước chân thứ 13 trên phố cũ đưa bạn về quá khứ',
 philosophy='Ta muốn sửa quá khứ để khỏi đau, nhưng điều làm ta thành người hôm nay chính là vết đau đó',
 philosophyScore=8.8,pill=None,score=None,
 scenes=[
 ('street_sunset','Nam đếm bước chân trên phố cũ, đến bước thứ mười ba thì trời đất quay cuồng. Cậu mở mắt ra, thấy mình đứng trước căn nhà mười năm trước.','nam:shock:recoil|linh:scared:point','footstep','BƯỚC THỨ 13','10 NĂM TRƯỚC','spin'),
 ('living_room','Mẹ của mười năm trước trẻ hơn, tóc đen, đang nấu cháo và hát khẽ. Nam đứng ở cửa, không dám gọi, sợ mẹ biến mất.','me:smile:walk|nam:cry:idle','food','MẸ 10 NĂM TRƯỚC','KHÔNG DÁM GỌI','glow'),
 ('market','Ông Tư giảng luật: phố cũ ở thị trấn Mười Ba có một đoạn đường lạ, bước chân thứ mười ba sẽ đưa người ta về quá khứ. Nhưng ở lại quá lâu thì hiện tại sẽ quên bạn.','ongTu:blank:talk|nam:confused:think|linh:worried:idle','sign','BƯỚC 13 VỀ QUÁ KHỨ','HIỆN TẠI QUÊN BẠN','glow'),
 ('street_day','Nam thử đi lại đoạn phố đó, đếm từng bước một, tim đập thình thịch. Đến bước mười ba, tiếng chợ bỗng xa dần, mùi cháo của mẹ bay tới.','nam:determined:walk|linh:worried:walk','footstep','ĐẾM TỪNG BƯỚC','MÙI CHÁO CỦA MẸ','move'),
 ('house_front','Cậu thấy mình hồi bảy tuổi, đang khóc vì làm vỡ chiếc bình của mẹ. Mẹ ngày đó giận lắm, và Nam nhớ mình đã giận mẹ suốt nhiều năm vì chuyện này.','emBe:cry:bow|me:angry:point|nam:sad:idle','cup','7 TUỔI','VỠ CHIẾC BÌNH','shake'),
 ('living_room','Nam muốn chạy vào nói với mẹ ngày đó rằng đừng giận, thằng bé không cố ý. Nhưng chân cậu như dính xuống đất, quá khứ không cho người lạ chạm vào.','nam:hesitant:back_away|me:angry:talk|emBe:cry:idle','door','MUỐN CHẠY VÀO','KHÔNG CHẠM ĐƯỢC','shake'),
 ('street_sunset','Cậu thấy bố của Linh ngày còn khỏe, đang sửa xe đạp cho con gái, cười rất tươi. Linh của hiện tại đứng cạnh Nam, nước mắt chảy dài.','npc:smile:kneel_look|linh:cry:idle|nam:sad:nod','bike','BỐ CỦA LINH','CƯỜI RẤT TƯƠI','glow'),
 ('market','Nam thấy ông Tư ngày trẻ, đang hứa với vợ sẽ về ăn cơm đúng giờ. Bà cười, giấu chiếc dép của ông, cả hai cười như trẻ con.','ongTu:grin:laugh|npc:smile:wave|nam:smile:nod','stall','ÔNG TƯ NGÀY TRẺ','BÀ GIẤU DÉP','glow'),
 ('classroom','Cậu thấy mình ngày đầu đi học, khóc đòi về, cô giáo dỗ mãi mới nín. Nam cười, hóa ra mình từng nhát đến vậy.','emBe:cry:idle|npc:tender:talk|nam:smile:nod','book','NGÀY ĐẦU ĐI HỌC','KHÓC ĐÒI VỀ','open'),
 ('street_night','Ở lại quá khứ càng lâu, hiện tại càng mờ, Nam bắt đầu quên số nhà của mình. Linh nắm chặt tay cậu, bảo phải về thôi, mẹ đang chờ.','linh:scared:talk|nam:confused:turn','sign','QUÊN SỐ NHÀ','MẸ ĐANG CHỜ','vanish'),
 ('living_room','Nam thấy mẹ của mười năm trước ngồi khóc một mình sau khi giận con, rồi lặng lẽ dán lại chiếc bình vỡ. Mẹ đã tha thứ từ lâu, chỉ có Nam là giữ mãi.','me:cry:kneel_look|nam:shock:idle','cup','MẸ DÁN LẠI BÌNH','MẸ THA THỨ RỒI','glow'),
 ('house_front','Cậu muốn ở lại thêm một chút để nhìn mẹ trẻ lâu hơn, nhưng tay Linh đang lạnh dần. Hiện tại đang quên cả hai đứa.','nam:hesitant:point|linh:scared:back_away','door','Ở LẠI THÊM CHÚT','HIỆN TẠI QUÊN','shake'),
 ('street_day','Nam đếm bước chân ngược lại, mười ba bước để trở về, mỗi bước là một kỷ niệm rơi xuống. Cậu khóc mà vẫn bước, không quay đầu lại.','nam:cry:walk|linh:determined:walk','footstep','13 BƯỚC TRỞ VỀ','KHÔNG QUAY ĐẦU','move'),
 ('market','Về đến hiện tại, chợ vẫn đông, bà Sáu vẫn quét chợ, ông Tư vẫn ngồi góc chợ. Mọi thứ y nguyên, chỉ có Nam là khác.','npc:smile:wave|ongTu:smile:nod|nam:bittersweet:smile','stall','CHỢ VẪN ĐÔNG','NAM ĐÃ KHÁC','glow'),
 ('living_room','Mẹ của hiện tại tóc đã bạc, đang nấu cháo, hỏi Nam đi đâu về mà mắt đỏ vậy. Nam ôm mẹ thật chặt, không nói gì.','me:confused:talk|nam:cry:hug','food','MẮT ĐỎ VẬY','ÔM MẸ THẬT CHẶT','glow'),
 ('house_front','Nam lấy chiếc bình nứt trong tủ ra, vết dán của mẹ mười năm trước vẫn còn nguyên. Cậu đặt nó lên bàn, không giấu đi nữa.','nam:tender:kneel_look|me:smile:nod','cup','VẾT DÁN 10 NĂM','KHÔNG GIẤU NỮA','appear'),
 ('street_sunset','Linh hỏi Nam có muốn quay lại quá khứ nữa không, cậu lắc đầu. Cậu bảo quá khứ đẹp, nhưng mẹ của hôm nay mới là người cần cậu.','linh:worried:talk|nam:smile:headshake','sign','KHÔNG QUAY LẠI','MẸ HÔM NAY','glow'),
 ('market','Ông Tư nói ai cũng muốn sửa quá khứ, nhưng sửa xong thì mình không còn là mình nữa. Ông cười, bảo vết nứt trên bình cũng là một phần của chiếc bình.','ongTu:bittersweet:talk|nam:blank:nod|linh:smile:nod','cup','VẾT NỨT','MỘT PHẦN CỦA BÌNH','glow'),
 ('living_room','Tối đó cả nhà ăn cháo, chiếc bình nứt đựng hoa đặt giữa bàn, ai cũng nhìn thấy. Mẹ cười, bảo bình nứt mà vẫn đựng được hoa là giỏi rồi.','me:smile:talk|nam:smile:nod|linh:smile:clap','food','BÌNH NỨT ĐỰNG HOA','GIỎI RỒI','glow'),
 ('street_sunset','Nam hỏi bạn: nếu bước chân thứ mười ba đưa bạn về quá khứ, bạn sẽ sửa điều gì, hay chỉ đứng nhìn? Comment nhé.','nam:smile:point|linh:smile:wave','footstep','SỬA HAY ĐỨNG NHÌN','COMMENT!','glow'),
]))

# ---- builder: staging doi dien, actions nghia den, sfx=[] ----
LAYOUTS=[ # (x,z,ry) doi dien 3/4, lech z
 [(-2.3,-1.55,0.55),(-0.85,-1.95,-0.55),(0.45,-2.35,-0.35)],
 [(-0.85,-1.9,-0.55),(-2.35,-1.5,0.6),(0.4,-2.4,-0.3)],
 [(-2.0,-2.1,0.45),(-0.6,-1.45,-0.65),(0.7,-2.2,-0.4)],
 [(-1.5,-1.45,0.35),(-2.7,-2.0,0.7),(-0.2,-2.45,-0.45)],
 [(-2.6,-1.8,0.65),(-1.1,-1.4,-0.5),(0.3,-2.1,-0.35)],
 [(-1.1,-2.3,0.3),(-2.5,-1.6,0.6),(0.2,-1.7,-0.6)],
]
DETAIL={'market':['marketExtras','priceTags','foreground'],'street_day':['streetExtras','plants','foreground'],
 'street_night':['streetExtras','lampGlow'],'street_sunset':['streetExtras','plants','foreground'],
 'street_dawn':['streetExtras','plants'],'living_room':['rug','frames','lampGlow','books','plants','dust'],
 'bedroom':['rug','lampGlow','books','dust'],'classroom':['classroomExtras','books','plants'],
 'school_hall':['frames','plants'],'supermarket':['carts','priceTags','plants'],
 'house_front':['plants','frames'],'bus_stop':['busExtras','plants'],'forest':['forestExtras','plants'],
 'clock_tower':['towerExtras','streetExtras']}
CROWD={'market':6,'street_day':4,'street_sunset':4,'street_dawn':2,'supermarket':4,'classroom':5,'school_hall':4,'street_night':0}
EXPR2={'grin':'smile','smile':'bittersweet','worried':'sad','sad':'bittersweet','scared':'worried',
 'determined':'smile','blank':'worried','confused':'worried','hesitant':'sad','angry':'sad',
 'cry':'sad','shock':'worried','tender':'smile','sleepy':'sad','embarrassed':'sad','proud':'smile','bittersweet':'smile'}
def build(ep):
    scenes=[]
    for i,(env,narr,chars,kind,before,after,effect) in enumerate(ep['scenes']):
        lay=LAYOUTS[i%len(LAYOUTS)]
        cs=[]
        parts=[p.split(':') for p in chars.split('|')]
        for j,(who,expr,act) in enumerate(parts):
            x,z,ry=lay[j]
            partner=parts[1-j][0] if len(parts)>1 and j<2 else parts[0][0]
            acts=[]
            if act in ('walk','run'):
                acts=[{'action':act,'at':0.02,'span':0.45,'toX':round(x+ (0.9 if x<-1.6 else -0.7),2),'toZ':round(z+0.25,2),'endRy':ry},
                      {'action':'talk' if j==0 else 'nod','at':0.52,'span':0.42,'talk':j==0}]
            elif act=='idle':
                acts=[{'action':'idle','at':0.02,'span':0.45},{'action':'nod','at':0.55,'span':0.4}]
            else:
                acts=[{'action':'idle','at':0.02,'span':0.3},{'action':act,'at':0.34,'span':0.55}]
            c={'who':who,'x':x,'z':z,'ry':ry,'expr':expr,'action':act,'at':0.2,'span':0.55,
               'actions':acts,'lookAtWho':partner if j<2 else 'event',
               'exprAt':0.62,'expr2':EXPR2.get(expr,'smile')}
            if who=='emBe': c['scale']=0.62
            if who=='npc': c['job']=['vendor','guard','teacher','student','farmer'][i%5]
            cs.append(c)
        # subtitles: tach 2 cau
        txt=narr.replace('“','').replace('”','')
        cut=txt.find('. ')
        if cut>0: subs=[{'at':0.0,'text':txt[:cut+1]},{'at':0.52,'text':txt[cut+2:]}]
        else: subs=[{'at':0.0,'text':txt}]
        crowd=CROWD.get(env,0)
        props={'crowd':crowd}
        if crowd: props.update({'crowdZ':[-4.5,-3.9],'crowdY':0.18,'crowdX':[-5.5,5.5],'crowdSeed':int(ep['id'])*10+i,'crowdEdge':True})
        sc={'id':f's{i+1:02d}','env':env,'narration':narr,'subtitle':subs[0]['text'],'chars':cs,
            'autoShots':False,'shotLen':1.6,'pad':0.6,'sfx':[],
            'event':{'kind':kind,'label':'','before':before,'after':after,'effect':effect,
                     'x':0.85,'z':-2.3,'scale':0.55,'y':0.75,'signX':-2.7,'signDy':-0.35,'signAt':0.52,'signScale':1.05},
            'handheld':False,'detail':DETAIL.get(env,['plants']),'detailSeed':int(ep['id'])*100+i,
            'subtitles':subs,
            'shots':[{'preset':'medium','target':0,'at_frac':0,'dur_frac':0.55},
                     {'preset':'close_prop','target':0,'at_frac':0.55,'dur_frac':0.45}],
            'eventFocus':[0.85,2.2,-2.3],'props':props}
        if i==2: sc['ruleCard']=ep['rule']
        if crowd and i%3==0: sc['crowdReact']={'kind':'clap' if i%2==0 else 'turn','at':0.3}
        if ep['pill'] and ep['score']:
            total,delta=ep['score'][i]
            sc['score']={'label':ep['pill'][0],'max':ep['pill'][1],'total':total,
                         'from':total-delta,'delta':delta,'at':0.52}
        scenes.append(sc)
    return {'id':ep['id'],'slug':ep['slug'],'title':ep['title'],'hook':ep['hook'],'rule':ep['rule'],
            'philosophy':ep['philosophy'],'philosophyScore':ep['philosophyScore'],'scenes':scenes}
if __name__=='__main__':
    for ep in EPS:
        d=build(ep)
        assert len(d['scenes'])==20, ep['id']
        words=sum(len(s['narration'].split()) for s in d['scenes'])
        json.dump(d,open(os.path.join(ROOT,'episodes',ep['id']+'.json'),'w'),ensure_ascii=False,indent=1)
        print(ep['id'],ep['title'],'words',words,'pill',ep['pill'])
