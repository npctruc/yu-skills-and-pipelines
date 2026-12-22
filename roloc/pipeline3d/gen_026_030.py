#!/usr/bin/env python3
"""Generate episodes 026-030 (v2 schema: autoShots, props, npc jobs)."""
import json, os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "episodes")
POS = [(-1.15, -1.7, 0.3), (1.2, -1.9, -0.3), (0.0, -3.6, 0.0)]

def char(spec, i):
    parts = spec.split(":")
    who, expr, action = parts[0], parts[1], parts[2]
    x, z, ry = POS[i]
    c = {"who": who, "x": x, "z": z, "ry": ry, "expr": expr, "action": action}
    if who == "npc":
        c["job"] = parts[3]
    if action in ("point", "wave", "knock"):
        c.update(at=0.25, span=0.5)
    elif action == "walk":
        c["x"] = -2.75 if i == 0 else 2.9
        c.update(toX=x, at=0.05, span=0.7, endRy=ry)
    elif action == "turn":
        c.update(toRy=2.6, at=0.35, span=0.45)
    elif action == "appear":
        c["at"] = 0.45
    elif action == "vanish":
        c["at"] = 0.6
    elif action == "back_away":
        c.update(at=0.3, span=0.5)
    elif action == "freeze":
        c.update(at=0.3, span=0.4)
    elif action == "tremble":
        c.update(at=0.2, span=0.6)
    return c

def board(text, values, x=2.3, z=-2.2):
    return {"priceBoard": text, "priceX": x, "priceZ": z,
            "propFocus": [x, 1.75, z],
            "signValues": [{"at_frac": f, "text": t} for f, t in values]}

# scene = (env, narration, subtitle, [chars], sfx, extra)
EPS = []

EPS.append(dict(
 id="026", slug="026_hua-la-khong-the-pha", title="Hứa là không thể phá",
 hook="NAM HỨA KHÔNG RỜI PHÒNG, CHÂN CẬU KHÔNG NHÚC NHÍCH NỔI.",
 rule="LUẬT: LỜI HỨA KHÔNG THỂ PHÁ",
 scenes=[
  ("bedroom","Nam hứa không rời phòng cả tối, rồi chân cậu dính chặt xuống sàn, không nhúc nhích nổi một bước nào.",
   "Nam hứa không rời phòng, chân dính chặt xuống sàn!",["nam:shock:freeze"],"sting",{"shake":0.02,"shakeAt":0.6}),
  ("bedroom","Mẹ gọi xuống ăn cơm, Nam gào lên: Mẹ ơi con hứa không rời phòng, cứu con với mẹ ơi!",
   "Mẹ ơi, con hứa không rời phòng, cứu con!",["nam:cry:wave","me:shock:idle"],"knock",{}),
  ("living_room","Ông Tư bảo lời hứa chỉ hết khi đúng thời gian đã nói, nên hứa gì cũng phải nói rõ hạn.",
   "Lời hứa chỉ hết đúng thời gian đã nói!",["ongTu:smile:point","nam:sad:idle"],"ding",{}),
  ("classroom","Nam hứa học hết mười trang trước bữa tối, tay cậu tự lật sách, mắt không rời nổi một dòng chữ.",
   "Nam hứa học mười trang, tay tự lật sách!",["nam:grin:point","linh:smile:idle"],"whoosh",{}),
  ("bedroom","Sáng hôm sau, lời hứa dậy lúc năm giờ kéo Nam bật dậy, dù mắt cậu còn nhắm tịt vì buồn ngủ.",
   "Hứa dậy năm giờ, Nam bật dậy luôn!",["nam:blank:freeze"],"ding",{}),
  ("supermarket","Vào siêu thị, Nam hứa không ăn vặt một tuần, tay vừa chạm gói kẹo đã tự rụt lại ngay.",
   "Hứa không ăn vặt, tay tự rụt lại!",["nam:scared:back_away","linh:laugh:idle"],"whoosh",
   {"props":board("KẸO 5.000đ",[(0,"KẸO 5.000đ"),(0.5,"KHÔNG ĂN VẶT"),(0.85,"1 TUẦN!")])}),
  ("street_day","Ngoài phố, ai cũng dùng lời hứa để tập thể dục, bỏ thuốc, và giữ đúng giờ hẹn với nhau mỗi ngày.",
   "Ai cũng dùng lời hứa để giữ kỷ luật!",["nam:smile:walk","linh:smile:walk"],"birds",{"props":{"crowd":8}}),
  ("school_hall","Chiều đó Nam lỡ hẹn, Linh giận tím mặt: Cậu hứa rồi mà, sao lúc nào cậu cũng quên tớ vậy?",
   "Cậu hứa rồi mà, sao cứ quên tớ?",["linh:angry:point","nam:sad:idle"],"sting",{}),
  ("school_hall","Linh hét lên: Tớ hứa không bao giờ cần cậu nữa, không bao giờ gọi cậu nữa, nhớ cho kỹ đấy!",
   "Tớ hứa không bao giờ cần cậu nữa!",["linh:angry:point","nam:shock:back_away"],"sting",{"shake":0.02,"shakeAt":0.5}),
  ("street_night","Đêm đó Linh đi lạc trong mưa, điện thoại hết pin, cô muốn gọi Nam mà miệng không mở ra nổi.",
   "Linh lạc trong mưa, không gọi Nam được!",["linh:scared:tremble"],"heartbeat",{"props":{"weather":"rain"}}),
  ("forest","Linh chạy vào rừng tránh mưa, trượt chân ngã xuống hố sâu, hét mãi mà chẳng ai nghe thấy tiếng cô.",
   "Linh ngã xuống hố sâu trong rừng!",["linh:cry:tremble"],"whoosh",{"props":{"dusk":True,"weather":"fog"}}),
  ("bedroom","Cùng lúc đó, Nam đang ngủ bỗng bật dậy, tim đập thình thịch như có ai đang gọi tên mình vậy.",
   "Nam bật dậy, tim đập thình thịch!",["nam:shock:freeze"],"heartbeat",{}),
  ("street_night","Chân Nam tự bước ra khỏi nhà, chạy xuyên màn mưa, như có sợi dây vô hình kéo cậu đi vậy.",
   "Chân Nam tự chạy xuyên màn mưa!",["nam:scared:walk"],"whoosh",{"props":{"weather":"rain"}}),
  ("forest","Nam tìm thấy Linh dưới hố, Linh khóc: Sao cậu biết tớ ở đây, tớ đâu có gọi cậu đâu?",
   "Sao cậu biết tớ ở đây?",["nam:smile:point","linh:cry:idle"],"ding",{"props":{"dusk":True,"weather":"fog"}}),
  ("forest","Nam gãi đầu: Tớ mơ thấy một Linh khác, và tớ đã hứa dù vũ trụ nào cũng tìm thấy cậu.",
   "Dù vũ trụ nào tớ cũng tìm thấy cậu!",["nam:sad:idle","linh:shock:idle"],"whisper",{"props":{"dusk":True}}),
  ("clock_tower","Ông Tư bảo lời hứa đó từ vũ trụ khác vẫn còn hiệu lực, nên hai đứa luôn gặp lại nhau mãi.",
   "Lời hứa từ vũ trụ khác vẫn còn hiệu lực!",["ongTu:smile:point","linh:shock:idle"],"ding",
   {"props":{"sunset":True,"time":"18:00","crowd":5,"signValues":[{"at_frac":0,"text":"18:00"},{"at_frac":0.6,"text":"MÃI MÃI"}]}}),
  ("street_sunset","Linh cúi đầu: Tớ xin lỗi, tớ không nên hứa lúc đang giận, suýt nữa thì tớ gặp nguy hiểm rồi.",
   "Tớ xin lỗi, không nên hứa lúc giận!",["linh:sad:idle","nam:smile:idle"],"birds",{"props":{"crowd":4}}),
  ("house_front","Nam cười: Vậy hứa lại đi, hứa là lúc giận cũng phải nói thật lòng mình muốn gì, được không?",
   "Hứa lúc giận cũng nói thật lòng nhé?",["nam:smile:wave","linh:smile:idle"],"birds",{"props":{"noNumber":True}}),
  ("street_dawn","Sáng hôm sau Linh vừa cầm điện thoại lên, Nam đã đứng trước cổng nhà cô, tay cầm hai ổ bánh mì.",
   "Nam đến trước cả khi Linh kịp gọi!",["linh:shock:phone","nam:grin:appear"],"ding",{}),
  ("house_front","Linh cười: Cậu đến trước cả khi tớ kịp gọi luôn. Còn bạn, bạn dám hứa điều gì nhất nào?",
   "Còn bạn, bạn dám hứa điều gì nhất?",["linh:laugh:wave","nam:love:wave"],"birds",{"props":{"noNumber":True}}),
 ]))

