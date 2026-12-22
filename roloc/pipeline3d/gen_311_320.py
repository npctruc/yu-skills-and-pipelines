#!/usr/bin/env python3
# Convert 311-320 Roloc (10 new rules, self-created)
import json, os, re, unicodedata
ROOT=os.path.dirname(os.path.abspath(__file__))
POS=[(-1.5,-1.7,0.3),(0.0,-2.0,0.0),(1.5,-1.9,-0.3),(0.0,-3.8,0.0)]
WHO={'N':'nam','L':'linh','M':'me','O':'ongTu'}
PAD={1:"Thật lạ!",2:"Thật kỳ lạ.",3:"Cả nhà sững sờ.",4:"Không ai dám nói gì.",5:"Cả nhà nhìn nhau đầy lo lắng.",6:"Không khí bỗng nặng trĩu đến khó thở.",7:"Ở Mười Ba, không có gì miễn phí.",8:"Ở Mười Ba, không có gì miễn phí đâu.",9:"Cả nhà nhìn nhau, không ai dám thở mạnh nữa.",10:"Ở Mười Ba, không có gì miễn phí, giá luôn đến sau."}
def slugify(s):
 s=unicodedata.normalize('NFD',s.lower().replace('đ','d'))
 s=''.join(c for c in s if unicodedata.category(c)!='Mn')
 return re.sub(r'[^a-z0-9]+','-',s).strip('-')
def exprs(idx,n):
 if idx==1: base=['shock','scared','shock','scared']
 elif idx==3: base=['scared','shock','neutral','smug']
 elif idx==17: base=['shock','grin','scared','smug']
 elif idx==18: base=['grin','laugh','smile','smile']
 elif idx>=19: base=['smile','grin','smile','smug']
 elif idx%3==0: base=['scared','neutral','neutral','smug']
 else: base=['neutral','scared','smile','neutral']
 return base[:n]

ENVS=["house_front","living_room","house_front","street_day","market","house_front","forest","living_room","hallway","house_front","living_room","house_front","bedroom","street_day","living_room","house_front","clock_tower","house_front","living_room","living_room"]
CODES=["NLMO","NLM","NLO","NL","LM","NLMO","NO","NL","NLM","NL","NLO","NL","NLM","NL","NLMO","NLMO","NLMO","NLMO","NLM","NLMO"]
def E(eid,title,rule,texts):
 assert len(texts)==20,(eid,len(texts))
 return (eid,title,rule,list(zip(ENVS,CODES,texts)))
