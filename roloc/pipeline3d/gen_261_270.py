#!/usr/bin/env python3
# Convert 261-270 Roloc (10 new rules, self-created)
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
E(261,"Con Đường Dài Ra Vô Tận","LUẬT: Đường dài ra khi đi một mình vội vã, đi cùng nhau và chờ đợi đường sẽ ngắn lại",[
"Nam chạy mãi trên con đường trước nhà, cổng nhà phía sau càng lúc càng xa, Linh hét gọi mà tiếng vọng mất hút.",
"Sáng nay Nam dậy muộn, vội xách cặp chạy đến trường, nhưng con đường quen thuộc bỗng dài ra không thấy điểm cuối đâu.",
"Ông Tư giải thích luật Roloc: đường dài ra khi đi một mình vội vã, đi cùng nhau chậm rãi đường sẽ ngắn lại.",
"Linh chạy theo anh trai, vừa nắm được tay Nam, mặt đường phía trước lập tức co ngắn lại thấy rõ bằng mắt thường luôn.",
"Mẹ đứng ở cổng gọi hai con quay về ăn sáng, nhưng mỗi bước Nam chạy nhanh, khoảng cách lại giãn ra thêm nữa.",
"Nam càng hoảng càng chạy nhanh hơn, những cột đèn hai bên đường nhân lên thành hàng dài vô tận không đếm xuể được nữa.",
"Ông Tư nhắc lại luật lần hai: con đường này ăn sự vội vã, ai càng hấp tấp càng bị nó giữ lại lâu hơn.",
"Linh giữ chặt tay Nam, bắt anh đi chậm từng bước, đếm nhịp thở cùng nhau giữa con đường dài hun hút vắng lặng ấy.",
"Mẹ mang theo hộp cơm đi bộ thong thả đến chỗ hai con, kỳ lạ là bà đến nơi rất nhanh dù đi chậm rãi.",
"Nam nhận ra Mẹ không hề vội, bà vừa đi vừa mỉm cười, con đường dưới chân bà ngắn lại như một dải lụa mềm.",
"Ông Tư đi sau cùng chống gậy thong dong, mỗi bước của ông lại làm một cột đèn biến mất khỏi hàng dài vô tận kia.",
"Cả nhà nắm tay nhau đi thành hàng ngang, con đường bắt đầu co lại, mái trường hiện ra phía cuối đường trong nắng sớm mai.",
"Nhưng chuông trường sắp reo, Nam lại sốt ruột muốn buông tay chạy trước, mặt đường lập tức rung lên giãn dài ra thêm một đoạn.",
"Linh siết chặt tay anh, bảo chậm một phút còn hơn lạc đường cả buổi sáng, Mẹ gật đầu đồng ý với con gái mình ngay.",
"Nam hít thở sâu, chấp nhận đi cùng cả nhà, lạ thay bước chân bỗng nhẹ hơn và đích đến gần lại rất nhanh chóng luôn.",
"Giữa đường họ gặp một cậu bé cũng đang lạc vì chạy vội, cả nhà mời cậu nắm tay đi cùng cho đỡ sợ hãi.",
"Hàng người dài thêm, con đường co lại nhanh hơn nữa, nhưng sương mù bất ngờ kéo đến che mất cổng trường phía trước mặt họ.",
"Cả nhà cùng đếm bước thành tiếng, không ai buông tay, sương mù tan dần và cổng trường hiện ra ngay trước mắt mọi người rồi.",
"Nam đến trường vừa kịp giờ, cậu bé kia cũng vậy, con đường sau lưng trở lại bình thường như chưa từng dài ra.",
"Khi vội vã, bạn thường chạy một mình hay chờ người thân đi cùng? Bình luận lựa chọn của bạn cho mọi người biết nhé!"]),
E(262,"Chiếc Đồng Hồ Chạy Ngược","LUẬT: Đồng hồ chạy ngược lấy đi một ký ức mỗi giờ, chỉ dừng khi ai đó nói lời cảm ơn thật lòng",[
"Nam nhìn chiếc đồng hồ treo tường quay ngược điên cuồng, bỗng quên mất hôm nay mình định làm gì, Linh hoảng hốt gọi tên anh.",
"Trong kho cũ, Linh tìm thấy chiếc đồng hồ gỗ cổ, kim giây của nó chạy ngược chiều dù pin đã hết từ lâu rồi.",
"Ông Tư cảnh báo luật Roloc: đồng hồ chạy ngược lấy đi một ký ức mỗi giờ, chỉ dừng khi nghe lời cảm ơn thật lòng.",
"Mẹ treo đồng hồ lên tường phòng khách, lập tức quên mất mình vừa định nấu món gì cho bữa cơm tối nay của cả nhà.",
"Nam cười trêu Mẹ đãng trí, nhưng vài phút sau cậu quên luôn bài tập về nhà để ở đâu trong chiếc cặp sách của mình.",
"Linh ghi lại mọi việc vào sổ tay, sợ chiếc đồng hồ sẽ lấy mất những ký ức quan trọng của cả gia đình mình nữa.",
"Ông Tư nhắc luật lần hai: đồng hồ ăn những ký ức không được trân trọng, càng vô tâm càng quên nhanh hơn nữa đấy nhé.",
"Mẹ nhớ lại bữa cơm hôm qua cả nhà cười rất vui, bà nói cảm ơn hai con, kim đồng hồ lập tức chậm lại một chút.",
"Nam cảm ơn Linh vì đã nhắc bài cho mình, chiếc đồng hồ kêu tích tắc nhẹ rồi kim giây quay chậm hơn trước rõ rệt.",
"Linh cảm ơn Ông Tư vì những câu chuyện xưa, ông mỉm cười, kim phút của đồng hồ gần như đứng yên không chạy ngược nữa.",
"Nhưng đêm xuống, đồng hồ lại chạy ngược nhanh hơn, Nam tỉnh dậy quên mất tên người bạn thân nhất của mình là ai luôn.",
"Cả nhà ngồi quanh bàn, lần lượt kể những kỷ niệm đẹp và nói lời cảm ơn nhau thật lòng trong ánh đèn vàng ấm áp.",
"Mẹ cảm ơn Ông Tư đã chăm sóc gia đình bao năm, nước mắt bà rơi, kim đồng hồ rung lên rồi chậm dần lại hẳn.",
"Linh cảm ơn Mẹ vì những bữa cơm ngon, Nam cảm ơn Linh vì luôn ở bên anh mỗi khi anh gặp chuyện buồn phiền.",
"Ông Tư cảm ơn cả nhà đã cho ông một mái ấm, chiếc đồng hồ bỗng phát ra tiếng chuông trong trẻo như đang mỉm cười vậy.",
"Kim đồng hồ quay một vòng cuối cùng rồi chạy đúng chiều trở lại, những ký ức đã mất ùa về trong đầu mọi người rõ ràng.",
"Nhưng một ký ức vẫn chưa trở lại, Nam không nhớ mình đã giấu chiếc chìa khóa dự phòng ở đâu trong căn nhà này nữa.",
"Linh mỉm cười nói cảm ơn anh vì luôn bảo vệ em, ngay lập tức Nam nhớ ra chìa khóa nằm dưới chậu cây trước hiên.",
"Chiếc đồng hồ được treo lại bình thường, từ đó cả nhà tập nói cảm ơn nhau mỗi ngày trước bữa cơm tối ấm cúng vui.",
"Hôm nay bạn muốn nói lời cảm ơn thật lòng với ai nhất? Bình luận tên người ấy để gửi lời cảm ơn nhé!"]),
E(263,"Những Chiếc Bóng Không Ngủ","LUẬT: Bóng không ngủ sẽ đi chơi ban đêm, sáng phải trở về đúng chủ nếu không chủ sẽ mệt mỏi cả ngày",[
"Nam tỉnh dậy mệt rã rời dù ngủ đủ tám tiếng, Linh chỉ xuống sàn nhà: bóng của anh đang ngáp dài thật to.",
"Đêm qua, Linh thấy bóng của Nam tự đứng dậy khỏi giường, mở cửa phòng đi ra ngoài trong lúc anh ngủ say sưa.",
"Ông Tư giải thích luật Roloc: bóng không ngủ sẽ đi chơi ban đêm, sáng phải về đúng chủ nếu không chủ mệt cả ngày.",
"Mẹ kiểm tra bóng của mình dưới nắng sớm, bóng của bà cũng đang dụi mắt như vừa thức trắng một đêm dài mệt mỏi.",
"Nam ngáp liên tục trong bữa sáng, bóng của cậu nằm dài trên sàn, thỉnh thoảng còn cựa mình như đang ngủ bù ngon lành.",
"Linh hỏi bóng của mình đêm qua đi đâu, cái bóng chỉ tay về phía công viên, nơi có vòng quay ngựa gỗ sáng đèn.",
"Ông Tư nhắc luật lần hai: bóng đi chơi vì ban ngày chủ nhân quá bận rộn, không cho nó một phút nghỉ ngơi nào cả.",
"Mẹ nhận ra cả nhà dạo này làm việc quá sức, tối nào cũng thức khuya, đến cái bóng cũng muốn trốn đi chơi riêng.",
"Nam quyết định tối nay ngủ sớm, tắt điện thoại trước mười giờ, để bóng của mình được nghỉ ngơi thật sự cùng chủ nhân của nó.",
"Linh pha sữa ấm cho cả nhà, Mẹ tắt tivi sớm, Ông Tư kể chuyện nhẹ nhàng ru mọi người vào giấc ngủ yên bình.",
"Đêm đó, những chiếc bóng vẫn lén đứng dậy, nhưng chúng chỉ ngồi quanh bàn uống trà tưởng tượng rồi quay về giường ngủ sớm.",
"Sáng hôm sau Nam tỉnh dậy khỏe khoắn lạ thường, bóng của cậu đứng thẳng thớm, vươn vai đầy năng lượng dưới ánh nắng ban mai.",
"Mẹ cũng thấy người nhẹ nhõm hơn, bà quyết định cả nhà sẽ giữ giờ ngủ sớm như một luật mới của gia đình mình.",
"Linh vẽ lịch ngủ dán lên tủ lạnh, ai thức khuya quá giờ sẽ phải rửa bát sáng hôm sau cho cả nhà cùng ăn.",
"Ông Tư cười bảo cái bóng dạy con người bài học nghỉ ngơi, điều mà người lớn hay quên nhất trong cuộc sống bận rộn này.",
"Một tối Nam lại định thức khuya chơi game, bóng của cậu tự tắt màn hình rồi chỉ tay về phía chiếc giường đang chờ sẵn.",
"Nam bật cười tắt máy đi ngủ, Linh ở phòng bên cũng tắt đèn sớm, cả căn nhà chìm vào yên tĩnh dễ chịu vô cùng.",
"Đêm ấy những chiếc bóng ngủ ngon lành dưới giường chủ nhân, không còn lang thang khắp thị trấn Mười Ba như trước nữa rồi.",
"Sáng dậy cả nhà ăn sáng vui vẻ, ai cũng khỏe khoắn, Mẹ khen giấc ngủ sớm là món quà quý nhất cho sức khỏe mình.",
"Bạn thường ngủ lúc mấy giờ mỗi tối? Bình luận giờ ngủ của bạn, xem ai là cú đêm chính hiệu nhất nhé!"]),
E(264,"Cơn Mưa Không Rơi Xuống","LUẬT: Mưa treo lơ lửng khi thị trấn buồn bã, chỉ rơi xuống khi ai đó thật lòng tha thứ cho người khác",[
"Nam ngước nhìn hàng nghìn giọt mưa treo lơ lửng giữa trời, Linh đưa tay chạm thử, giọt nước lạnh buốt không hề rơi xuống đất.",
"Sáng nay mây đen kéo đến thị trấn Mười Ba, nhưng mưa chỉ dừng lại giữa không trung, không một giọt nào chạm đất cả.",
"Ông Tư giải thích luật Roloc: mưa treo lơ lửng khi thị trấn buồn bã, chỉ rơi khi ai đó thật lòng tha thứ cho người khác.",
"Mẹ nhìn những giọt mưa lấp lánh như pha lê treo trên mái nhà, bà nhớ mình đang giận một người bạn cũ rất lâu rồi.",
"Linh giận Nam vì hôm qua anh trêu cô trước lớp, cô khoanh tay quay mặt đi, những giọt mưa trên đầu cô đóng băng lại.",
"Nam cũng giận Linh vì cô mách Mẹ chuyện cậu chơi game khuya, hai anh em không ai chịu nói với ai câu nào cả.",
"Ông Tư nhắc luật lần hai: mưa không rơi được vì lòng người còn nặng, tha thứ là cách duy nhất để trời được khóc.",
"Cây cối trong vườn bắt đầu héo vì thiếu nước, Mẹ tưới bằng nước máy nhưng lá vẫn rũ xuống buồn bã không tươi lại được.",
"Linh nhìn chậu hoa mình trồng đang héo dần, cô bắt đầu thấy giận dỗi anh trai thật chẳng đáng chút nào nữa cả đâu.",
"Nam lặng lẽ sửa lại chiếc xe đạp cho Linh, không nói gì, những giọt mưa trên đầu cậu bắt đầu rung rinh nhẹ nhàng hơn.",
"Mẹ gọi điện cho người bạn cũ, nói lời xin lỗi vì hiểu lầm năm xưa, vài giọt mưa đầu tiên rơi xuống mái hiên nhà.",
"Linh hít một hơi sâu, quay sang nói với Nam rằng cô tha thứ cho anh, mưa trên đầu cô rơi xuống rào rào mát lạnh.",
"Nam cũng xin lỗi Linh thật lòng, hứa không trêu em trước lớp nữa, cơn mưa bắt đầu rơi khắp khu vườn xanh mát rượi.",
"Ông Tư đứng dưới hiên mỉm cười, bảo trời mưa được rồi thì lòng người cũng nhẹ đi, cây cối sẽ xanh tươi trở lại thôi.",
"Cả nhà chạy ra sân tắm mưa như trẻ con, cười vang khắp xóm, những giọt mưa cuối cùng rơi xuống đất ấm áp hiền hòa.",
"Hàng xóm cũng lần lượt làm hòa với nhau, cơn mưa lan khắp thị trấn, rửa trôi bụi bặm và cả những giận hờn cũ kỹ.",
"Mẹ nấu chè đậu xanh đãi cả nhà sau cơn mưa, Linh và Nam lại cười nói thân thiết như chưa từng giận nhau vậy.",
"Vườn cây xanh tươi trở lại sau một đêm, chậu hoa của Linh nở bung rực rỡ dưới nắng sớm trong lành mát mẻ vô cùng.",
"Ông Tư ghi luật mưa vào cuốn sổ tay của mình, dặn hai cháu giận ai cũng đừng giữ quá một đêm dài nhé.",
"Bạn đang giận ai mà chưa tha thứ được không? Bình luận điều bạn muốn nói với người ấy ngay hôm nay nhé!"]),
E(265,"Ngôi Nhà Không Có Lối Ra","LUẬT: Nhà không có lối ra khi mọi người giấu nỗi sợ, nói thật nỗi sợ của mình cửa sẽ hiện ra",[
"Nam mở cửa chính bước ra, nhưng lại quay vào đúng phòng khách, Linh và Mẹ nhìn nhau hoảng hốt không hiểu chuyện gì xảy ra.",
"Sáng nay cả nhà dậy sớm đi chợ, nhưng mọi cánh cửa trong nhà đều dẫn về phòng khách, không lối nào ra được ngoài sân.",
"Ông Tư bình tĩnh giải thích luật Roloc: nhà không có lối ra khi mọi người giấu nỗi sợ, nói thật cửa sẽ hiện ra ngay.",
"Mẹ thử mở cửa sổ trèo ra, nhưng vừa chạm chân xuống đất bà lại đứng giữa phòng khách như chưa từng đi đâu cả vậy.",
"Linh chạy lên lầu mở cửa ban công, bước qua ngưỡng cửa rồi lại thấy mình ở chân cầu thang tầng trệt quen thuộc của nhà.",
"Nam đập mạnh vào tường hét lớn, bức tường chỉ rung nhẹ rồi im lặng, căn nhà như đang chờ đợi điều gì đó từ họ.",
"Ông Tư nhắc luật lần hai: căn nhà này nghe được nỗi sợ giấu kín, càng giấu giếm nó càng khóa chặt mọi lối ra vào.",
"Mẹ ngồi xuống ghế, thừa nhận bà sợ nhất là các con lớn lên rồi rời xa nhà, không còn bữa cơm đông đủ nữa.",
"Một khe sáng nhỏ hiện ra trên bức tường phòng khách, Linh nắm tay Mẹ động viên bà nói tiếp những điều trong lòng mình.",
"Linh thừa nhận cô sợ bị bạn bè bỏ rơi, sợ mình không đủ giỏi như mọi người, khe sáng trên tường rộng thêm một chút nữa.",
"Nam im lặng rất lâu, rồi nói cậu sợ làm Mẹ thất vọng, sợ mình không bảo vệ được em gái khi có chuyện xảy ra.",
"Khe sáng mở thành một cánh cửa mờ ảo, nhưng vẫn chưa đủ rõ để bước qua, còn một người nữa chưa nói thật lòng mình.",
"Ông Tư thở dài thừa nhận ông sợ tuổi già cô đơn, sợ một ngày không còn ai nhớ đến những câu chuyện của ông nữa.",
"Cánh cửa sáng rực hiện ra giữa phòng khách, phía bên kia là sân nhà đầy nắng sớm và tiếng chim hót líu lo vui vẻ.",
"Cả nhà nắm tay nhau bước qua cánh cửa, cảm giác nhẹ nhõm như vừa trút bỏ gánh nặng giấu kín bấy lâu nay trong lòng mình.",
"Mẹ ôm hai con thật chặt ngoài sân, hứa từ nay có chuyện gì cũng nói thật với nhau, không giấu giếm điều gì nữa.",
"Linh pha trà mời Ông Tư, Nam phụ Mẹ xách giỏ đi chợ, buổi sáng trở lại bình thường nhưng lòng ai cũng nhẹ hơn.",
"Ông Tư ghi luật nhà không lối ra vào sổ, bảo nói thật nỗi sợ không làm mình yếu đi mà làm mình mạnh hơn.",
"Từ đó mỗi tối cả nhà dành mười phút kể nhau nghe điều mình lo lắng, căn nhà lúc nào cũng ấm áp sáng đèn vui.",
"Nỗi sợ nào bạn đang giấu kín trong lòng mình bấy lâu nay? Bình luận chia sẻ, biết đâu nói ra sẽ nhẹ lòng hơn nhé!"]),
E(266,"Ngày Mọi Âm Thanh Bị Đánh Cắp","LUẬT: Âm thanh bị đánh cắp khi mọi người nói mà không lắng nghe, chỉ trở lại khi ai đó nghe trọn một câu chuyện",[
"Nam mở miệng hét thật to giữa phòng khách, nhưng không một tiếng nào phát ra, Linh và Mẹ cũng im lặng hoảng hốt nhìn nhau.",
"Sáng nay thị trấn Mười Ba bỗng yên tĩnh lạ thường, tiếng chuông, tiếng xe, tiếng chim đều biến mất không còn dấu vết gì nữa.",
"Ông Tư viết lên giấy giải thích luật Roloc: âm thanh bị đánh cắp khi mọi người nói mà không lắng nghe nhau thật sự nữa.",
"Mẹ gõ mạnh vào nồi cơm, chiếc nồi chỉ rung lên không phát tiếng, bà lo lắng nhìn hai con đang cố nói điều gì đó.",
"Linh viết chữ lên bảng nhỏ: hôm qua cả nhà ai cũng nói chen nhau trong bữa cơm, không ai nghe ai nói hết câu cả.",
"Nam nhớ lại mình đã cắt lời Linh ba lần, Mẹ cũng vừa nấu ăn vừa nghe điện thoại, Ông Tư kể chuyện không ai nghe.",
"Ông Tư viết tiếp luật lần hai: muốn âm thanh trở lại, một người phải lắng nghe trọn vẹn câu chuyện của người khác không ngắt lời.",
"Cả nhà ngồi quanh bàn, Linh viết ra câu chuyện buồn ở trường của mình, mọi người đọc chăm chú không ai chen vào giữa chừng.",
"Mẹ nắm tay Linh an ủi bằng ánh mắt, Nam gật đầu lắng nghe, bỗng tiếng tích tắc đồng hồ vang lên khe khẽ trong phòng khách.",
"Ông Tư kể chuyện xưa bằng giấy viết, hai cháu đọc hết từng dòng, tiếng gió ngoài cửa sổ bắt đầu thổi trở lại nhẹ nhàng.",
"Nam viết lời xin lỗi Linh vì hay cắt lời em, Linh mỉm cười tha thứ, tiếng chim ngoài sân bỗng hót vang trở lại rộn ràng.",
"Mẹ tắt điện thoại, ngồi nghe Ông Tư kể hết câu chuyện thời trẻ, tiếng chuông nhà thờ xa xa vang lên trong trẻo ngân dài.",
"Âm thanh trở lại dần dần khắp thị trấn, tiếng xe, tiếng chợ, tiếng trẻ con cười đùa vang lên như chưa từng biến mất vậy.",
"Nhưng giọng nói của cả nhà vẫn chưa trở lại, Ông Tư viết rằng còn một câu chuyện nữa chưa được lắng nghe trọn vẹn đâu.",
"Mẹ viết ra nỗi lo của bà về công việc, cả nhà đọc hết và ôm bà thật chặt, giọng nói của Mẹ trở lại đầu tiên.",
"Linh nói được trở lại khi Nam nghe hết tâm sự của em, Nam cũng nói được khi Linh lắng nghe anh không chen ngang nữa.",
"Ông Tư là người cuối cùng lấy lại giọng nói, khi cả nhà ngồi nghe ông kể trọn câu chuyện dài nhất của cuộc đời mình.",
"Cả nhà cười vang trong bữa cơm tối, lần này ai nói mọi người cũng lắng nghe đến hết câu rồi mới trả lời lại nhau.",
"Từ đó gia đình đặt luật mới: một người nói, cả nhà nghe, không điện thoại trên bàn ăn vào mỗi buổi tối nữa rồi.",
"Bạn có hay bị người khác cắt lời khi đang nói không? Bình luận cảm giác của bạn cho mọi người cùng chia sẻ nhé!"]),
E(267,"Chiếc Cầu Không Có Bờ Bên Kia","LUẬT: Cầu không có bờ bên kia cho người chỉ nghĩ đến đích, bờ hiện ra khi giúp người khác qua cầu trước",[
"Linh đứng giữa chiếc cầu dài hun hút, phía trước chỉ toàn sương trắng, Nam gọi từ bờ bên này mà cô không quay lại được.",
"Sáng nay chiếc cầu qua sông sau làng bỗng dài ra vô tận, đi mãi không thấy bờ bên kia đâu cả dù trời nắng đẹp.",
"Ông Tư giải thích luật Roloc: cầu không có bờ cho người chỉ nghĩ đến đích, bờ hiện ra khi giúp người khác qua trước.",
"Nam chạy thật nhanh trên cầu muốn sang bờ bên kia mua đồ, nhưng chạy mãi vẫn thấy mình ở giữa cầu không tiến thêm.",
"Mẹ đi chậm rãi dìu một cụ già qua cầu, kỳ lạ là hai người đến bờ bên kia rất nhanh dù bước chân chậm chạp.",
"Linh ngạc nhiên nhìn theo Mẹ, cô thử đi chậm lại nhưng vẫn không thấy bờ, vì trong đầu cô chỉ nghĩ đến việc của mình.",
"Ông Tư nhắc luật lần hai: chiếc cầu đọc được lòng người, ai chỉ nghĩ cho mình sẽ đi mãi không đến nơi cần đến đâu.",
"Nam gặp một em bé khóc giữa cầu vì lạc mẹ, cậu dừng lại dỗ em, bỗng thấy bờ bên kia hiện ra gần hơn trước.",
"Linh thấy một bác nông dân gánh nặng đang mệt, cô chạy đến phụ đỡ một bên, con đường phía trước lập tức ngắn lại rõ rệt.",
"Mẹ ở bờ bên kia vẫy tay gọi hai con, bảo cứ giúp người khác trước, đích đến sẽ tự tìm đến với mình thôi mà.",
"Nam cõng em bé trên lưng đi tiếp, Linh đỡ gánh cho bác nông dân, cả hai cùng tiến về phía bờ bên kia nhanh chóng.",
"Giữa cầu sương mù dày đặc kéo đến, mọi người nắm tay nhau đi chậm rãi, không ai bị bỏ lại phía sau trong sương trắng lạnh.",
"Ông Tư đi cuối cùng, ông giúp một người bán hàng đẩy xe qua đoạn cầu dốc, rồi mới thong thả đi tiếp phần đường của mình.",
"Bờ bên kia hiện ra rõ ràng trong nắng, mẹ của em bé chạy đến ôm con khóc mừng, cảm ơn Nam rối rít không ngừng nghỉ.",
"Bác nông dân tặng Linh một giỏ trái cây tươi ngon, bảo lòng tốt của cô đáng quý hơn cả gánh hàng nặng của bác nữa.",
"Cả nhà sang được bờ bên kia an toàn, chiếc cầu sau lưng trở lại bình thường, ngắn ngủi như mọi ngày trong thị trấn nhỏ này.",
"Mẹ mua được đồ cần thiết ở chợ bên kia sông, cả nhà ăn trưa dưới gốc cây lớn, kể nhau nghe chuyện chiếc cầu kỳ lạ.",
"Trên đường về, Nam và Linh chủ động giúp mọi người qua cầu, chuyến về nhanh đến mức cả nhà về nhà trước giờ cơm tối.",
"Ông Tư ghi luật cầu vào sổ tay, dặn hai cháu đích đến đẹp nhất là khi mình không đi một mình trên đường đời.",
"Bạn đã từng giúp ai trên đường mà không cần báo đáp chưa? Bình luận câu chuyện tốt đẹp của bạn cho mọi người nhé!"]),
E(268,"Những Chiếc Hộp Không Được Mở","LUẬT: Hộp không được mở chứa điều người ta chưa sẵn sàng, mở đúng lúc khi đã đủ can đảm đối mặt",[
"Nam cầm chiếc hộp gỗ nhỏ rung lên trong tay, bên trong vang tiếng gọi tên cậu, Linh và Mẹ vội giữ tay cậu lại ngay.",
"Trong kho cũ, cả nhà tìm thấy bốn chiếc hộp gỗ khắc tên từng người, không hộp nào mở được dù dùng hết sức kéo mạnh.",
"Ông Tư cảnh báo luật Roloc: hộp không được mở chứa điều người ta chưa sẵn sàng, mở đúng lúc khi đã đủ can đảm đối mặt.",
"Linh lắc hộp của mình nghe tiếng giấy sột soạt, cô đoán bên trong là bài kiểm tra điểm kém cô giấu Mẹ tuần trước rồi.",
"Mẹ cầm hộp của bà thấy nặng trĩu, bà nhớ mình đang giấu cả nhà chuyện sức khỏe không tốt dạo gần đây của bản thân mình.",
"Nam đoán hộp của cậu chứa chiếc máy chơi game bị tịch thu, cậu vừa muốn mở vừa sợ Mẹ sẽ giận thêm lần nữa mất.",
"Ông Tư cầm hộp của mình rất lâu, ông biết bên trong là bức thư cũ ông chưa dám đọc lại suốt mấy chục năm qua rồi.",
"Cả nhà quyết định không ép ai mở hộp, mỗi người tự quyết định khi nào mình sẵn sàng đối mặt với điều bên trong hộp ấy.",
"Linh là người đầu tiên mở hộp, bên trong đúng là bài kiểm tra điểm kém, cô khóc và xin lỗi Mẹ vì đã giấu giếm.",
"Mẹ ôm Linh an ủi, bảo điểm số không quan trọng bằng sự trung thực, chiếc hộp của Linh tự khép lại rồi biến mất nhẹ nhàng.",
"Nam mở hộp của mình, bên trong không phải máy game mà là tấm ảnh cả nhà, cậu nhận ra mình sợ làm Mẹ buồn nhất.",
"Mẹ hít thở sâu mở hộp của bà, bên trong là kết quả khám sức khỏe, bà nói thật với cả nhà để cùng nhau chăm sóc.",
"Ông Tư mở hộp cuối cùng, bức thư của người bạn cũ hiện ra, ông đọc hết rồi mỉm cười nhẹ nhõm sau bao năm chờ đợi.",
"Bốn chiếc hộp biến mất sau khi được mở đúng lúc, căn kho cũ trở lại bình thường, chỉ còn mùi gỗ thơm thoang thoảng dễ chịu.",
"Cả nhà ngồi uống trà kể nhau nghe cảm giác nhẹ nhõm, hóa ra điều đáng sợ nhất chỉ là lúc chưa dám đối mặt mà thôi.",
"Linh hứa từ nay có chuyện gì cũng nói thật với Mẹ, Nam cũng hứa không giấu giếm điều gì trong lòng mình nữa cả đâu.",
"Mẹ đi khám sức khỏe định kỳ cùng cả nhà, kết quả tốt hơn bà tưởng, mọi người thở phào nhẹ nhõm vui mừng khôn xiết luôn.",
"Ông Tư viết thư trả lời người bạn cũ sau mấy chục năm, hẹn gặp lại nhau uống trà ôn chuyện xưa thật vui vẻ ấm áp.",
"Từ đó gia đình không còn chiếc hộp bí mật nào nữa, mọi chuyện đều được nói ra trong bữa cơm tối ấm cúng mỗi ngày.",
"Điều gì bạn đang chưa sẵn sàng đối mặt trong cuộc sống của mình? Bình luận chia sẻ, biết đâu hôm nay là lúc thích hợp nhé!"]),
E(269,"Thành Phố Không Có Ngày Mai","LUẬT: Thành phố không có ngày mai khi mọi người chỉ lo lắng, ngày mai trở lại khi ai đó gieo một hạt giống hy vọng",[
"Nam nhìn tờ lịch trên tường, ngày mai hoàn toàn trống trơn, Linh và Mẹ cũng không nhớ nổi mai mình định làm gì nữa.",
"Sáng nay thị trấn Mười Ba thức dậy với cảm giác lạ lùng, mọi kế hoạch cho ngày mai đều biến mất khỏi trí nhớ mọi người.",
"Ông Tư giải thích luật Roloc: thành phố không có ngày mai khi mọi người chỉ lo lắng, ngày mai trở lại khi gieo hạt hy vọng.",
"Mẹ lo lắng về hóa đơn, công việc, sức khỏe, bà không nghĩ được điều gì tốt đẹp cho ngày mai của gia đình mình nữa cả.",
"Linh lo về kỳ thi sắp tới, Nam lo về trận bóng cuối tuần, cả nhà chìm trong lo âu không ai cười nổi nữa rồi.",
"Ngoài phố mọi người đi lại thẫn thờ, hàng quán đóng cửa sớm, thị trấn như bị đóng băng trong một ngày không có tương lai.",
"Ông Tư nhắc luật lần hai: ngày mai không tự đến, nó được gieo từ những việc nhỏ tốt đẹp hôm nay của mỗi người chúng ta.",
"Linh lấy hạt giống hoa hướng dương trong ngăn kéo, rủ Nam ra vườn gieo xuống đất dù trời đang âm u buồn bã vô cùng.",
"Nam tưới nước cho hạt giống, Mẹ ngồi bên cạnh nhìn hai con, lần đầu tiên trong ngày bà mỉm cười thật sự nhẹ nhõm hẳn.",
"Ông Tư gieo thêm một hạt cây xoài nhỏ, bảo cây này lớn lên sẽ cho bóng mát cho cháu chắt sau này của gia đình mình.",
"Hàng xóm thấy cả nhà gieo hạt cũng ra vườn trồng cây, thị trấn dần có tiếng cười trở lại sau buổi sáng im lặng đáng sợ.",
"Mẹ gọi điện đặt lịch khám sức khỏe cho ngày mai, bà quyết định đối mặt thay vì lo lắng mãi trong lòng mình nữa rồi.",
"Linh viết kế hoạch ôn thi cho ngày mai vào sổ tay, Nam viết mục tiêu tập luyện, tờ lịch trên tường bắt đầu hiện chữ trở lại.",
"Buổi chiều, hạt giống đầu tiên nảy mầm xanh nhỏ xíu, cả nhà reo lên vui mừng như thấy phép màu giữa khu vườn nhỏ bé này.",
"Tờ lịch hiện rõ ngày mai với những dòng chữ viết tay của cả nhà, thị trấn Mười Ba lấy lại nhịp sống bình thường rộn ràng.",
"Hàng quán mở cửa trở lại, trẻ con cười đùa ngoài phố, mọi người chào nhau hẹn gặp ngày mai thật vui vẻ thân thiện ấm áp.",
"Cả nhà ăn cơm tối bàn kế hoạch cuối tuần, ai cũng có điều để mong chờ, không còn lo âu nặng nề như buổi sáng nữa.",
"Linh chăm sóc mầm cây mỗi ngày, Nam phụ tưới nước, Mẹ nấu những bữa cơm ngon cho cả nhà cùng thưởng thức vui vẻ bên nhau.",
"Ông Tư ghi luật ngày mai vào sổ, dặn hai cháu tương lai được gieo từ hôm nay, đừng chờ đợi mà hãy bắt đầu ngay.",
"Ngày mai bạn mong chờ điều tốt đẹp gì nhất sẽ đến với mình? Bình luận hy vọng của bạn cho mọi người cùng biết nhé!"]),
E(270,"Ngày Mọi Vật Thể Đều Nặng Hơn","LUẬT: Vật nặng hơn khi con người tham lam giữ quá nhiều, nhẹ lại khi biết chia sẻ cho người khác xung quanh",[
"Nam cố nhấc chiếc cặp sách lên vai mà không nổi, Linh và Mẹ cũng không nhấc được chiếc ghế gỗ nhẹ thường ngày nữa rồi.",
"Sáng nay mọi vật trong nhà bỗng nặng gấp mười lần, chiếc muỗng cũng nặng như cục sắt, cả nhà không làm được việc gì cả.",
"Ông Tư giải thích luật Roloc: vật nặng hơn khi con người tham lam giữ quá nhiều, nhẹ lại khi biết chia sẻ cho người khác.",
"Mẹ nhìn tủ đồ đầy ắp những thứ không dùng đến, bà nhận ra cả nhà tích trữ quá nhiều đồ đạc không cần thiết nữa rồi.",
"Nam có cả đống đồ chơi cũ không chơi nữa, Linh có chồng sách đọc xong chất cao, phòng ai cũng chật chội nặng nề vô cùng.",
"Linh thử tặng một quyển sách cho bạn hàng xóm, lập tức chiếc ghế gần cô nhẹ đi một chút, nhấc lên được dễ dàng hơn trước.",
"Ông Tư nhắc luật lần hai: đồ vật nặng vì lòng tham của chủ nhân, chia sẻ đi bao nhiêu nhẹ bấy nhiêu cho cả nhà mình.",
"Cả nhà quyết định dọn dẹp toàn bộ căn nhà, phân loại đồ còn dùng, đồ tặng người khác và đồ bỏ đi không cần nữa rồi.",
"Nam tặng đồ chơi cũ cho trẻ em trong xóm, chiếc cặp sách của cậu nhẹ dần, cậu nhấc lên vai dễ dàng như mọi ngày thường.",
"Linh tặng sách cho thư viện trường, chồng sách trong phòng cô vơi đi, căn phòng sáng sủa thoáng đãng hơn rất nhiều so với trước.",
"Mẹ tặng quần áo cũ cho hội từ thiện, tủ đồ gọn gàng hẳn, chiếc nồi cơm nặng trĩu buổi sáng giờ nhấc lên nhẹ tênh luôn.",
"Ông Tư tặng bộ cờ tướng quý cho câu lạc bộ người cao tuổi, ông cười bảo chia sẻ niềm vui thì niềm vui nhân đôi lên.",
"Đến chiều mọi vật trong nhà trở lại trọng lượng bình thường, cả nhà mệt nhưng vui vì căn nhà gọn gàng sạch sẽ thoáng mát hơn.",
"Hàng xóm cũng học theo dọn dẹp chia sẻ đồ đạc, thị trấn Mười Ba bỗng nhẹ nhõm lạ thường, ai cũng cười nói vui vẻ thân thiện.",
"Mẹ nấu bữa cơm tối ngon lành, cả nhà ăn trong căn bếp gọn gàng, cảm giác nhẹ nhõm lan tỏa khắp mọi ngóc ngách trong nhà.",
"Nam nhận ra giữ ít đồ hơn thì lòng nhẹ hơn, cậu hứa từ nay chỉ giữ những thứ thật sự cần thiết cho mình mà thôi.",
"Linh lập góc đọc sách nhỏ xinh trong phòng, chỉ giữ những quyển sách yêu thích nhất, còn lại tặng cho bạn bè cùng đọc chung.",
"Ông Tư ghi luật vật nặng vào sổ tay, dặn hai cháu lòng tham làm nặng đời người, chia sẻ làm nhẹ cả thế gian này.",
"Từ đó mỗi tháng cả nhà dọn dẹp một lần, tặng đi những thứ không dùng nữa cho người cần hơn mình trong thị trấn nhỏ.",
"Món đồ nào bạn giữ mãi không dùng mà nên tặng cho người khác? Bình luận món đồ ấy cho mọi người cùng biết nhé!"]),
]
PADFIX={262:0.70,263:0.62,264:0.61,265:0.65,267:0.68}  # pad tăng để qua 140s
for eid,title,rule,raw in EPS:
 assert len(raw)==20,(eid,len(raw))
 slug=f"{eid}_{slugify(title)}"
 scenes=[]
 for i,(env,codes,narr) in enumerate(raw,1):
  w=len(narr.split())
  if w<25: narr=narr+' '+PAD[25-w]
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