EPS.append(dict(
 id="027", slug="027_muon-tuoi", title="Mượn tuổi",
 hook="LINH BỖNG MƯỜI TUỔI, NAM GIÀ NHƯ ÔNG CỤ BẢY MƯƠI.",
 rule="LUẬT: CHẠM TAY, MƯỢN TUỔI MỘT NGÀY",
 scenes=[
  ("market","Linh bỗng nhỏ lại thành mười tuổi, còn Nam già như ông cụ, râu dài chạm đất, lưng còng hẳn xuống.",
   "Linh mười tuổi, Nam già như ông cụ!",["linh:shock:idle","nam:shock:idle"],"sting",
   {"props":{**board("MƯỢN TUỔI",[(0,"10 TUỔI"),(0.5,"70 TUỔI"),(0.85,"1 NGÀY")]),"crowd":8}}),
  ("market","Ông Tư bảo ở đây chạm tay nói số tuổi là đổi tuổi một ngày, hết ngày tự trả lại như cũ.",
   "Chạm tay nói số tuổi là đổi tuổi một ngày!",["ongTu:smile:point","nam:sad:idle"],"ding",{"props":{"crowd":6}}),
  ("street_day","Nam cười khà khà: Tớ chỉ mượn có năm mươi năm thôi mà, sao cậu nhìn tớ ghê vậy Linh?",
   "Tớ chỉ mượn có năm mươi năm thôi mà!",["nam:laugh:wave","linh:angry:idle"],"whoosh",{}),
  ("supermarket","Nam già được vào khu trò chơi cấm trẻ em, còn Linh nhỏ xíu bị bảo vệ chặn ngay ở cửa.",
   "Nam già vào được, Linh nhỏ bị chặn!",["nam:smug:walk","npc:blank:point:guard"],"ding",{}),
  ("street_day","Nhưng Linh nhỏ lại chui vừa khe cổng, cứu được chú mèo mắc kẹt mà người lớn chẳng ai vào nổi.",
   "Linh nhỏ chui khe cổng cứu mèo!",["linh:smile:walk","nam:shock:idle"],"whoosh",{}),
  ("classroom","Ở lớp, Nam bỗng nhớ chuyện năm bảy mươi tuổi: một căn nhà nhỏ, và ai đó tóc hồng chờ mình.",
   "Nam nhớ chuyện năm bảy mươi tuổi!",["nam:blank:idle","npc:smile:idle:teacher"],"whisper",{}),
  ("classroom","Linh mười tuổi thì quên mất bài kiểm tra hôm qua, chỉ nhớ mình từng khóc ở sân trường lúc nhỏ.",
   "Linh quên bài kiểm tra, chỉ nhớ lúc nhỏ!",["linh:sad:idle","nam:sad:idle"],"heartbeat",{}),
  ("living_room","Mẹ nhìn ông cụ Nam, hỏi: Bác tìm ai ạ? Nam khóc: Mẹ ơi, con là Nam của mẹ đây!",
   "Bác tìm ai ạ? Mẹ ơi, con là Nam!",["me:shock:idle","nam:cry:wave"],"sting",{}),
  ("bus_stop","Ở trạm xe buýt, một cụ bà tóc bạc nhìn Nam rất lâu, rồi khẽ gọi đúng tên cậu thật dịu dàng.",
   "Cụ bà gọi đúng tên Nam!",["npc:smile:idle:vendor","nam:shock:idle"],"whisper",{}),
  ("bus_stop","Cụ bảo: Cháu giống hệt người bà chờ cả đời, cậu ấy cũng hứa sẽ quay lại tìm bà một ngày.",
   "Cháu giống hệt người bà chờ cả đời!",["npc:sad:point:vendor","nam:sad:idle"],"heartbeat",{}),
  ("street_sunset","Linh kéo tay Nam: Sao cụ biết tên cậu, lại còn biết cả kẹp tóc hồng của tớ nữa vậy?",
   "Sao cụ biết cả kẹp tóc của tớ?",["linh:scared:point","nam:shock:idle"],"sting",{"props":{"crowd":4}}),
  ("clock_tower","Cụ cười buồn: Bà là Linh, tám mươi tuổi, từ vũ trụ khác mượn tuổi từng ngày để chờ Nam thôi.",
   "Bà là Linh, tám mươi tuổi, chờ Nam!",["npc:sad:idle:vendor","linh:shock:idle","nam:shock:idle"],"sting",
   {"props":{"sunset":True,"time":"18:30","signValues":[{"at_frac":0,"text":"18:30"},{"at_frac":0.55,"text":"80 TUỔI"}]}}),
  ("clock_tower","Ở vũ trụ của bà, Nam biến mất năm mười bảy tuổi, bà chờ mãi mà chẳng thấy cậu quay về nữa.",
   "Nam biến mất năm mười bảy tuổi!",["npc:cry:idle:vendor","linh:sad:idle"],"heartbeat",{"props":{"sunset":True,"weather":"fog"}}),
  ("street_night","Mỗi ngày bà mượn tuổi người trẻ một chút, chỉ để còn đủ sức đứng chờ ở trạm xe này thôi.",
   "Bà mượn tuổi chỉ để đủ sức chờ!",["npc:sad:tremble:vendor","nam:sad:idle"],"heartbeat",{"props":{"weather":"rain"}}),
  ("street_night","Linh nhỏ khóc: Vậy là tớ sẽ chờ cậu cả đời sao? Nam lắc đầu: Không, tớ ở đây mà.",
   "Tớ sẽ chờ cậu cả đời sao?",["linh:cry:tremble","nam:smile:idle"],"heartbeat",{"props":{"weather":"rain"}}),
  ("bus_stop","Cụ tháo kẹp tóc hồng đã bạc màu, đặt vào tay Linh: Đừng chờ ai cả đời như bà, cháu nhé.",
   "Đừng chờ ai cả đời như bà, cháu nhé!",["npc:smile:point:vendor","linh:cry:idle"],"ding",{}),
  ("street_dawn","Trời vừa sáng, tuổi được trả lại, Nam trẻ như cũ, Linh cũng lớn lên đúng tuổi của mình luôn rồi.",
   "Tuổi được trả lại, hai đứa như cũ!",["nam:laugh:wave","linh:smile:wave"],"birds",{}),
  ("bus_stop","Cụ bà mỉm cười vẫy tay, rồi tan vào nắng sớm, như chưa từng đứng chờ ở trạm xe này vậy.",
   "Cụ bà tan vào nắng sớm!",["npc:smile:vanish:vendor","linh:sad:wave"],"whoosh",{}),
  ("house_front","Linh cài kẹp tóc lên, nói: Tớ không chờ đâu, tớ sẽ đi cùng cậu, đi đâu cũng đi cùng.",
   "Tớ không chờ, tớ đi cùng cậu!",["linh:love:idle","nam:smile:idle"],"birds",{"props":{"noNumber":True}}),
  ("street_day","Nam cười: Vậy mượn tuổi nữa không? Linh lắc đầu. Còn bạn, bạn muốn mượn tuổi của ai nhất nào?",
   "Còn bạn, muốn mượn tuổi của ai nhất?",["nam:grin:wave","linh:laugh:wave"],"birds",{"props":{"crowd":6}}),
 ]))