EPS=[
E(311,"Mười Lăm Phút Đắt Hơn Một Ngày","LUẬT: Mười lăm phút cuối ngày quý hơn cả ngày, ai lãng phí sẽ mất một ngày mai, dùng để yêu thương sẽ được thêm thời gian",[
"Nam nhìn đồng hồ, mười lăm phút cuối ngày bỗng phát sáng vàng rực, Linh và Mẹ đứng sững, Ông Tư vội chạy đến căn nhà nhỏ.",
"Cả ngày Nam mải chơi game, bài tập chưa làm, việc nhà chưa phụ, đến tối cậu mới hoảng hốt nhận ra thời gian trôi nhanh quá rồi.",
"Ông Tư giải thích luật Roloc: mười lăm phút cuối ngày quý hơn cả ngày, lãng phí sẽ mất ngày mai, yêu thương sẽ được thêm thời gian.",
"Nam định mở điện thoại chơi tiếp, đồng hồ trên tường bỗng chạy nhanh gấp mười lần, kim phút quay như chong chóng làm cậu chóng mặt luôn.",
"Linh kéo tay anh lại, bảo mười lăm phút này hãy làm điều quan trọng nhất, đừng để ngày mai biến mất khỏi lịch của nhà mình nhé.",
"Mẹ đang mệt mỏi dọn bếp một mình, Nam vội chạy đến phụ Mẹ rửa bát, đồng hồ lập tức chạy chậm lại, ánh sáng vàng dịu xuống ấm áp.",
"Ông Tư nhắc luật lần hai: thời gian yêu thương không bao giờ lãng phí, mười lăm phút bên người thân đáng giá hơn cả ngày bận rộn vô nghĩa.",
"Nam ngồi học bài cùng Linh, giảng cho em bài toán khó, hai anh em cười vui, đồng hồ tặng thêm năm phút sáng lấp lánh trên tường nhà.",
"Mẹ pha trà mời Ông Tư, cả nhà quây quần kể chuyện ngày hôm nay, mười lăm phút trôi qua chậm rãi như cả buổi tối dài yên bình vậy.",
"Nam gọi điện hỏi thăm bà ngoại ở xa, bà vui lắm, giọng bà run run cảm động, đồng hồ lại tặng thêm thời gian cho cả nhà mình luôn.",
"Hàng xóm cũng học cách dùng mười lăm phút cuối ngày yêu thương nhau, thị trấn Mười Ba buổi tối ấm áp lạ thường, nhà nào cũng sáng đèn vàng.",
"Một cậu bé lãng phí mười lăm phút chơi game, sáng hôm sau lịch của cậu mất một ngày, cậu hoảng hốt hứa sẽ thay đổi từ hôm nay luôn.",
"Nam viết danh sách việc quan trọng cho ngày mai, cậu nhận ra mình đã lãng phí quá nhiều thời gian vào những điều không đáng chút nào cả đâu.",
"Linh vẽ chiếc đồng hồ vàng tặng anh trai, bức tranh nhắc Nam mỗi phút bên gia đình đều quý giá hơn vàng bạc châu báu trên đời này nữa.",
"Đêm xuống cả nhà đi ngủ sớm, Nam mơ thấy ngày mai dài hơn, đầy nắng ấm và tiếng cười của những người cậu yêu thương nhất trên đời.",
"Sáng hôm sau Nam dậy sớm phụ Mẹ, học bài chăm chỉ, cậu không còn để thời gian trôi qua vô ích như những ngày trước đây nữa rồi đâu.",
"Mẹ mỉm cười nhìn con trai thay đổi, bà bảo mười lăm phút yêu thương đã cứu cả một ngày mai của gia đình mình đấy các con ạ.",
"Ông Tư ghi luật mười lăm phút vào sổ, dặn hai cháu thời gian không chờ ai, hãy dùng những phút cuối ngày cho điều quan trọng nhất nhé.",
"Từ đó mỗi tối cả nhà dành mười lăm phút quây quần bên nhau, không điện thoại không tivi, chỉ có tiếng cười và tình yêu thương ấm áp thôi.",
"Mười lăm phút cuối ngày hôm nay bạn sẽ dành cho ai nhất? Bình luận người ấy để thời gian của bạn thêm quý giá nhé mọi người ơi!"]),
E(312,"Người Mượn Đồ Không Trả","LUẬT: Mượn đồ không trả, món đồ sẽ tự quay về và mang theo một món của người mượn, trả đúng hẹn sẽ được tặng thêm may mắn",[
"Chiếc ô Nam cho bạn mượn bỗng tự bay về nhà, mang theo chiếc mũ của bạn ấy, Linh và Mẹ sững sờ nhìn nhau không hiểu chuyện gì.",
"Tuần trước Nam cho bạn mượn ô rồi bạn quên trả, sáng nay chiếc ô tự xuất hiện trước cửa, ướt sũng như vừa đi qua cơn mưa lớn.",
"Ông Tư giải thích luật Roloc: mượn đồ không trả, món đồ sẽ tự quay về mang theo một món của người mượn, trả đúng hẹn được tặng may mắn.",
"Linh nhớ mình mượn sách của bạn chưa trả, cô vội mang sách đi trả ngay, trên đường về nhặt được đồng xu may mắn sáng lấp lánh luôn.",
"Mẹ mượn nồi của hàng xóm nấu cỗ, bà trả đúng hẹn kèm đĩa bánh ngon, hàng xóm vui vẻ tặng lại bà giỏ rau tươi xanh mơn mởn luôn.",
"Nam gọi điện nhắc bạn trả mũ, bạn ấy ngượng ngùng xin lỗi, hứa từ nay mượn đồ sẽ trả đúng hẹn không để ai phải nhắc nữa đâu.",
"Ông Tư nhắc luật lần hai: mượn đồ là mượn niềm tin của người khác, trả đúng hẹn giữ được cả đồ lẫn tình bạn quý giá nhất đời người.",
"Người bán hàng ở chợ mượn cân của sạp bên cạnh không trả, chiếc cân tự bay về mang theo túi tiền của ông, ông hoảng hốt trả ngay lập tức.",
"Cả chợ học bài học trả đồ đúng hẹn, ai mượn gì cũng ghi sổ cẩn thận, buổi chợ hôm ấy vui vẻ không còn ai cãi nhau vì đồ nữa.",
"Nam kiểm tra lại đồ đạc của mình, cậu phát hiện còn mượn bút của Linh chưa trả, cậu trả ngay kèm lời cảm ơn thật lòng với em gái.",
"Linh mỉm cười tha thứ cho anh, cô tặng anh chiếc bút mới, hai anh em hứa với nhau mượn gì cũng trả đúng hẹn từ nay về sau luôn.",
"Mẹ dạy hai con ghi sổ mượn trả đồ trong nhà, cuốn sổ nhỏ giúp cả nhà không còn quên đồ của nhau nữa, mọi thứ ngăn nắp rõ ràng hơn.",
"Hàng xóm mang đồ đã mượn lâu ngày đến trả nhà Nam Linh, ai cũng ngượng ngùng xin lỗi, cả xóm cười vui vì bài học kỳ lạ này luôn.",
"Chiều xuống thị trấn Mười Ba đầy những người mang đồ đi trả, cảnh tượng vui nhộn như lễ hội, ai cũng nhẹ lòng vì không còn nợ nần gì nữa.",
"Nam nhận lại chiếc ô của mình, bạn ấy còn tặng cậu quyển truyện hay để xin lỗi, tình bạn của hai đứa càng thêm gắn bó thân thiết hơn.",
"Ông Tư ghi luật người mượn đồ vào sổ, dặn hai cháu giữ chữ tín quý hơn giữ đồ, mất niềm tin khó lấy lại hơn bất cứ thứ gì.",
"Từ đó thị trấn Mười Ba nổi tiếng là nơi không ai quên trả đồ, khách phương xa đến thăm cũng học được bài học chữ tín quý giá này.",
"Linh vẽ chiếc ô bay về nhà tặng Mẹ, bức tranh nhắc cả nhà nhớ trả đồ đúng hẹn và giữ lời hứa với mọi người xung quanh mình luôn nhé.",
"Mẹ treo bức tranh ở phòng khách, mỗi khi mượn đồ của ai cả nhà lại nhìn tranh nhắc nhau trả đúng hẹn không được quên đâu đấy nhé các con.",
"Bạn đang mượn món đồ nào của ai chưa trả vậy? Bình luận món đồ ấy và hứa trả ngay hôm nay cho người ta nhé mọi người ơi!"]),
E(313,"Vết Xước Trên Mặt Bàn","LUẬT: Vết xước trên mặt bàn ghi lại lời nói làm đau nhau, nói lời xin lỗi thật lòng vết xước sẽ lành lại như chưa từng có",[
"Nam cãi nhau với Linh, mặt bàn gỗ bỗng xuất hiện vết xước dài sâu hoắm, Mẹ và Ông Tư chạy đến nhìn vết xước mà sững sờ không nói nên lời.",
"Bàn ăn nhà Nam Linh là bàn gỗ cũ của bà ngoại để lại, bao năm không một vết xước, hôm nay bỗng nứt ra sau trận cãi nhau của hai anh em.",
"Ông Tư giải thích luật Roloc: vết xước trên mặt bàn ghi lại lời nói làm đau nhau, xin lỗi thật lòng vết xước sẽ lành lại như chưa từng có.",
"Linh khóc chạy về phòng, vết xước trên bàn sâu thêm một chút, Nam nhìn vết xước mà lòng nặng trĩu hối hận vì lời nói của mình lúc nãy.",
"Mẹ ngồi xuống vuốt ve mặt bàn, bà kể bàn này chứng kiến bao bữa cơm gia đình, đừng để lời cay nghiệt làm xước cả tình thân của nhà mình.",
"Nam gõ cửa phòng Linh xin lỗi, cậu nói mình sai rồi, vết xước trên bàn mờ đi một nửa, ánh sáng ấm áp lan khắp căn phòng nhỏ yên bình.",
"Ông Tư nhắc luật lần hai: lời nói làm đau nhau để lại vết xước trong lòng, xin lỗi thật lòng là cách chữa lành tốt nhất trên đời này đấy.",
"Linh mở cửa ôm anh trai khóc, cô cũng xin lỗi vì đã nói lời không hay, vết xước trên bàn lành lại gần như hoàn toàn rồi đấy nhé mọi người.",
"Cả nhà ngồi quanh bàn ăn cơm tối, mặt bàn nhẵn bóng như mới, bữa cơm hôm ấy ấm áp lạ thường, không ai còn giận nhau nữa rồi đâu nhé.",
"Hàng xóm nghe chuyện vết xước mặt bàn, nhà nào cũng kiểm tra bàn ăn của mình, nhiều nhà thấy vết xước vì những trận cãi nhau chưa xin lỗi nhau.",
"Cả xóm học cách xin lỗi nhau thật lòng, vết xước trên bàn nhà nào cũng lành lại, thị trấn Mười Ba buổi tối đầy tiếng cười hòa thuận vui vẻ luôn.",
"Một ông cụ xin lỗi con trai sau mười năm giận nhau, mặt bàn nhà ông lành lại sáng bóng, hai cha con ôm nhau khóc mừng trong bữa cơm đoàn tụ.",
"Nam viết lên giấy nhỏ dán cạnh bàn: nói lời tử tế, xin lỗi khi sai, cả nhà đọc xong đều mỉm cười gật đầu đồng ý với cậu bé luôn rồi.",
"Linh vẽ hoa lên khăn trải bàn mới, chiếc bàn cũ của bà ngoại trông như mới, cả nhà chụp ảnh kỷ niệm bên bàn ăn ấm áp của mình luôn nhé.",
"Mẹ nấu món ngon đãi cả nhà mừng bàn lành lại, Ông Tư kể chuyện bà ngoại ngày xưa, ai cũng xúc động nhớ người đã khuất vô cùng luôn rồi đấy.",
"Ông Tư ghi luật vết xước mặt bàn vào sổ, dặn hai cháu lời nói để lại dấu vết, hãy nói lời yêu thương để bàn ăn luôn nhẵn bóng nhé.",
"Từ đó thị trấn Mười Ba không còn trận cãi nhau nào kéo dài, ai sai cũng xin lỗi ngay, mặt bàn nhà nào cũng sáng bóng như gương soi vậy đó.",
"Nam và Linh hứa với nhau dù giận đến đâu cũng không nói lời làm đau nhau, hai anh em ngoắc tay bên chiếc bàn gỗ cũ của bà ngoại luôn.",
"Mẹ mỉm cười nhìn hai con hòa thuận, bà bảo gia đình hạnh phúc bắt đầu từ những lời nói tử tế quanh bàn ăn mỗi ngày đấy các con ạ nhé.",
"Bạn đang giận ai mà chưa xin lỗi vậy bạn ơi? Bình luận lời xin lỗi của bạn để vết xước trong lòng lành lại nhé mọi người thân mến!"]),
E(314,"Ba Chiếc Ghế Bị Chiếm","LUẬT: Ba chiếc ghế trống sẽ bị khách vô hình chiếm, mời họ bằng lòng tốt và chia sẻ bữa cơm, họ sẽ để lại món quà biết ơn",[
"Ba chiếc ghế quanh bàn ăn bỗng tự dịch chuyển, đệm ghế lõm xuống như có người ngồi, Nam Linh và Mẹ đứng chết lặng nhìn nhau hoảng hốt vô cùng.",
"Bữa cơm tối nay nhà Nam Linh dọn thêm ba chiếc ghế trống cho khách, nhưng khách chưa đến mà ghế đã có dấu hiệu bị chiếm chỗ rồi đấy nhé.",
"Ông Tư giải thích luật Roloc: ba chiếc ghế trống sẽ bị khách vô hình chiếm, mời bằng lòng tốt chia sẻ bữa cơm, họ sẽ để lại quà biết ơn.",
"Mẹ bình tĩnh dọn thêm ba bát cơm lên bàn, bà mời những vị khách vô hình dùng bữa cùng gia đình, không khí trong phòng bỗng ấm áp lạ thường luôn.",
"Linh rót trà vào ba chiếc cốc trống, trà trong cốc vơi dần như có người uống, cô bé mỉm cười chào khách dù không nhìn thấy ai cả đâu nhé.",
"Nam kể chuyện vui cho khách vô hình nghe, tiếng cười khẽ vang lên quanh bàn ăn, cả nhà cười theo vui vẻ như có bạn bè thật sự đến chơi nhà.",
"Ông Tư nhắc luật lần hai: lòng tốt với người lạ, dù vô hình hay hữu hình, luôn được đáp lại bằng điều tốt đẹp nhất trên đời này đấy các cháu.",
"Bữa cơm kết thúc, ba chiếc ghế tự xếp lại ngay ngắn, trên bàn xuất hiện ba món quà nhỏ: hạt giống, đồng xu và chiếc khăn thêu hoa đẹp tuyệt vời.",
"Mẹ gieo hạt giống ra vườn, sáng hôm sau cây hoa lạ nở rực rỡ thơm ngát, hàng xóm chạy đến ngắm hoa mà trầm trồ khen ngợi không ngớt lời luôn rồi.",
"Đồng xu may mắn Nam giữ trong túi, cậu nhặt được đồ đánh mất của bạn và trả lại, bạn ấy cảm ơn rối rít làm cậu vui cả ngày hôm ấy.",
"Chiếc khăn thêu Linh tặng Mẹ, bà quàng khăn đi chợ ai cũng khen đẹp, bà kể chuyện ba vị khách vô hình làm mọi người tò mò thích thú vô cùng.",
"Hàng xóm học theo dọn ghế mời khách lạ, thị trấn Mười Ba trở thành nơi hiếu khách nhất vùng, ai đi qua cũng được mời cơm ấm áp thân tình luôn.",
"Một người lữ khách thật sự ghé qua thị trấn, được mời cơm no nê, ông kể chuyện phương xa làm cả xóm mê mẩn nghe đến tận đêm khuya luôn rồi đấy.",
"Cả nhà học bài học lòng tốt không cần lý do, chia sẻ bữa cơm với người lạ là niềm vui lớn nhất của gia đình mình từ trước đến nay luôn.",
"Ông Tư ghi luật ba chiếc ghế vào sổ, dặn hai cháu nhà có ghế trống hãy mời người cần, lòng tốt sẽ quay về gấp nhiều lần đấy nhé các cháu.",
"Từ đó mỗi bữa cơm nhà Nam Linh luôn dọn thêm một chiếc ghế trống cho khách lạ, thói quen đẹp lan khắp thị trấn Mười Ba nhỏ bé yên bình này.",
"Linh vẽ ba chiếc ghế và ba món quà tặng Mẹ, bức tranh treo ở phòng ăn nhắc cả nhà nhớ lòng tốt với mọi người xung quanh mình luôn luôn nhé.",
"Mẹ mỉm cười nhìn bức tranh, bà bảo bữa cơm ngon nhất là bữa cơm được chia sẻ, các con hãy nhớ điều này suốt cuộc đời mình nhé các con yêu.",
"Nam hứa lớn lên sẽ mở quán cơm miễn phí cho người nghèo, Linh vỗ tay ủng hộ anh trai, cả nhà cười vui bên bàn ăn ấm áp tối hôm ấy.",
"Nếu nhà bạn có ghế trống tối nay, bạn sẽ mời ai đến ăn cơm cùng? Bình luận người ấy để lòng tốt lan tỏa nhé mọi người ơi thân mến!"]),
E(315,"Món Quà Bị Mở Trước","LUẬT: Món quà bị mở trước ngày tặng sẽ mất điều bất ngờ, người nhận phải tặng lại niềm vui cho người khác mới lấy lại được phép màu",[
"Nam lén mở hộp quà sinh nhật của Linh trước một ngày, hộp quà bỗng trống rỗng, Linh và Mẹ sững sờ nhìn chiếc hộp không còn gì bên trong nữa.",
"Mai là sinh nhật Linh, Mẹ chuẩn bị hộp quà đẹp gói giấy hồng, Nam tò mò không nhịn được lén mở ra xem trước khi cả nhà đi ngủ tối nay.",
"Ông Tư giải thích luật Roloc: món quà bị mở trước ngày tặng sẽ mất điều bất ngờ, tặng lại niềm vui cho người khác mới lấy lại được phép màu.",
"Linh khóc vì quà sinh nhật biến mất, Nam hối hận vô cùng, cậu hứa sẽ làm điều gì đó để lấy lại phép màu cho em gái mình ngay hôm nay.",
"Mẹ bảo Nam hãy nghĩ cách tặng niềm vui cho người khác, phép màu của món quà sẽ quay về khi lòng tốt được cho đi thật lòng nhất trên đời.",
"Nam chạy sang nhà hàng xóm phụ bà cụ dọn vườn, bà vui lắm tặng cậu bó hoa tươi, hộp quà ở nhà bắt đầu phát sáng nhẹ trở lại rồi đấy.",
"Linh cũng tặng niềm vui cho bạn bè, cô dạy bạn học bài, hộp quà sáng hơn nữa, phép màu đang quay về từng chút một thật kỳ diệu luôn rồi nhé.",
"Ông Tư nhắc luật lần hai: niềm vui giữ riêng sẽ mất, niềm vui cho đi sẽ nhân lên, món quà đẹp nhất là món quà được chia sẻ với mọi người.",
"Nam tổ chức tiệc sinh nhật bất ngờ cho Linh cùng bạn bè, cô bé cười tươi hạnh phúc, hộp quà bỗng đầy lại những món đồ đẹp như ban đầu luôn rồi.",
"Sinh nhật Linh hôm ấy vui nhất từ trước đến nay, bạn bè đến đông đủ, bánh kem ngon tuyệt, quà tặng chất đầy góc phòng khách nhỏ ấm cúng của nhà.",
"Mẹ ôm hai con bảo bài học hôm nay quý hơn mọi món quà, Nam gật đầu hứa không bao giờ lén mở quà của ai nữa đâu nhé mọi người ơi.",
"Hàng xóm học bài học món quà mở trước, ai cũng kiên nhẫn chờ đến ngày tặng quà, thị trấn Mười Ba đầy những bất ngờ đẹp đẽ mỗi dịp lễ tết đến.",
"Một cậu bé lén mở quà của mẹ, hộp quà trống rỗng, cậu phụ mẹ làm việc nhà cả tuần, phép màu quay về đúng ngày sinh nhật mẹ cậu luôn rồi.",
"Cả nhà gói quà cho nhau dịp lễ sắp tới, ai cũng hồi hộp chờ đợi, niềm vui chờ đợi hóa ra cũng là một phần của món quà đẹp đẽ nhất đời.",
"Linh vẽ hộp quà phát sáng tặng anh trai, bức tranh nhắc Nam kiên nhẫn và cho đi niềm vui, cậu treo tranh ngay đầu giường ngủ của mình luôn nhé.",
"Ông Tư ghi luật món quà mở trước vào sổ, dặn hai cháu chờ đợi điều tốt đẹp cũng là hạnh phúc, đừng vội vàng làm mất phép màu của nó nhé.",
"Từ đó thị trấn Mười Ba nổi tiếng là nơi quà tặng luôn đầy bất ngờ, ai cũng biết kiên nhẫn và chia sẻ niềm vui với mọi người xung quanh mình luôn.",
"Nam tiết kiệm tiền mua quà tặng Mẹ dịp tới, cậu gói quà cẩn thận và chờ đúng ngày mới tặng, Mẹ xúc động khóc vì món quà của con trai mình.",
"Mẹ mỉm cười nhìn hai con trưởng thành, bà bảo món quà quý nhất các con tặng mẹ là sự tử tế mỗi ngày đấy các con yêu của mẹ ạ nhé.",
"Bạn đã từng lén mở quà trước ngày tặng chưa vậy? Bình luận kỷ niệm của bạn và điều bất ngờ bạn chờ đợi nhất nhé mọi người thân mến ơi!"]),
E(316,"Tiếng Chuông Lúc Nửa Đêm","LUẬT: Chuông nửa đêm gọi tên người đang giấu nỗi buồn, ai dám thức dậy đối mặt và chia sẻ sẽ được bình yên, trốn tránh chuông sẽ gọi mãi",[
"Tiếng chuông đồng hồ tháp vang lên lúc nửa đêm gọi tên Nam rõ ràng, Linh và Mẹ thức dậy hoảng hốt, Ông Tư vội chạy đến nhà hai cháu ngay.",
"Tháp đồng hồ thị trấn Mười Ba thường chỉ điểm chuông ban ngày, đêm nay chuông bỗng vang lên mười ba tiếng giữa đêm khuya tĩnh mịch lạnh lẽo vô cùng luôn rồi.",
"Ông Tư giải thích luật Roloc: chuông nửa đêm gọi tên người giấu nỗi buồn, dám đối mặt chia sẻ sẽ bình yên, trốn tránh chuông sẽ gọi mãi không thôi.",
"Nam giấu nỗi buồn bị bạn bè xa lánh ở trường, cậu không dám kể với ai, tiếng chuông gọi tên cậu mỗi đêm làm cậu mất ngủ nhiều ngày rồi.",
"Linh nắm tay anh động viên kể ra đi, Mẹ pha trà ấm ngồi cạnh con trai, cả nhà lắng nghe Nam kể chuyện với ánh mắt yêu thương trìu mến nhất.",
"Nam khóc kể hết nỗi buồn của mình, tiếng chuông bỗng ngân vang dịu dàng rồi lặng hẳn, căn phòng trở nên bình yên ấm áp lạ thường vô cùng luôn rồi đấy.",
"Ông Tư nhắc luật lần hai: nỗi buồn giấu kín sẽ gọi mãi trong đêm, chia sẻ ra rồi lòng sẽ nhẹ nhõm ngủ ngon đến sáng hôm sau luôn đấy các cháu.",
"Mẹ ôm Nam vào lòng bảo gia đình luôn ở đây lắng nghe con, Linh cũng ôm anh trai, ba mẹ con khóc rồi cười trong đêm khuya yên tĩnh ấy luôn.",
"Hàng xóm cũng nghe chuông gọi tên mình những đêm trước, họ học cách chia sẻ nỗi buồn với người thân, thị trấn Mười Ba đêm nào cũng bình yên giấc ngủ.",
"Một cô gái giấu nỗi nhớ nhà xa quê, chuông gọi tên cô mỗi đêm, cô gọi điện về nhà khóc kể, từ đó ngủ ngon không còn nghe chuông nữa luôn.",
"Sáng hôm sau Nam đến trường tự tin hơn, cậu làm hòa với bạn bè, mọi người lại chơi vui với nhau như chưa từng có chuyện gì xảy ra trước đây.",
"Linh vẽ tháp đồng hồ dưới trăng tặng anh trai, bức tranh nhắc Nam chia sẻ nỗi buồn thay vì giấu kín một mình trong lòng mãi như trước đây nữa nhé.",
"Mẹ học cách hỏi han hai con mỗi tối, cả nhà có thói quen kể nhau nghe chuyện buồn vui trong ngày trước khi đi ngủ say giấc nồng ấm áp luôn.",
"Ông Tư ghi luật tiếng chuông nửa đêm vào sổ, dặn hai cháu nỗi buồn không đáng sợ, đáng sợ là giấu nó một mình không chia sẻ với ai cả đâu.",
"Từ đó tháp đồng hồ thị trấn chỉ điểm chuông ban ngày như cũ, đêm xuống thị trấn ngủ yên trong bình yên, không còn tiếng chuông gọi tên ai nữa rồi.",
"Nam giúp bạn cùng lớp đang buồn bã chia sẻ nỗi lòng, cậu bạn cảm ơn Nam rối rít, tình bạn của hai đứa càng thêm gắn bó thân thiết hơn nữa luôn.",
"Mẹ mỉm cười nhìn con trai trưởng thành, bà bảo gia đình là nơi nỗi buồn được chia sẻ và niềm vui được nhân lên gấp bội đấy các con yêu ạ.",
"Cả nhà đi dạo dưới trăng ngắm tháp đồng hồ, tiếng chuông điểm giờ dịu dàng, ai cũng thấy lòng bình yên thanh thản lạ thường trong đêm trăng sáng đẹp tuyệt vời.",
"Linh hứa với anh trai có chuyện buồn sẽ kể ngay, Nam cũng hứa vậy, hai anh em ngoắc tay dưới ánh trăng sáng của thị trấn Mười Ba yên bình.",
"Nỗi buồn nào bạn đang giấu kín trong lòng vậy bạn ơi? Bình luận chia sẻ, biết đâu nói ra rồi đêm nay bạn sẽ ngủ ngon hơn nhiều nhé!"]),
E(317,"Chiếc Chìa Khóa Dưới Thảm","LUẬT: Chìa khóa giấu dưới thảm mở cửa nhà nhưng đóng cửa lòng tin, ai thành thật giao chìa cho người thân giữ sẽ mở được mọi cánh cửa tốt đẹp",[
"Nam giấu chìa khóa nhà dưới thảm cửa như mọi khi, sáng nay thảm bỗng phát sáng, chiếc chìa khóa biến thành màu đen, Linh và Mẹ sững sờ nhìn nhau hoảng hốt.",
"Cả nhà Nam Linh có thói quen giấu chìa khóa dưới thảm cho tiện, hàng xóm ai cũng biết, hôm nay chiếc chìa khóa bỗng thay đổi kỳ lạ vô cùng luôn rồi đấy.",
"Ông Tư giải thích luật Roloc: chìa khóa giấu dưới thảm mở cửa nhà nhưng đóng cửa lòng tin, thành thật giao chìa cho người thân sẽ mở mọi cánh cửa tốt đẹp.",
"Mẹ nhận ra giấu chìa khóa dưới thảm không an toàn, bà giao chìa dự phòng cho Ông Tư giữ, chiếc chìa khóa đen lập tức trở lại màu vàng sáng lấp lánh luôn.",
"Linh giao chìa khóa tủ đồ của mình cho Mẹ giữ hộ, cô bé tin tưởng mẹ hoàn toàn, tủ đồ bỗng mở ra đầy những món đồ kỷ niệm đẹp đẽ của gia đình.",
"Nam giao chìa khóa hộp bí mật của mình cho Linh, hai anh em tin tưởng nhau tuyệt đối, hộp mở ra chứa đầy thư tay và ảnh kỷ niệm của hai đứa nhỏ.",
"Ông Tư nhắc luật lần hai: lòng tin là chiếc chìa khóa quý nhất, giấu giếm sẽ đóng mọi cánh cửa, thành thật sẽ mở ra những điều tốt đẹp nhất đời người.",
"Hàng xóm học theo không giấu chìa khóa dưới thảm nữa, họ giao chìa dự phòng cho người thân tin cậy, thị trấn Mười Ba an toàn hơn hẳn từ ngày hôm ấy.",
"Một ông cụ giao chìa khóa nhà cho con trai giữ, hai cha con hòa thuận trở lại sau nhiều năm xa cách, cánh cửa tình thân mở ra ấm áp vô cùng luôn.",
"Cả nhà làm lại ổ khóa mới an toàn hơn, mỗi người giữ một chiếc chìa, ai cũng có trách nhiệm với ngôi nhà chung của gia đình mình từ nay về sau.",
"Nam học bài học lòng tin và trách nhiệm, cậu giữ chìa khóa nhà cẩn thận không để mất, Mẹ khen con trai đã trưởng thành hơn rất nhiều rồi đấy nhé mọi người.",
"Linh vẽ chiếc chìa khóa vàng tặng Mẹ, bức tranh nhắc cả nhà lòng tin mở mọi cánh cửa, bà treo tranh ngay cạnh cửa ra vào của ngôi nhà nhỏ ấm cúng.",
"Mẹ mỉm cười nhìn hai con biết tin tưởng nhau, bà bảo nhà không chỉ có khóa cửa mà còn có khóa lòng tin giữ gia đình gắn bó với nhau mãi mãi.",
"Ông Tư ghi luật chiếc chìa khóa dưới thảm vào sổ, dặn hai cháu đừng giấu giếm điều quan trọng ở nơi ai cũng biết, hãy giao cho người tin cậy nhất nhé.",
"Từ đó thị trấn Mười Ba không nhà nào giấu chìa khóa dưới thảm nữa, trộm cắp cũng biến mất, thị trấn bình yên an toàn nhất vùng này luôn rồi đấy nhé mọi người.",
"Nam giúp hàng xóm lắp ổ khóa mới, cậu được mọi người khen ngợi, lòng cậu vui như mở được cánh cửa tốt đẹp nhất trong cuộc đời mình vậy đó luôn rồi nhé.",
"Cả nhà ăn cơm tối kể chuyện chiếc chìa khóa đen, ai cũng cười vui vì bài học kỳ lạ mà quý giá của thị trấn Mười Ba nhỏ bé yên bình này luôn.",
"Linh hứa sẽ giữ chìa khóa nhà cẩn thận, Nam cũng hứa vậy, hai anh em đeo chìa khóa vào móc khóa hình ngôi sao giống nhau thật đáng yêu vô cùng luôn rồi.",
"Mẹ ôm hai con bảo lòng tin của các con là chìa khóa mở trái tim mẹ mỗi ngày, cả nhà cười hạnh phúc bên nhau trong căn nhà nhỏ ấm áp yêu thương.",
"Bạn có đang giấu chìa khóa dưới thảm nhà mình không vậy? Bình luận thói quen của bạn và người bạn tin cậy nhất để giao chìa nhé mọi người ơi!"]),
E(318,"Một Chỗ Trống Trong Bữa Cơm","LUẬT: Chỗ trống trong bữa cơm dành cho người vắng mặt, ai nhớ thương và để phần cơm, người ấy sẽ sớm trở về đoàn tụ cùng gia đình mình",[
"Bữa cơm tối nay bàn ăn có một chỗ trống, bát cơm để phần bốc khói thơm, Nam Linh và Mẹ nhìn chỗ trống mà nhớ người cha đi làm xa vô cùng.",
"Cha của Nam và Linh đi làm xa nhiều tháng chưa về, mỗi bữa cơm Mẹ vẫn dọn thêm một chỗ trống và để phần cơm cho cha như thói quen cũ.",
"Ông Tư giải thích luật Roloc: chỗ trống trong bữa cơm dành cho người vắng mặt, nhớ thương để phần cơm, người ấy sẽ sớm trở về đoàn tụ cùng gia đình mình.",
"Linh viết thư cho cha kể chuyện nhà, cô đặt thư cạnh bát cơm để phần, kỳ lạ là bát cơm vơi đi một chút như có người ăn thật vậy đó.",
"Nam kể chuyện trường lớp cho chỗ trống nghe như cha đang ngồi đó, tiếng cười khẽ vang lên quanh bàn ăn làm cả nhà xúc động rơi nước mắt luôn rồi.",
"Mẹ nấu món cha thích nhất để phần, hương thơm lan khắp nhà, bà tin cha ở xa cũng ngửi thấy mùi cơm nhà và nhớ đường về với gia đình mình.",
"Ông Tư nhắc luật lần hai: tình nhớ thương là sợi dây nối người xa nhà, chỗ trống trong bữa cơm là lời gọi yêu thương mạnh mẽ nhất trên đời này đấy.",
"Hàng xóm cũng để chỗ trống cho người thân đi xa, thị trấn Mười Ba buổi tối đầy những bữa cơm nhớ thương ấm áp, ai cũng mong người thân sớm trở về nhà.",
"Một bà cụ để chỗ trống cho con gái lấy chồng xa, tuần sau con gái bà bất ngờ về thăm, hai mẹ con ôm nhau khóc mừng trong bữa cơm đoàn tụ ấm áp.",
"Điện thoại reo vang, cha gọi về báo tin sắp được về nhà, cả nhà reo hò vui mừng, chỗ trống trong bữa cơm sắp có người ngồi thật rồi đấy nhé mọi người.",
"Ngày cha về, cả nhà ra bến xe đón, Linh chạy ôm cha khóc nức nở, Nam xách hành lý phụ cha, Mẹ mỉm cười hạnh phúc ngập tràn trong lòng mình luôn.",
"Bữa cơm đoàn tụ tối hôm ấy ngon nhất từ trước đến nay, chỗ trống đã có cha ngồi, cả nhà kể nhau nghe bao chuyện xa cách nhớ thương những tháng ngày qua.",
"Cha kể ở xa mỗi tối đều nhớ bữa cơm nhà, như có sợi dây vô hình kéo ông về, ông quyết định xin về làm gần nhà để ở bên gia đình mình.",
"Cả nhà chụp ảnh bên bàn ăn đầy đủ thành viên, bức ảnh treo ở phòng khách, ai nhìn cũng thấy hạnh phúc ấm áp của gia đình nhỏ này luôn rồi đấy nhé.",
"Ông Tư ghi luật chỗ trống bữa cơm vào sổ, dặn hai cháu nhớ thương người vắng mặt là cách giữ họ luôn ở trong trái tim gia đình mình mãi mãi nhé.",
"Từ đó thị trấn Mười Ba nhà nào có người đi xa cũng để chỗ trống trong bữa cơm, nhiều người thân lần lượt trở về đoàn tụ kỳ diệu vô cùng luôn rồi đấy.",
"Linh vẽ bàn ăn đầy đủ gia đình tặng cha, bức tranh treo cạnh ảnh chụp, cha nhìn tranh mỉm cười bảo sẽ không đi xa nữa đâu các con yêu của cha.",
"Mẹ nấu bữa cơm ngon đãi cả nhà mừng đoàn tụ, Ông Tư cũng được mời, bữa cơm hôm ấy đầy tiếng cười hạnh phúc của những người yêu thương nhau thật lòng nhất.",
"Nam hứa lớn lên sẽ ở gần gia đình, không để bữa cơm nhà có chỗ trống nữa, cả nhà vỗ tay cười vui bên bàn ăn ấm áp tối hôm ấy luôn rồi.",
"Người thân nào của bạn đang ở xa chưa về nhà vậy? Bình luận tên người ấy và món ăn bạn muốn để phần cho họ nhé mọi người thân mến ơi!"]),
E(319,"Cuốn Sổ Không Ai Muốn Mở","LUẬT: Cuốn sổ ghi những điều chưa dám đối mặt, ai dám mở và đọc trang của mình sẽ giải quyết được việc khó nhất, trốn tránh sổ sẽ dày thêm",[
"Cuốn sổ đen trên kệ sách bỗng tự lật trang kêu sột soạt, Nam Linh và Mẹ đứng sững nhìn nhau, Ông Tư vội chạy đến căn nhà nhỏ ngay lập tức luôn.",
"Cuốn sổ này xuất hiện trong nhà từ bao giờ không ai nhớ, bìa sổ ghi dòng chữ những điều chưa dám đối mặt bằng mực đỏ thẫm đáng sợ vô cùng luôn rồi đấy.",
"Ông Tư giải thích luật Roloc: cuốn sổ ghi điều chưa dám đối mặt, dám mở đọc trang của mình sẽ giải quyết việc khó nhất, trốn tránh sổ sẽ dày thêm mãi.",
"Nam mở trang của mình, sổ ghi cậu sợ thi rớt và chưa dám ôn bài, cậu đỏ mặt nhận ra đó đúng là điều mình trốn tránh bấy lâu nay rồi đấy nhé.",
"Linh mở trang của mình, sổ ghi cô sợ nói trước đám đông, cô bé run run nhưng quyết tâm đối mặt với nỗi sợ của mình từ hôm nay luôn rồi đấy nhé mọi người.",
"Mẹ mở trang của mình, sổ ghi bà sợ tuổi già và bệnh tật, bà mỉm cười bảo sợ thì càng phải sống khỏe mạnh vui vẻ mỗi ngày bên con cháu mình thôi.",
"Ông Tư nhắc luật lần hai: điều chưa dám đối mặt càng trốn càng lớn, đối mặt rồi nó nhỏ lại và giải quyết được dễ dàng hơn nhiều đấy các cháu yêu quý ạ.",
"Nam bắt đầu ôn bài chăm chỉ mỗi tối, nỗi sợ thi rớt dần biến mất, trang sổ của cậu mờ đi rồi trống trơn như chưa từng ghi gì cả luôn rồi đấy nhé.",
"Linh tập nói trước gương rồi trước lớp, cô bé tự tin dần lên, trang sổ của cô cũng trống trơn, nỗi sợ đám đông biến mất lúc nào không hay luôn rồi.",
"Mẹ đi khám sức khỏe định kỳ và tập thể dục mỗi sáng, bà khỏe mạnh vui vẻ, trang sổ của bà trống trơn, cả nhà mừng cho bà vô cùng luôn rồi đấy nhé.",
"Hàng xóm nghe chuyện cuốn sổ, ai cũng dám đối mặt việc khó của mình, thị trấn Mười Ba giải quyết được bao việc tồn đọng nhiều năm chỉ trong một tuần lễ thôi.",
"Một người đàn ông dám mở sổ đọc trang nợ nần của mình, ông lên kế hoạch trả nợ dần, cuộc sống của ông nhẹ nhõm hơn hẳn từ ngày hôm ấy luôn rồi đấy.",
"Cuốn sổ đen mỏng dần rồi biến mất khỏi kệ sách, cả nhà nhìn nhau nhẹ nhõm, bài học đối mặt nỗi sợ đã thấm vào lòng mỗi người sâu sắc vô cùng luôn rồi.",
"Nam thi đỗ điểm cao nhờ ôn bài chăm chỉ, Linh thuyết trình trước lớp được vỗ tay khen ngợi, Mẹ khỏe mạnh hồng hào, cả nhà ăn mừng vui vẻ bên nhau luôn nhé.",
"Ông Tư ghi luật cuốn sổ không ai muốn mở vào sổ tay của ông, dặn hai cháu việc khó nhất thường là việc quan trọng nhất cần đối mặt đầu tiên đấy nhé.",
"Từ đó thị trấn Mười Ba không ai trốn tránh việc khó nữa, ai cũng đối mặt và giải quyết từng việc một, thị trấn phát triển thịnh vượng hơn hẳn trước đây nhiều luôn.",
"Linh vẽ cuốn sổ đen biến mất tặng anh trai, bức tranh nhắc hai anh em dũng cảm đối mặt mọi thử thách trong cuộc sống phía trước của mình luôn luôn nhé mọi người.",
"Mẹ mỉm cười nhìn hai con trưởng thành dũng cảm, bà bảo đối mặt nỗi sợ là bước đầu tiên của thành công đấy các con yêu quý của mẹ ạ nhé các con.",
"Nam hứa sẽ không trốn tránh việc khó nữa, Linh cũng hứa vậy, hai anh em ngoắc tay quyết tâm bên kệ sách nơi cuốn sổ từng xuất hiện kỳ lạ hôm ấy.",
"Việc khó nào bạn đang trốn tránh chưa dám đối mặt vậy? Bình luận việc ấy và bước đầu tiên bạn sẽ làm hôm nay nhé mọi người thân mến ơi!"]),
E(320,"Lời Hứa Trước Cửa Nhà","LUẬT: Lời hứa nói trước cửa nhà sẽ được ngôi nhà ghi nhớ, giữ lời hứa nhà sẽ ấm áp may mắn, thất hứa cửa nhà sẽ lạnh lẽo đóng chặt lại",[
"Nam hứa với Linh trước cửa nhà sẽ dạy em đi xe đạp cuối tuần, cánh cửa bỗng phát sáng ấm áp, Mẹ và Ông Tư mỉm cười nhìn hai anh em nhỏ.",
"Sáng nay Nam hứa nhiều điều trước cửa nhà, ngôi nhà như lắng nghe từng lời, ánh sáng vàng lan khắp hiên nhà ấm cúng lạ thường vô cùng luôn rồi đấy nhé mọi người.",
"Ông Tư giải thích luật Roloc: lời hứa trước cửa nhà được ngôi nhà ghi nhớ, giữ lời nhà ấm áp may mắn, thất hứa cửa nhà lạnh lẽo đóng chặt lại không mở.",
"Cuối tuần Nam giữ lời dạy Linh đi xe đạp cả buổi sáng, cô bé đi được xe một mình reo hò vui mừng, cánh cửa nhà mở ra đón gió mát lành trong lành.",
"Mẹ hứa nấu món ngon cho cả nhà chủ nhật, bà giữ lời nấu bữa tiệc nhỏ ấm cúng, ngôi nhà sáng đèn vàng hạnh phúc suốt buổi tối hôm ấy luôn rồi đấy nhé.",
"Linh hứa phụ Mẹ dọn nhà mỗi tuần, cô bé giữ lời chăm chỉ, căn nhà sạch đẹp thơm tho, ai đến chơi cũng khen ngợi gia đình nhỏ này hết lời luôn rồi.",
"Ông Tư nhắc luật lần hai: lời hứa là món nợ danh dự, giữ lời hứa với người thân là giữ ấm ngôi nhà và trái tim của chính mình đấy các cháu yêu quý.",
"Hàng xóm học theo giữ lời hứa trước cửa nhà, thị trấn Mười Ba trở thành nơi chữ tín nhất vùng, ai hứa gì cũng làm đúng hẹn không sai một ngày nào cả.",
"Một cậu bé thất hứa với mẹ, cửa nhà cậu đóng chặt lạnh lẽo, cậu xin lỗi và giữ lời hứa mới, cánh cửa mở ra ấm áp trở lại như ban đầu luôn rồi.",
"Cả nhà viết lời hứa của mình lên bảng nhỏ treo cạnh cửa, mỗi ngày nhìn bảng nhắc nhau giữ lời, ngôi nhà ngày càng ấm áp may mắn hơn hẳn trước đây nhiều.",
"Nam hứa học chăm chỉ và giữ lời, kết quả học tập tiến bộ rõ rệt, Mẹ khen con trai, cánh cửa nhà phát sáng mừng cho cậu bé ngoan ngoãn chăm chỉ ấy luôn.",
"Linh hứa tập đàn mỗi ngày và giữ lời, tiếng đàn vang khắp nhà êm dịu, hàng xóm đi qua dừng lại nghe mà lòng nhẹ nhàng thanh thản lạ thường vô cùng luôn rồi.",
"Cha hứa ở bên gia đình nhiều hơn và giữ lời, bữa cơm nhà luôn đầy đủ tiếng cười, ngôi nhà nhỏ hạnh phúc nhất thị trấn Mười Ba yên bình này luôn rồi đấy.",
"Ông Tư ghi luật lời hứa trước cửa nhà vào sổ, dặn hai cháu hứa ít thôi nhưng giữ lời thật chắc, chữ tín quý hơn vàng bạc châu báu trên đời này nhiều.",
"Từ đó thị trấn Mười Ba nổi tiếng là nơi ai cũng giữ lời hứa, khách phương xa đến thăm học được bài học chữ tín quý giá cho cuộc sống của mình sau này.",
"Linh vẽ cánh cửa nhà phát sáng tặng Mẹ, bức tranh treo ở phòng khách nhắc cả nhà giữ lời hứa với nhau mỗi ngày trong cuộc sống ấm áp yêu thương này luôn nhé.",
"Mẹ mỉm cười nhìn hai con biết giữ lời, bà bảo ngôi nhà ấm áp nhất là ngôi nhà đầy lời hứa được giữ trọn vẹn đấy các con yêu quý của mẹ ạ nhé.",
"Nam và Linh hứa với nhau sẽ luôn giữ lời với gia đình, hai anh em ngoắc tay trước cửa nhà, cánh cửa phát sáng như chứng giám lời hứa đẹp đẽ ấy luôn.",
"Cả nhà ăn cơm tối kể chuyện lời hứa, ai cũng hạnh phúc vì giữ được lời với nhau, ngôi nhà nhỏ sáng đèn vàng ấm áp suốt đêm dài yên bình ấy luôn rồi.",
"Lời hứa nào bạn muốn giữ trọn vẹn nhất từ hôm nay? Bình luận lời hứa ấy trước cửa nhà của bạn cho mọi người cùng chứng kiến nhé bạn ơi!"]),
]
PADFIX={311:0.45,312:0.4,313:0.4,314:0.35,315:0.3,316:0.3,317:0.25,318:0.25,319:0.2,320:0.15}
for eid,title,rule,raw in EPS:
 assert len(raw)==20,(eid,len(raw))
 slug=f"{eid}_{slugify(title)}"
 scenes=[]
 for i,(env,codes,narr) in enumerate(raw,1):
  w=len(narr.split())
  if w<25: narr=narr+' '+PAD[25-w]
  if len(narr.split())>30: narr=' '.join(narr.split()[:30]).rstrip(',;')+'.'
  chars=[]
  for j,code in enumerate(codes):
   x,z,ry=POS[j%4]
   act='point' if i%4==1 and j==0 else 'wave' if i==20 and j==0 else 'idle'
   c={"who":WHO[code],"x":x,"z":z,"ry":ry,"expr":exprs(i,len(codes))[j],"action":act}
   if act in ("point","wave"): c.update(at=0.25,span=0.5)
   chars.append(c)
  sub=re.split(r'[.:,]',narr)[0][:42].strip()
  sc={"id":f"s{i:02d}","env":env,"narration":narr,"subtitle":sub.title(),
      "chars":chars,"autoShots":True,"shotLen":1.6,"pad":PADFIX.get(eid,0.5),
      "sfx":[{"name":'sting' if i in (1,3,17,18) else 'whoosh' if i%3==0 else 'ding',"at_frac":0.55}]}
  if env in ('market','street_day','supermarket','bus_stop'): sc["props"]={"crowd":6}
  if env=='forest': sc["props"]={"dusk":True}
  if i==1: sc["ruleCard"]=rule[:90]
  scenes.append(sc)
 ep={"id":str(eid),"slug":slug,"title":title,"hook":scenes[0]["subtitle"].upper(),"rule":rule,"scenes":scenes}
 json.dump(ep,open(os.path.join(ROOT,'episodes',f'{eid}.json'),'w'),ensure_ascii=False,indent=1)
 md=[f"# {eid} — {title}\n\n- Slug: `{slug}`\n- Hook: {ep['hook']}\n- Luật: {rule}\n- Số cảnh: 20\n- Cast: Nam tóc xanh, Linh tóc hồng, Mẹ, Ông Tư\n"]
 for i,sc in enumerate(scenes,1):
  md.append(f"\n## Cảnh {i} — {sc['env']}\n- Nhân vật: "+", ".join(f"{c['who']}({c['expr']}/{c['action']})" for c in sc['chars'])+f"\n- Thoại TTS: {sc['narration']}\n- Phụ đề: {sc['subtitle']}\n")
 os.makedirs("/home/hatch/workspace/youtube-roblox/Scripts_Archive",exist_ok=True)
 open(f"/home/hatch/workspace/youtube-roblox/Scripts_Archive/{slug}.md",'w').write(''.join(md))
 words=[len(s['narration'].split()) for s in scenes]
 print(eid,slug,'words/scene',min(words),'-',max(words),'avg',round(sum(words)/20,1))