EPS.append(dict(
 id="028", slug="028_khong-bong", title="Không bóng",
 hook="LINH ĐỨNG GIỮA SÂN TRƯỜNG MÀ KHÔNG AI NHÌN THẤY CÔ.",
 rule="LUẬT: NÓI DỐI Ở QUẢNG TRƯỜNG, MẤT BÓNG MỘT NGÀY",
 scenes=[
  ("school_hall","Linh đứng giữa sân trường, mọi người đi xuyên qua cô như không thấy, dưới chân cô chẳng có bóng nào.",
   "Mọi người đi xuyên qua Linh, cô không có bóng!",["linh:shock:tremble"],"sting",{"props":{"crowd":10}}),
  ("clock_tower","Ông Tư bảo ai nói dối ở quảng trường sẽ mất bóng một ngày, người khác cũng khó nhận ra mình.",
   "Nói dối ở quảng trường là mất bóng!",["ongTu:smile:point","nam:shock:idle"],"ding",
   {"props":{"crowd":8,"time":"09:00","signValues":[{"at_frac":0,"text":"09:00"},{"at_frac":0.6,"text":"MẤT BÓNG"}]}}),
  ("market","Ở chợ, ông bán hàng vừa nói dối giá, bóng ông biến mất ngay, cả chợ biết ông nói dối luôn.",
   "Nói dối giá, bóng biến mất ngay!",["npc:smug:idle:vendor","nam:laugh:point"],"ding",
   {"props":{**board("GIÁ 50.000đ",[(0,"50.000đ"),(0.5,"NÓI DỐI!"),(0.85,"5.000đ")]),"crowd":8}}),
  ("market","Nhờ vậy cảnh sát tìm kẻ trộm rất dễ, ai không có bóng giữa quảng trường là người vừa nói dối ngay.",
   "Ai không bóng là người vừa nói dối!",["npc:smile:point:police","nam:smile:idle"],"whoosh",{"props":{"crowd":8}}),
  ("classroom","Nam hỏi: Cậu nói dối chuyện gì vậy? Linh cười gượng: Không có gì đâu, tớ ổn mà, thật đấy.",
   "Cậu nói dối gì vậy? Tớ ổn mà!",["nam:sad:point","linh:smile:idle"],"heartbeat",{}),
  ("school_hall","Thật ra hôm qua Linh nói dối thầy để bảo vệ Nam, nhận hết lỗi về mình dù không phải cô.",
   "Linh nói dối để bảo vệ Nam!",["linh:sad:idle","npc:angry:point:teacher","nam:shock:idle"],"sting",{}),
  ("classroom","Đến trưa, bạn bè quên mất chỗ ngồi của Linh, cô giơ tay mãi mà thầy cũng không nhìn thấy cô.",
   "Bạn bè quên mất chỗ ngồi của Linh!",["linh:scared:wave","npc:blank:idle:teacher"],"heartbeat",{"props":{"crowd":6}}),
  ("hallway","Linh chạy khắp hành lang gọi tên mọi người, nhưng ai cũng đi qua cô như đi qua không khí vậy.",
   "Ai cũng đi qua Linh như không khí!",["linh:cry:walk"],"whoosh",{}),
  ("living_room","Về đến nhà, mẹ dọn cơm chỉ hai phần, Linh đứng ngay cạnh mà mẹ chẳng hề nhìn thấy cô đâu.",
   "Mẹ cũng không nhìn thấy Linh!",["me:smile:idle","linh:cry:tremble"],"heartbeat",{}),
  ("street_night","Linh ngồi khóc một mình dưới mưa, tự hỏi nếu mai vẫn không ai nhớ mình thì sao bây giờ đây.",
   "Nếu mai không ai nhớ mình thì sao?",["linh:cry:sit"],"heartbeat",{"props":{"weather":"rain"}}),
  ("street_night","Chỉ có Nam đi tìm cô khắp phố, gọi tên Linh thật to, dù mọi người bảo chẳng có ai tên vậy.",
   "Chỉ Nam đi tìm Linh khắp phố!",["nam:scared:walk"],"whoosh",{"props":{"weather":"rain","crowd":5}}),
  ("street_night","Nam tìm thấy Linh dưới cột đèn, cô khóc: Sao cậu còn nhớ tớ, ai cũng quên tớ hết rồi mà?",
   "Sao cậu còn nhớ tớ?",["nam:smile:point","linh:cry:idle"],"ding",{}),
  ("clock_tower","Linh thú nhận cô đã nói dối nhiều năm rằng mình ổn, nên bóng cô mới mờ dần như thế này.",
   "Cô nói dối nhiều năm rằng mình ổn!",["linh:cry:idle","nam:sad:idle"],"whisper",{"props":{"weather":"fog","sunset":True}}),
  ("clock_tower","Cô sợ nếu nói thật là mình buồn, mình mệt, thì sẽ chẳng ai muốn ở cạnh cô nữa đâu.",
   "Nói thật mình buồn, sợ không ai ở cạnh!",["linh:sad:tremble","nam:sad:idle"],"heartbeat",{"props":{"weather":"fog"}}),
  ("street_sunset","Nam nói: Vậy từ nay buồn thì cứ nói buồn, tớ ở đây nghe hết, không đi đâu hết đâu mà.",
   "Buồn thì cứ nói buồn, tớ nghe hết!",["nam:smile:point","linh:shock:idle"],"birds",{"props":{"crowd":4}}),
  ("street_sunset","Nam đứng sát cạnh Linh dưới nắng chiều, bóng cậu đổ dài, che phủ cả hai người trên mặt đất luôn.",
   "Bóng Nam che cả hai người!",["nam:smile:idle","linh:sad:idle"],"whoosh",{}),
  ("market","Bỗng mọi người quay lại nhìn: Ơ Linh kìa, cậu ở đâu cả ngày nay vậy, làm tớ tìm mãi thôi!",
   "Ơ Linh kìa, cậu ở đâu cả ngày?",["linh:shock:idle","nam:laugh:wave"],"ding",{"props":{"crowd":10}}),
  ("house_front","Mẹ chạy ra ôm Linh thật chặt: Con đi đâu cả ngày, mẹ lo muốn chết, vào ăn cơm đi con.",
   "Con đi đâu cả ngày, mẹ lo muốn chết!",["me:cry:wave","linh:smile:idle"],"birds",{"props":{"noNumber":True}}),
  ("street_dawn","Sáng hôm sau bóng Linh trở lại rõ nét, cô nhảy lên bóng mình, cười như chưa từng bị lãng quên.",
   "Bóng Linh trở lại rõ nét rồi!",["linh:laugh:wave","nam:smile:wave"],"birds",{}),
  ("school_hall","Linh nói: Hôm nay tớ không ổn lắm. Nam gật đầu. Còn bạn, bạn có đang giấu điều gì không?",
   "Còn bạn, bạn có đang giấu điều gì không?",["linh:smile:idle","nam:love:idle"],"birds",{"props":{"crowd":6}}),
 ]))

EPS.append(dict(
 id="029", slug="029_phong-cho-ky-uc", title="Phòng chờ ký ức",
 hook="NAM MỞ MẮT RA, CẬU THÀNH BÉ TÓC HỒNG ĐANG KHÓC Ở GA.",
 rule="LUẬT: NGỒI GHẾ NHÀ GA, SỐNG LẠI KÝ ỨC NGƯỜI TRƯỚC",
 scenes=[
  ("bus_stop","Nam ngồi xuống ghế nhà ga, mở mắt ra cậu thành bé tóc hồng đang khóc nức nở giữa sân ga.",
   "Nam thành bé tóc hồng khóc ở ga!",["nam:shock:sit"],"sting",{"props":{"crowd":6}}),
  ("bus_stop","Linh kéo cậu dậy thật nhanh: Đừng ngồi lâu, đó là ký ức của tớ, cậu không được xem đâu!",
   "Đó là ký ức của tớ, đừng xem!",["linh:angry:point","nam:shock:idle"],"whoosh",{"props":{"crowd":6}}),
  ("clock_tower","Ông Tư bảo ngồi ghế nhà ga là sống lại ký ức người từng ngồi, đứng dậy muộn ba phút là mất.",
   "Ngồi ghế ga là sống lại ký ức người trước!",["ongTu:smile:point","nam:shock:idle"],"ding",
   {"props":{"time":"15:00","crowd":6,"signValues":[{"at_frac":0,"text":"15:00"},{"at_frac":0.55,"text":"15:03"},{"at_frac":0.85,"text":"MUỘN!"}]}}),
  ("clock_tower","Ký ức ấy sẽ ở lại trong đầu người ngồi sau, còn người chủ cũ thì quên sạch như chưa từng có.",
   "Ký ức ở lại, chủ cũ quên sạch!",["ongTu:sad:idle","linh:sad:idle"],"whisper",{"props":{"weather":"fog"}}),
  ("bus_stop","Nhiều người đến đây để hiểu quá khứ của cha mẹ, ông bà, những chuyện chẳng ai kể lại bao giờ nữa.",
   "Người ta đến để hiểu quá khứ gia đình!",["nam:smile:idle","linh:smile:idle"],"birds",{"props":{"crowd":10}}),
  ("bus_stop","Có người ngồi ghế để tìm người thân thất lạc, thấy lại bến ga cuối cùng họ từng đứng chờ nhau.",
   "Ngồi ghế để tìm người thân thất lạc!",["npc:sad:sit:farmer","nam:sad:idle"],"heartbeat",{"props":{"crowd":6}}),
  ("bus_stop","Nam tò mò ngồi lại lần nữa, lần này cậu thấy Linh bé xíu nắm tay mẹ, chờ tàu rất lâu.",
   "Nam thấy Linh bé nắm tay mẹ chờ tàu!",["nam:blank:sit"],"whoosh",{"props":{"crowd":6}}),
  ("bus_stop","Trong ký ức, mẹ Linh buông tay cô giữa đám đông, Linh bé khóc gọi mãi mà tàu cứ rời ga dần.",
   "Mẹ buông tay, Linh bé khóc gọi mãi!",["linh:cry:tremble","me:sad:vanish"],"heartbeat",{"props":{"crowd":10,"weather":"fog"}}),
  ("bus_stop","Nam giật mình đứng dậy, nhưng đã muộn hơn ba phút, ký ức ấy ở lại trong đầu cậu mất rồi.",
   "Muộn ba phút, ký ức ở lại trong Nam!",["nam:shock:freeze","linh:scared:idle"],"sting",{"shake":0.02,"shakeAt":0.5}),
  ("classroom","Hôm sau Nam nhớ rõ vị kẹo mẹ Linh từng cho, nhớ cả bài hát ru mà cậu chưa từng nghe.",
   "Nam nhớ chuyện mình chưa từng trải qua!",["nam:blank:idle","linh:shock:idle"],"whisper",{}),
  ("classroom","Còn Linh thì quên sạch ngày hôm đó, quên cả lý do mình sợ tiếng tàu mỗi khi đêm xuống nữa.",
   "Linh quên sạch ngày hôm đó!",["linh:blank:idle","nam:sad:idle"],"heartbeat",{}),
  ("living_room","Nam bắt đầu quên chuyện thật của mình, quên sinh nhật mẹ, quên cả đường về nhà mình ở đâu nữa.",
   "Nam quên cả chuyện thật của mình!",["nam:scared:tremble","me:sad:idle"],"sting",{}),
  ("street_night","Đêm đó Nam mơ mình là Linh bé, khóc ở ga, tỉnh dậy nước mắt vẫn còn chảy dài trên má.",
   "Nam mơ mình là Linh bé khóc ở ga!",["nam:cry:tremble"],"heartbeat",{"props":{"weather":"fog"}}),
  ("bus_stop","Linh thú nhận cô từng cố tình ngồi thật lâu ở ga, để quên ký ức đau nhất của đời mình đi.",
   "Linh cố tình ngồi lâu để quên ký ức đau!",["linh:sad:idle","nam:shock:idle"],"whisper",{"props":{"crowd":5}}),
  ("bus_stop","Cô bảo: Tớ không chịu nổi nữa, nên tớ để nó lại đây, ai ngờ cậu lại ngồi đúng ghế đó.",
   "Tớ để nó lại đây, ai ngờ cậu ngồi đúng ghế!",["linh:cry:idle","nam:sad:idle"],"heartbeat",{}),
  ("clock_tower","Nam hỏi: Vậy giờ ký ức đó đang ở trong tớ, cậu có muốn tớ trả lại cho cậu không?",
   "Cậu muốn tớ trả lại ký ức không?",["nam:sad:point","linh:sad:idle"],"ding",{"props":{"sunset":True}}),
  ("clock_tower","Linh im lặng rất lâu, nhìn đoàn tàu đi qua, rồi khẽ lắc đầu: Chưa, tớ chưa sẵn sàng đâu Nam.",
   "Chưa, tớ chưa sẵn sàng đâu Nam!",["linh:sad:idle","nam:sad:idle"],"heartbeat",{"props":{"sunset":True,"weather":"fog"}}),
  ("street_sunset","Nam gật đầu: Vậy tớ giữ hộ, khi nào cậu sẵn sàng thì tớ trả, tớ hứa không xem thêm nữa.",
   "Tớ giữ hộ, sẵn sàng thì tớ trả!",["nam:smile:idle","linh:smile:idle"],"birds",{"props":{"crowd":4}}),
  ("bus_stop","Hai đứa ngồi cạnh nhau ở ghế thường, không ai nói gì, chỉ nghe tiếng tàu xa dần trong chiều muộn.",
   "Hai đứa ngồi yên nghe tiếng tàu xa dần!",["nam:smile:sit","linh:smile:sit"],"birds",{"props":{"crowd":4}}),
  ("street_dawn","Linh khẽ nói: Cảm ơn cậu đã giữ hộ tớ. Còn bạn, bạn muốn quên ký ức nào nhất vậy?",
   "Còn bạn, muốn quên ký ức nào nhất?",["linh:love:wave","nam:smile:wave"],"birds",{}),
 ]))

EPS.append(dict(
 id="030", slug="030_luat-thu-31", title="Luật thứ 31",
 hook="SỔ LUẬT TỰ MỞ: NAM HOẶC LINH, CHỌN MỘT. CHUÔNG THÁP GÕ MƯỜI BA LẦN.",
 rule="LUẬT THỨ 31: ĐỦ BA MƯƠI LUẬT BỊ PHÁ, NGƯỜI VIẾT XUẤT HIỆN",
 scenes=[
  ("clock_tower","Sổ luật bỗng tự mở giữa quảng trường: Nam hoặc Linh, chọn một. Chuông tháp gõ mười ba lần liên tiếp luôn.",
   "Sổ luật: Nam hoặc Linh, chọn một!",["nam:shock:idle","linh:shock:idle"],"sting",
   {"flicker":True,"shake":0.03,"shakeAt":0.55,
    "props":{"crowd":8,"time":"12:00","signValues":[{"at_frac":0,"text":"12:00"},{"at_frac":0.55,"text":"13:00"},{"at_frac":0.85,"text":"CHỌN MỘT"}]}}),
  ("clock_tower","Ông Tư run run: Mọi luật đều có người viết, đủ ba mươi luật bị phá thì người viết xuất hiện.",
   "Đủ ba mươi luật bị phá, người viết xuất hiện!",["ongTu:scared:tremble","nam:shock:idle"],"heartbeat",{"props":{"crowd":8}}),
  ("street_day","Nam và Linh đã phá ba mươi luật: mở cửa là mai, mượn tuổi, không bóng, phòng chờ ký ức nữa.",
   "Hai đứa đã phá ba mươi luật!",["nam:grin:point","linh:smile:idle"],"whoosh",{"props":{"crowd":6}}),
  ("clock_tower","Một bóng người bước ra từ tháp đồng hồ, mặt khuất trong sương, giọng nói giống hệt Linh mà già hơn.",
   "Giọng người viết giống hệt Linh!",["npc:blank:appear:teacher","linh:scared:back_away"],"whisper",{"props":{"weather":"fog"}}),
  ("clock_tower","Người viết bảo: Hai đứa được một điều ước, nhưng một người phải ở lại giữ luật thay ta mãi mãi.",
   "Một điều ước, một người ở lại giữ luật!",["npc:sad:point:teacher","nam:shock:idle"],"sting",{"props":{"weather":"fog"}}),
  ("market","Nam ước xóa mọi luật, bỗng giá chợ nhảy loạn, người ta mượn tuổi, mất bóng, hứa gì cũng thành thật.",
   "Xóa mọi luật, thị trấn rối tung!",["nam:shock:point","npc:scared:idle:vendor"],"whoosh",
   {"props":{**board("GIÁ ???",[(0,"5.000đ"),(0.35,"500.000đ"),(0.65,"1đ"),(0.9,"???")]),"crowd":10}}),
  ("street_day","Thị trấn rối tung trong một phút, ai cũng sợ hãi, Nam vội ước mọi thứ trở lại như cũ ngay lập tức.",
   "Nam ước mọi thứ trở lại như cũ!",["nam:scared:wave","linh:scared:tremble"],"sting",
   {"shake":0.03,"shakeAt":0.4,"props":{"weather":"rain","crowd":10}}),
  ("clock_tower","Người viết nói người ở lại giữ luật sẽ bị mọi người quên dần, như chưa từng tồn tại trên đời này.",
   "Người giữ luật sẽ bị quên dần!",["npc:sad:idle:teacher","linh:scared:idle"],"heartbeat",{"props":{"weather":"fog"}}),
  ("school_hall","Nam bước lên: Để tớ ở lại, Linh còn mẹ, còn bạn bè, tớ không sao đâu, thật đấy Linh à.",
   "Để tớ ở lại, tớ không sao đâu!",["nam:smile:walk","linh:shock:idle"],"ding",{"props":{"crowd":6}}),
  ("school_hall","Linh kéo tay Nam lại: Cậu lại nói dối, cậu sợ mà, đừng có tự quyết thay tớ nữa đi Nam.",
   "Cậu sợ mà, đừng tự quyết thay tớ!",["linh:angry:point","nam:sad:idle"],"sting",{}),
  ("clock_tower","Sương tan dần, người viết bước ra ánh sáng: đó là Linh trưởng thành, tóc hồng dài, mắt buồn như khóc.",
   "Người viết là Linh trưởng thành!",["npc:sad:idle:teacher","linh:shock:idle","nam:shock:idle"],"sting",
   {"props":{"weather":"fog","sunset":True}}),
  ("clock_tower","Linh trưởng thành bảo: Vòng lặp trước, tớ đã chọn ở lại thay Nam, rồi bị mọi người quên mất luôn.",
   "Vòng lặp trước, tớ ở lại thay Nam!",["npc:cry:idle:teacher","linh:sad:idle"],"heartbeat",{"props":{"sunset":True}}),
  ("street_night","Cô viết ba mươi luật mới, chờ hai đứa phá hết, chỉ để được gặp lại Nam một lần nữa thôi.",
   "Cô viết luật, chờ gặp lại Nam!",["npc:sad:tremble:teacher","nam:sad:idle"],"heartbeat",{"props":{"weather":"rain"}}),
  ("street_night","Linh nhỏ khóc: Vậy tớ sẽ thành chị ấy sao, chờ cả đời rồi bị quên mất như vậy sao Nam?",
   "Tớ sẽ thành chị ấy sao?",["linh:cry:tremble","nam:sad:idle"],"heartbeat",{"props":{"weather":"rain"}}),
  ("clock_tower","Nam bỗng cười: Ai bảo chỉ được chọn một người? Luật đó cũng là luật, mình phá luôn được mà Linh.",
   "Luật chọn một người, mình phá luôn!",["nam:grin:point","linh:shock:idle"],"ding",{"props":{"sunset":True}}),
  ("clock_tower","Linh nhỏ bước lên trước sổ luật, Nam giữ chặt tay cô: Lần này mình viết luật mới cùng nhau nhé.",
   "Lần này mình viết luật mới cùng nhau!",["linh:smile:walk","nam:smile:idle"],"ding",
   {"props":{**board("CHỌN MỘT",[(0,"CHỌN MỘT"),(0.55,"CÙNG NHAU"),(0.85,"LUẬT MỚI")],x=-2.3),"sunset":True}}),
  ("clock_tower","Sổ luật rung lên, mọi chữ cũ biến mất, chỉ còn một trang trắng tinh chờ hai đứa viết lên đó.",
   "Sổ luật chỉ còn một trang trắng!",["nam:shock:idle","linh:shock:idle"],"whoosh",
   {"flicker":True,"shake":0.03,"shakeAt":0.5,"props":{"sunset":True}}),
  ("street_dawn","Linh trưởng thành mỉm cười tan vào nắng sớm: Cảm ơn hai đứa, lần này đừng để ai bị quên nữa.",
   "Đừng để ai bị quên nữa nhé!",["npc:smile:vanish:teacher","linh:sad:wave"],"whoosh",{}),
  ("street_sunset","Thị trấn yên bình trở lại, chuông tháp gõ mười hai lần, mọi người vẫn nhớ tên Nam và Linh luôn.",
   "Thị trấn yên bình, ai cũng nhớ hai đứa!",["nam:smile:walk","linh:smile:walk"],"birds",{"props":{"crowd":8}}),
  ("clock_tower","Nam cầm bút hỏi: Luật mới đầu tiên là gì đây? Còn bạn, bạn sẽ viết luật gì đầu tiên nào?",
   "Còn bạn, sẽ viết luật gì đầu tiên?",["nam:love:point","linh:laugh:wave"],"ding",
   {"props":{**board("LUẬT 31: ?",[(0,"LUẬT 31: ?"),(0.6,"TRANG TRẮNG")],x=-2.3),"sunset":True}}),
 ]))

TAILS = {
 "026": ["Cứng đơ luôn rồi.","Mẹ hoảng hốt lắm.","Nam gật gù hiểu ra.","Linh trố mắt nhìn.","Mắt vẫn nhắm tịt.",
  "Linh cười lăn cười bò.","Thị trấn thật kỳ lạ.","Nam cúi đầu im lặng.","Không khí lạnh hẳn xuống.","Mưa vẫn rơi không ngớt.",
  "Tiếng hét vọng rất xa.","Nam chạy ra khỏi nhà.","Mưa quất rát cả mặt.","Linh khóc to hơn nữa.","Tim Nam đập thình thịch.",
  "Hai đứa nhìn nhau sững sờ.","Nam nắm tay Linh chặt.","Linh gật đầu lia lịa.","Linh sững người tại chỗ.","Hai đứa cười thật tươi."],
 "027": ["Cả chợ sững sờ nhìn.","Nam vuốt râu gật gù.","Linh phồng má giận dỗi.","Nam đắc ý lắm luôn.","Chú mèo kêu meo meo.",
  "Tim Nam nhói lên một chút.","Linh ngơ ngác nhìn quanh.","Mẹ sững người tại chỗ.","Nam đứng khựng lại luôn.","Giọng cụ run run buồn.",
  "Linh nắm chặt tay Nam.","Cả hai sững sờ lặng người.","Nước mắt cụ lăn dài.","Mưa lạnh buốt cả vai.","Nam ôm Linh thật chặt.",
  "Kẹp tóc vẫn còn ấm.","Hai đứa cười phá lên.","Linh vẫy tay thật lâu.","Nam gật đầu cười tươi.","Linh lắc đầu nguầy nguậy."],
 "028": ["Cô vẫy tay cũng vô ích.","Nam nuốt nước bọt cái ực.","Cả chợ ồ lên kinh ngạc.","Kẻ trộm cúi đầu nhận tội.","Linh quay mặt đi chỗ khác.",
  "Nam đứng chết lặng nhìn.","Linh tủi thân lắm luôn.","Nước mắt cô lăn dài.","Cô lặng lẽ quay đi.","Mưa lạnh buốt cả người.",
  "Giọng Nam khàn cả đi.","Linh ngước lên nhìn cậu.","Nam lặng người nghe hết.","Giọng cô nhỏ dần đi.","Linh gật đầu thật khẽ.",
  "Hai cái bóng nhập làm một.","Linh cười trong nước mắt.","Cô ôm mẹ thật chặt.","Cô cười tươi như nắng.","Nam mỉm cười gật đầu."],
 "029": ["Tim cậu đập loạn lên.","Nam ngơ ngác chưa hiểu gì.","Hai đứa nhìn nhau lo lắng.","Linh quay mặt đi chỗ khác.","Ai cũng lặng lẽ chờ đợi.",
  "Ông cụ rưng rưng nước mắt.","Không gian bỗng mờ đi.","Tiếng tàu xa dần mãi.","Linh chạy đến đỡ cậu.","Linh sững người nhìn cậu.",
  "Cô cười mà mắt buồn.","Mẹ lo lắng nhìn cậu.","Mồ hôi lạnh toát cả người.","Giọng cô run run buồn.","Nam lặng người không nói.",
  "Không khí lặng đi hẳn.","Tiếng tàu lại vang lên.","Linh mỉm cười thật khẽ.","Chiều buông xuống thật chậm.","Nam cười gật đầu theo."],
 "030": ["Cả quảng trường lặng phăng phắc.","Mọi người nín thở chờ đợi.","Hai đứa nhìn nhau lo lắng.","Không khí lạnh hẳn xuống.","Hai đứa chết lặng tại chỗ.",
  "Mọi người la hét om sòm.","Thị trấn thở phào.","Linh nắm chặt tay Nam.","Linh lắc đầu quầy quậy.","Nam cúi đầu im lặng.",
  "Cả hai sững sờ lặng người.","Nước mắt cô lăn dài.","Giọng cô nghẹn lại luôn.","Nam ôm Linh thật chặt.","Linh ngước lên nhìn cậu.",
  "Hai bàn tay nắm thật chặt.","Ánh sáng lóe lên rực rỡ.","Linh nhỏ vẫy tay theo.","Chuông ngân vang khắp phố.","Trang giấy trắng chờ đợi."],
}


for ep in EPS:
    scenes = []
    for i, (env, narr, sub, chars, sfx, extra) in enumerate(ep["scenes"], 1):
        s = {"id": f"s{i:02d}", "env": env, "narration": narr + " " + TAILS[ep["id"]][i - 1], "subtitle": sub,
             "chars": [char(c, j) for j, c in enumerate(chars)],
             "autoShots": True, "shotLen": 1.6, "pad": 0.6,
             "sfx": [{"name": sfx, "at_frac": 0.55}] if sfx else []}
        s.update(extra)
        if i == 1:
            s["ruleCard"] = ep["rule"]
        scenes.append(s)
    doc = {"id": ep["id"], "slug": ep["slug"], "title": ep["title"],
           "hook": ep["hook"], "rule": ep["rule"], "scenes": scenes}
    with open(os.path.join(OUT, ep["id"] + ".json"), "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=1)
    print(ep["id"], "written")
