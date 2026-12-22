#!/usr/bin/env python3
# Convert 281-290 Roloc (10 new rules, self-created)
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
E(281,"Ngôi Nhà Không Có Đường Xuống","LUẬT: Nhà chỉ có đường lên, muốn xuống phải bỏ lại một điều nặng lòng nhất",[
"Nam leo lên tầng ba nhà mình, quay lại thì cầu thang biến mất, chỉ còn bức tường trơn lạnh chắn ngang lối xuống duy nhất.",
"Sáng nay, ngôi nhà số mười ba bỗng cao thêm một tầng, cửa sổ tầng mới sáng đèn dù không ai trong nhà từng xây nó cả.",
"Ông Tư cảnh báo luật Roloc: nhà này chỉ có đường lên, muốn xuống phải bỏ lại một điều nặng lòng nhất của chính mình.",
"Linh leo lên tìm Nam, mỗi bậc thang sau lưng cô lại biến thành tường, hai anh em bị kẹt trên tầng cao nhất của nhà.",
"Mẹ ở dưới gọi vọng lên, tiếng bà xa dần như từ một thế giới khác, dù bà chỉ đứng cách vài mét ngay phía dưới.",
"Nam thử nhảy xuống ban công, nhưng mặt đất bỗng xa tít như vực sâu, cậu sợ hãi lùi lại ôm chặt cột nhà run rẩy.",
"Ông Tư nói qua điện thoại, ở Mười Ba không có gì miễn phí, đường xuống luôn đòi một cái giá thật lòng từ người leo lên.",
"Linh thừa nhận cô nặng lòng vì giấu Mẹ chuyện điểm kém, nói xong một bậc thang gỗ hiện ra dưới chân cô sáng nhẹ nhàng.",
"Nam vẫn giấu chuyện làm vỡ chiếc bình quý của Ông Tư, bậc thang dưới chân cậu vẫn là tường trơn không hề thay đổi chút nào.",
"Mẹ leo lên được một nửa nhờ bỏ lại nỗi lo tiền bạc, bà ngồi giữa cầu thang thở dốc nhìn hai con ở phía trên cao vời vợi.",
"Ông Tư chậm rãi leo lên, bỏ lại nỗi nhớ người bạn cũ, từng bậc thang hiện ra chắc chắn dưới đôi chân già của ông thật nhẹ nhàng.",
"Cả nhà gặp nhau trên tầng cao nhất, nhìn thị trấn Mười Ba nhỏ bé phía dưới, hoàng hôn nhuộm đỏ những mái nhà yên bình thân thuộc.",
"Nam cuối cùng thú nhận chuyện chiếc bình vỡ, nước mắt rơi xuống, một cầu thang xoắn ốc hiện ra dẫn thẳng xuống phòng khách ấm cúng bên dưới.",
"Ông Tư không trách Nam, ông bảo chiếc bình vỡ rồi vẫn sửa được, còn lời nói dối giữ lâu mới làm lòng người nặng trĩu mãi thôi.",
"Cả nhà nắm tay nhau bước xuống từng bậc, mỗi bậc thang biến mất sau lưng họ như chưa từng tồn tại trong ngôi nhà kỳ lạ này.",
"Tầng nhà mới cũng tan dần vào sương chiều, ngôi nhà trở lại hai tầng như cũ, chỉ còn mùi gỗ mới thoang thoảng trong không khí mát lành.",
"Một bậc thang cuối cùng còn sót lại giữa phòng khách, trên đó đặt chiếc bình đã được sửa lành lặn như chưa từng vỡ bao giờ cả.",
"Mẹ nấu bữa tối thật ngon, cả nhà quây quần kể chuyện tầng nhà kỳ lạ, tiếng cười vang khắp căn bếp nhỏ ấm áp của gia đình mình.",
"Nam hứa từ nay có lỗi sẽ nói ngay, không để lòng nặng trĩu đến mức ngôi nhà phải nhắc nhở bằng cách đáng sợ như hôm nay nữa.",
"Điều nặng lòng nhất bạn sẵn sàng bỏ lại để tìm đường xuống là gì? Bình luận thật lòng của bạn cho mọi người cùng biết nhé!"]),
E(282,"Chiếc Đồng Hồ Chạy Ngược Tuổi Tác","LUẬT: Đồng hồ chạy ngược sẽ lấy tuổi của người chạm vào, chạy xuôi mới trả lại",[
"Linh chạm vào chiếc đồng hồ treo tường, kim giây quay ngược, cô bỗng nhỏ lại thành bé gái mười tuổi trước mắt cả nhà hoảng hốt.",
"Sáng nay, tháp đồng hồ thị trấn đổ chuông mười ba tiếng, một chiếc đồng hồ cổ xuất hiện trong phòng khách nhà Nam từ lúc nào không rõ.",
"Ông Tư cảnh báo luật Roloc: đồng hồ chạy ngược sẽ lấy tuổi của người chạm vào, chỉ khi chạy xuôi mới trả lại tuổi đã mất.",
"Nam vội kéo Linh ra, nhưng tay cậu chạm vào mặt kính, cậu cũng nhỏ lại thành cậu bé mười hai tuổi gầy gò đáng thương vô cùng.",
"Mẹ hoảng hốt ôm hai con nhỏ xíu vào lòng, bà không dám chạm vào đồng hồ nữa, sợ mình cũng trẻ lại rồi quên hết mọi chuyện.",
"Ông Tư thử chạm nhẹ bằng đầu gậy, kim đồng hồ rung lên, ông bỗng trẻ lại vài tuổi, lưng thẳng hơn và mắt sáng hơn hẳn mọi ngày.",
"Nhưng ông vội rụt tay lại, bảo tuổi trẻ lấy từ đồng hồ này là tuổi vay mượn, ở Mười Ba không có gì miễn phí đâu các cháu ạ.",
"Linh khóc vì không mặc vừa quần áo, Nam dỗ em bằng giọng trẻ con, cả nhà vừa buồn cười vừa lo lắng không biết làm sao đây nữa.",
"Mẹ nấu cháo cho hai con nhỏ, bà chợt nhớ những ngày chúng còn bé, lòng vừa thương vừa mong chúng trở lại bình thường thật nhanh chóng.",
"Ông Tư đọc cuốn sổ luật cũ, tìm cách làm đồng hồ chạy xuôi: phải để nó nghe tiếng chuông tháp đồng hồ lúc hoàng hôn buông xuống thị trấn.",
"Cả nhà mang đồng hồ ra quảng trường, Nam và Linh nhỏ xíu ngồi trong xe đẩy, hàng xóm tò mò vây quanh xem chuyện lạ hiếm có này.",
"Hoàng hôn đến, tháp đồng hồ đổ chuông, nhưng kim đồng hồ cổ vẫn quay ngược, Linh nhỏ thêm một tuổi nữa khiến Mẹ bật khóc vì sợ hãi.",
"Ông Tư nhận ra đồng hồ chỉ chạy xuôi khi người chạm vào thật lòng muốn già đi cùng người mình yêu thương, không tham tuổi trẻ nữa.",
"Mẹ nắm tay hai con, nói bà muốn cùng các con lớn lên từng ngày, không cần trẻ lại, chỉ cần cả nhà khỏe mạnh bên nhau mãi thôi.",
"Nam và Linh cùng nói muốn trở lại tuổi thật để đi học, chơi với bạn bè, kim đồng hồ bắt đầu chậm dần rồi dừng hẳn lại giữa quảng trường.",
"Một tiếng chuông cuối vang lên, kim đồng hồ quay xuôi thật nhanh, Nam và Linh lớn dần trở lại đúng tuổi của mình trong tiếng reo hò vui mừng.",
"Cả nhà ôm nhau giữa quảng trường, chiếc đồng hồ cổ tan thành cát vàng bay theo gió chiều, không để lại dấu vết nào nữa trên mặt đất.",
"Ông Tư vuốt râu cười, bảo tuổi tác không quan trọng bằng việc sống trọn vẹn từng ngày bên những người mình yêu thương nhất trên đời này.",
"Về nhà, Mẹ nấu bữa tối thịnh soạn mừng hai con trở lại, Nam và Linh ăn ngon lành như chưa từng nhỏ lại bao giờ cả vậy.",
"Nếu đồng hồ cho bạn trẻ lại mười tuổi, bạn có dám chạm vào không? Bình luận lựa chọn thật lòng của bạn cho mọi người nhé!"]),
E(283,"Nhà Ga Chỉ Bán Vé Khứ Hồi","LUẬT: Ga chỉ bán vé khứ hồi, ai đi một chiều sẽ bị chuyến tàu giữ lại mãi mãi",[
"Nam mua vé tàu một chiều đi thành phố, nhân viên nhà ga lắc đầu, chuyến tàu bỗng hú còi dài như đang giận dữ với cậu vậy.",
"Cuối thị trấn xuất hiện một nhà ga cổ kính chưa từng có, bảng hiệu ghi rõ chỉ bán vé khứ hồi, không bán vé một chiều cho bất kỳ ai.",
"Ông Tư cảnh báo luật Roloc: nhà ga này chỉ bán vé khứ hồi, ai cố đi một chiều sẽ bị chuyến tàu giữ lại mãi mãi không về được.",
"Linh tò mò mua thử vé khứ hồi đi thăm bà ngoại, tấm vé tự in thêm dòng chữ nhớ quay về trước khi trời tối hẳn nhé cháu yêu.",
"Mẹ mua vé khứ hồi đi chợ xa, bà thấy nhẹ lòng vì biết mình luôn có đường về nhà, nơi hai con đang chờ cơm tối ấm cúng.",
"Nam vẫn muốn đi một chiều để trốn bài kiểm tra ngày mai, cậu giấu vé khứ hồi, định lên tàu rồi không quay về nữa cho xong chuyện.",
"Chuyến tàu lăn bánh, cửa toa khóa chặt, Nam nhìn qua cửa sổ thấy thị trấn Mười Ba lặp lại mãi không bao giờ rời xa được chút nào cả.",
"Ông Tư và Linh đuổi theo bằng xe đạp dọc đường ray, gọi tên Nam, tiếng gọi vọng vào toa tàu làm cậu giật mình tỉnh ngộ thật nhanh.",
"Nam nhận ra trốn tránh không giải quyết được gì, cậu rút vé khứ hồi ra, chuyến tàu lập tức quay đầu trở về nhà ga thị trấn thân thuộc.",
"Mẹ chờ sẵn ở sân ga, ôm Nam vào lòng, bà không trách mắng, chỉ bảo nhà luôn là nơi để quay về dù đi xa đến đâu đi nữa.",
"Linh dùng vé khứ hồi đi thăm bà ngoại thật, chiều tối cô trở về mang theo bánh bà làm, cả nhà ăn ngon lành bên nhau thật vui vẻ.",
"Nhân viên nhà ga mỉm cười tặng cả nhà bốn tấm vé khứ hồi vàng, nói rằng ai biết đường về nhà thì đi đâu cũng không sợ lạc lối.",
"Cả nhà quyết định cuối tuần đi tàu ngắm cảnh quanh thị trấn, mua vé khứ hồi đàng hoàng, mang theo cơm nắm và nước uống đầy đủ cho chuyến đi.",
"Chuyến tàu chạy qua cánh đồng hoa, qua rừng thông, qua sông dài lấp lánh, Nam và Linh dán mặt vào cửa sổ ngắm cảnh đẹp tuyệt vời ngoài kia.",
"Hoàng hôn buông xuống, tàu quay về nhà ga đúng giờ, cả nhà bước xuống sân ga trong ánh đèn vàng ấm áp của thị trấn Mười Ba yên bình.",
"Nhà ga cổ kính mờ dần rồi biến mất sau màn sương, chỉ còn bốn tấm vé vàng trong túi áo Nam làm kỷ niệm cho chuyến đi kỳ lạ này.",
"Nam ôn bài chăm chỉ cho bài kiểm tra ngày mai, cậu hiểu trốn tránh chỉ làm nỗi sợ lớn hơn, đối mặt mới là cách duy nhất để vượt qua.",
"Mẹ nấu chè đậu xanh mừng cả nhà đoàn tụ, tiếng cười vang khắp căn bếp nhỏ, ngoài cửa sổ trăng lên sáng tỏ trên mái nhà yên bình thân thuộc.",
"Linh dán tấm vé vàng lên tường phòng học, nhắc mình rằng đi đâu cũng nhớ đường về nhà, nơi có Mẹ và anh Nam đang chờ đợi mình.",
"Bạn sẽ mua vé khứ hồi đi đâu nếu nhà ga kỳ lạ này xuất hiện? Bình luận điểm đến mơ ước của bạn cho mọi người nhé!"]),
E(284,"Căn Bếp Mất Hương Vị","LUẬT: Bếp mất hương vị khi nhà thiếu tiếng cười, nấu bằng yêu thương mới thơm trở lại",[
"Mẹ nấu nồi canh chua thơm lừng mọi ngày, hôm nay canh nhạt thếch không mùi vị, cả nhà nếm thử đều lắc đầu ngao ngán buồn bã vô cùng.",
"Sáng nay, căn bếp nhà Nam bỗng mất hết hương vị, muối không mặn, đường không ngọt, ớt không cay, mọi món ăn đều nhạt nhẽo như nước lã vậy.",
"Ông Tư giải thích luật Roloc: bếp mất hương vị khi nhà thiếu tiếng cười, chỉ nấu bằng yêu thương thật lòng mới thơm ngon trở lại được thôi.",
"Nam và Linh vừa cãi nhau chuyện điều khiển tivi, không khí trong nhà nặng nề, bữa cơm trưa im lặng đến mức nghe rõ tiếng muỗng chạm vào bát.",
"Mẹ thử nêm thêm đủ gia vị, nhưng món ăn vẫn nhạt, bà buồn bã ngồi xuống ghế, tự hỏi mình đã nấu sai điều gì trong căn bếp này.",
"Ông Tư bảo hương vị không nằm ở gia vị, nó nằm ở không khí quanh mâm cơm, nhà vui thì cơm rau cũng thành sơn hào hải vị ngon lành.",
"Linh nhận ra lỗi của mình, cô xin lỗi Nam vì giành điều khiển, Nam cũng xin lỗi vì nói lời khó nghe với em gái sáng nay rồi.",
"Hai anh em bắt tay làm hòa, tiếng cười đầu tiên vang lên trong bếp, nồi canh trên bếp bỗng dậy mùi thơm chua ngọt hấp dẫn vô cùng kỳ diệu.",
"Mẹ ngạc nhiên nếm thử canh, vị chua cay mặn ngọt trở lại đầy đủ, bà cười rạng rỡ gọi cả nhà vào ăn cơm ngay cho nóng hổi thơm ngon.",
"Cả nhà cùng nhau nấu bữa tối, Nam nhặt rau, Linh rửa bát, Ông Tư kể chuyện cười, căn bếp tràn ngập tiếng cười nói rộn ràng ấm áp thân thương.",
"Món cá kho của Mẹ thơm nức cả khu phố, hàng xóm sang xin công thức, bà cười bảo bí quyết là nấu khi cả nhà đang vui vẻ bên nhau.",
"Ông Tư dạy hai cháu làm món trứng chiên đơn giản, dù hơi cháy cạnh, cả nhà vẫn ăn ngon lành vì đó là món đầu tiên chúng tự nấu.",
"Linh ghi lại công thức của Mẹ vào sổ tay, ghi chú thêm dòng chữ quan trọng nhất: nấu bằng yêu thương và tiếng cười của cả gia đình mình.",
"Một buổi tối khác, Nam đi học về mệt mỏi cáu gắt, món cơm tối lại nhạt đi một chút, cả nhà vội kể chuyện vui để cứu hương vị bữa ăn.",
"Cả nhà học được cách giữ không khí vui vẻ quanh mâm cơm, dù bận rộn đến đâu cũng ăn cùng nhau ít nhất một bữa mỗi ngày thật trọn vẹn.",
"Căn bếp trở thành nơi ấm áp nhất trong nhà, mùi thơm món ăn của Mẹ bay khắp phố mỗi chiều, ai đi ngang cũng thấy đói bụng cồn cào thèm thuồng.",
"Nam và Linh hứa không cãi nhau trước bữa ăn nữa, có chuyện gì cũng để ăn xong rồi nói chuyện bình tĩnh với nhau như người lớn thật sự trưởng thành.",
"Mẹ nhìn hai con ăn ngon lành, lòng bà hạnh phúc vô bờ, với bà đó là hương vị tuyệt vời nhất mà không nhà hàng nào sánh được trên đời này.",
"Ông Tư nâng chén trà, chúc cả nhà luôn giữ được tiếng cười quanh mâm cơm, vì đó là gia vị quý nhất của mọi gia đình hạnh phúc trên thế gian.",
"Món ăn nhà làm nào khiến bạn nhớ nhà nhất mỗi khi đi xa? Bình luận món ăn yêu thích của bạn cho mọi người cùng chia sẻ nhé!"]),
E(285,"Khu Vườn Cấm Nói Dối","LUẬT: Trong vườn, nói dối sẽ làm hoa héo, nói thật hoa sẽ nở rực rỡ hơn",[
"Nam bước vào khu vườn sau nhà nói dối là mình đã làm bài tập, hàng hoa hồng trước mặt cậu héo rũ xuống ngay lập tức thật đáng sợ.",
"Sau cơn mưa, khu vườn nhà Nam nở đầy hoa lạ đủ màu sắc, nhưng chỉ cần ai nói dối, hoa quanh người đó sẽ héo úa ngay tức thì luôn.",
"Ông Tư cảnh báo luật Roloc: trong khu vườn này, nói dối sẽ làm hoa héo, nói thật hoa sẽ nở rực rỡ hơn bao giờ hết đấy các cháu ạ.",
"Linh thử nói thật là cô thích anh Nam nhất nhà, những bông hoa quanh cô nở bung rực rỡ, hương thơm bay khắp khu vườn nhỏ xinh đẹp tuyệt vời.",
"Mẹ nói thật bà mệt và cần nghỉ ngơi, hoa cúc quanh bà nở vàng rực, hai con vội đỡ Mẹ ngồi xuống ghế đá nghỉ ngơi thật thoải mái dễ chịu.",
"Nam vẫn giấu chuyện chưa làm bài tập, hoa quanh cậu héo dần thành một vòng tròn khô cằn, cậu xấu hổ cúi đầu không dám nhìn ai trong nhà cả.",
"Ông Tư ngồi xuống cạnh Nam, bảo nói thật không đáng sợ như cậu nghĩ, hoa héo mới là điều đáng buồn nhất trong khu vườn kỳ lạ này đấy cháu ạ.",
"Nam thú nhận chưa làm bài tập vì mải chơi game, những bông hoa héo quanh cậu từ từ ngẩng đầu lên, màu sắc trở lại tươi tắn như ban đầu vậy.",
"Linh thú nhận cô ăn vụng bánh của Mẹ, hoa quanh cô nở thêm những nụ mới, Mẹ cười xoa đầu cô bảo lần sau cứ xin đàng hoàng nhé con yêu.",
"Cả nhà thay nhau nói những điều thật lòng giấu kín bấy lâu, khu vườn nở rộ thành biển hoa tuyệt đẹp nhất thị trấn Mười Ba từng thấy từ trước đến nay.",
"Hàng xóm kéo đến khu vườn nói thật với nhau, vợ chồng làm hòa, bạn bè hết giận, hoa nở khắp nơi rực rỡ trong nắng chiều vàng ấm áp dịu dàng.",
"Một cậu bé hàng xóm nói dối chuyện điểm số, hoa quanh cậu héo rũ, cậu khóc rồi thú nhận với mẹ, hoa lại nở tươi trong vòng tay mẹ hiền từ.",
"Ông Tư bảo khu vườn này dạy người ta rằng sự thật luôn làm mọi thứ đẹp hơn, còn dối trá chỉ làm mọi thứ héo úa dần theo thời gian mà thôi.",
"Cả gia đình quyết định giữ khu vườn làm nơi nói thật mỗi cuối tuần, ai có chuyện khó nói cứ ra vườn, hoa sẽ lắng nghe và nở rộ động viên.",
"Nam làm bài tập đầy đủ từ hôm đó, mỗi lần ra vườn học bài, hoa quanh cậu nở đẹp hơn, cậu học cũng tập trung và hiệu quả hơn hẳn mọi ngày.",
"Linh trồng thêm nhiều hoa mới trong vườn, tưới nước mỗi sáng, khu vườn trở thành nơi yêu thích nhất của cả nhà sau những ngày học tập mệt mỏi căng thẳng.",
"Hoàng hôn buông xuống, cả nhà ngồi giữa biển hoa uống trà, nói với nhau những điều thật lòng nhất, lòng nhẹ nhõm như vừa trút bỏ gánh nặng lớn lao.",
"Mẹ nhìn hai con trưởng thành từng ngày, bà biết khu vườn cấm nói dối đã dạy chúng bài học quý giá hơn bất kỳ cuốn sách nào trên đời này nữa.",
"Nam và Linh hứa sẽ luôn nói thật với nhau và với Mẹ, dù sự thật có khó nói đến đâu cũng không để hoa trong vườn phải héo úa thêm lần nào nữa.",
"Điều thật lòng nào bạn muốn nói trong khu vườn kỳ lạ này nhất? Bình luận chia sẻ của bạn cho mọi người cùng lắng nghe nhé!"]),
E(286,"Cây Cầu Bằng Tiếng Chuông","LUẬT: Cầu chỉ hiện khi chuông ngân, mỗi tiếng chuông là một nhịp bước, chuông tắt cầu tan",[
"Linh bước ra khoảng không trên sông, tiếng chuông tháp ngân lên, một cây cầu ánh sáng hiện ra dưới chân cô lấp lánh như pha lê trong suốt đẹp.",
"Con sông sau thị trấn bỗng rộng gấp đôi sau một đêm, cây cầu cũ biến mất, người dân hai bờ không qua lại được với nhau nữa rồi đấy.",
"Ông Tư kể luật Roloc: cây cầu này chỉ hiện khi chuông ngân, mỗi tiếng chuông là một nhịp bước, chuông tắt cầu sẽ tan biến ngay lập tức luôn.",
"Nam thử bước lên cầu khi chuông đang ngân, mỗi bước chân của cậu khớp với một tiếng chuông, cầu sáng rực dưới chân vững chắc vô cùng kỳ diệu.",
"Mẹ mang giỏ rau qua cầu cho bà cụ bên kia sông, bà bước đều theo nhịp chuông, lòng hồi hộp nhưng vẫn vững vàng từng bước một thật cẩn thận.",
"Ông Tư đứng ở đầu cầu gõ chuông tay giữ nhịp cho mọi người, tiếng chuông ngân vang khắp mặt sông phẳng lặng trong buổi sáng sớm yên bình thanh tịnh.",
"Linh đi giữa cầu thì chuông tháp bỗng ngừng ngân, cây cầu mờ dần dưới chân cô, cô hoảng hốt đứng im không dám bước thêm bước nào nữa cả.",
"Nam vội gõ chuông tay thật đều từ đầu cầu, cây cầu sáng trở lại, Linh thở phào bước tiếp từng nhịp theo tiếng chuông của anh trai mình thật nhanh.",
"Dân làng hai bờ thay nhau gõ chuông giữ cầu, người qua cầu cảm ơn rối rít, tình làng nghĩa xóm bỗng gắn bó hơn bao giờ hết trong những ngày khó khăn này.",
"Một em bé khóc giữa cầu làm nhịp bước rối loạn, Mẹ bế em bé lên dỗ dành, bước đều theo tiếng chuông đưa em qua sông an toàn tuyệt đối luôn.",
"Ông Tư bảo cây cầu tiếng chuông dạy người ta sống có nhịp điệu và biết giữ nhịp cho nhau, một người lỡ nhịp cả cầu sẽ rung lắc nguy hiểm vô cùng.",
"Cả nhà quyết định mỗi sáng thay nhau gõ chuông giúp dân làng qua sông, Nam gõ chuông, Linh dẫn đường, Mẹ phát nước uống cho người qua cầu mệt mỏi.",
"Một buổi chiều, cơn mưa lớn kéo đến, tiếng chuông vẫn ngân đều trong mưa, cây cầu ánh sáng soi đường cho những người về nhà muộn màng vội vã hối hả.",
"Người dân hai bờ cùng nhau xây lại cây cầu gỗ mới, trong lúc chờ đợi, cây cầu tiếng chuông vẫn là con đường duy nhất nối hai phía bờ sông thân thuộc.",
"Khi cầu gỗ hoàn thành, cả làng mở hội mừng, tiếng chuông tháp ngân vang rộn ràng, cây cầu ánh sáng hiện ra lần cuối như lời chào tạm biệt mọi người.",
"Nam và Linh đứng trên cầu gỗ mới ngắm hoàng hôn, nhớ lại những ngày gõ chuông giữ cầu, lòng tự hào vì đã giúp được bao nhiêu người qua sông an toàn.",
"Ông Tư treo chiếc chuông tay ở đầu cầu làm kỷ niệm, dặn con cháu rằng giữ nhịp cho nhau là cách đi qua mọi khó khăn trong cuộc sống này đấy.",
"Mẹ nấu bữa tối mừng cầu mới, cả nhà quây quần kể chuyện cây cầu tiếng chuông, tiếng cười vang khắp căn bếp nhỏ ấm áp của gia đình mình thân yêu.",
"Linh vẽ cây cầu ánh sáng vào sổ tay, ghi chú rằng mỗi tiếng chuông là một nhịp bước, và không ai nên bước đi một mình trong cuộc đời này cả.",
"Bạn có dám bước qua cây cầu chỉ hiện khi chuông ngân không? Bình luận cảm giác của bạn cho mọi người cùng chia sẻ nhé!"]),
E(287,"Chợ Đêm Đổi Ký Ức","LUẬT: Chợ đêm đổi ký ức lấy điều ước, đổi ký ức đẹp sẽ quên người mình yêu thương",[
"Nam bước vào chợ đêm lạ, một bà lão mời cậu đổi ký ức ngày sinh nhật lấy chiếc máy chơi game mới nhất mà cậu mơ ước bấy lâu nay.",
"Đêm nay, cuối phố xuất hiện một khu chợ đêm rực rỡ chưa từng có, các sạp hàng bán đủ thứ kỳ lạ, bảng hiệu ghi chợ đổi ký ức tại đây.",
"Ông Tư cảnh báo luật Roloc: chợ đêm này đổi ký ức lấy điều ước, đổi ký ức đẹp sẽ quên người mình yêu thương nhất trên đời này đấy các cháu ạ.",
"Linh tò mò xem sạp đổi ký ức buồn lấy kẹo ngọt, cô suýt đổi ký ức lần cãi nhau với Nam, nhưng rồi dừng lại suy nghĩ thật kỹ càng cẩn thận.",
"Mẹ xem sạp đổi ký ức mệt mỏi lấy một ngày nghỉ ngơi, bà lắc đầu, bảo mệt mỏi cũng là một phần của cuộc sống làm mẹ hạnh phúc mỗi ngày.",
"Nam vẫn bị chiếc máy chơi game hấp dẫn, cậu đưa tay ra định đổi ký ức sinh nhật có Mẹ và Linh bên cạnh chiếc bánh kem thật to đẹp đẽ.",
"Ông Tư giữ tay Nam lại, hỏi cậu máy chơi game dùng vài năm sẽ hỏng, còn ký ức sinh nhật bên gia đình sẽ theo cậu suốt cả cuộc đời dài phía trước.",
"Nam giật mình tỉnh ngộ, cậu rút tay lại, bà lão bán hàng mỉm cười gật đầu, như thể bà chỉ đang thử lòng cậu bé mà thôi vậy đấy cháu ạ.",
"Linh quyết định không đổi ký ức buồn nào cả, cô bảo ký ức buồn dạy cô trưởng thành, đổi đi rồi cô sẽ không còn là chính mình nữa đâu anh ạ.",
"Cả nhà đi dạo chợ đêm chỉ ngắm nhìn, mua những món ăn vặt bình thường bằng tiền thật, không đổi bất kỳ ký ức nào của mình cho ai khác nữa cả.",
"Hàng xóm trong phố nhiều người đổi ký ức, một chú đổi ký ức về người vợ đã mất lấy sự giàu có, rồi ngơ ngác không nhớ mình giàu để làm gì nữa.",
"Ông Tư buồn bã nhìn chú hàng xóm, bảo ở Mười Ba không có gì miễn phí, điều ước nào cũng có giá, và giá đắt nhất là ký ức yêu thương của mình.",
"Nam chạy đến giúp chú hàng xóm nhớ lại, kể chuyện người vợ của chú, chú khóc nức nở, chợ đêm trả lại ký ức cho chú vì lòng thành của cậu bé.",
"Chợ đêm mờ dần khi trời gần sáng, các sạp hàng biến mất như chưa từng tồn tại, chỉ còn mùi đồ ăn vặt thoang thoảng trong không khí buổi sớm mai mát lành.",
"Cả nhà trở về nhà khi trời hửng sáng, Mẹ nấu bữa sáng nóng hổi, Nam và Linh kể lại chuyện chợ đêm kỳ lạ cho Ông Tư nghe say sưa không dứt.",
"Nam cất chiếc máy chơi game cũ ra chơi cùng Linh, hai anh em cười vang khắp phòng khách, cậu thấy đồ cũ chơi cùng em vẫn vui hơn máy mới chơi một mình.",
"Linh viết nhật ký về chợ đêm đổi ký ức, ghi rõ bài học rằng ký ức là kho báu không thể đổi chác bằng bất kỳ điều ước nào trên đời này cả.",
"Mẹ ôm hai con vào lòng, bà biết các con đã lớn thật rồi, biết trân trọng kỷ niệm gia đình hơn mọi món đồ vật chất xa hoa phù phiếm ngoài kia nữa.",
"Ông Tư nâng chén trà sáng, chúc cả nhà luôn giữ được ký ức đẹp bên nhau, vì đó là tài sản quý giá nhất của mỗi con người trong cuộc sống này đấy.",
"Ký ức đẹp nào bạn tuyệt đối không bao giờ đổi lấy điều ước? Bình luận ký ức quý giá nhất của bạn cho mọi người nhé!"]),
E(288,"Thư Viện Không Có Trang Cuối","LUẬT: Sách trong thư viện không có trang cuối, ai tự viết kết thúc sẽ sống trong câu chuyện đó",[
"Linh đọc cuốn truyện cổ tích trong thư viện lạ, lật đến cuối sách thì trang cuối trống trơn, câu chuyện dừng lại giữa chừng khiến cô ngơ ngác vô cùng.",
"Cuối phố xuất hiện một thư viện cổ kính chưa từng có, sách xếp cao đến trần nhà, nhưng mọi cuốn sách đều thiếu trang cuối cùng của câu chuyện vậy.",
"Ông Tư cảnh báo luật Roloc: sách ở đây không có trang cuối, ai tự viết kết thúc sẽ sống trong câu chuyện đó một ngày trọn vẹn đấy các cháu ạ.",
"Nam tò mò viết kết thúc cho truyện hiệp sĩ, lập tức cậu mặc áo giáp đứng trong lâu đài cổ, rồng phun lửa ngay trước mặt cậu thật đáng sợ vô cùng.",
"Linh viết kết thúc cho truyện công chúa, cô mặc váy lộng lẫy trong cung điện, nhưng nhớ nhà nên chỉ muốn quay về với Mẹ và anh Nam ngay lập tức.",
"Mẹ viết kết thúc cho cuốn sách nấu ăn, bà đứng trong căn bếp hoàng gia nấu tiệc lớn, mọi người khen ngon khiến bà vừa vui vừa mệt rã rời cả người.",
"Ông Tư viết kết thúc cho cuốn sách lịch sử thị trấn, ông sống lại một ngày thời trẻ, gặp lại người bạn thân đã mất từ rất lâu về trước rồi đấy.",
"Cả nhà gặp nhau trong thư viện khi trời tối, mỗi người kể câu chuyện mình đã sống, ai cũng mệt nhưng lòng đầy ắp trải nghiệm kỳ lạ khó quên trong đời.",
"Nam nhận ra viết kết thúc cho câu chuyện của người khác dễ hơn sống trọn vẹn câu chuyện của chính mình, cậu muốn tự viết đời mình thật đẹp đẽ ý nghĩa.",
"Linh quyết định viết một cuốn sách mới về gia đình mình, để trang cuối trống cho những ngày tháng sắp tới cả nhà sẽ cùng nhau trải qua thật hạnh phúc.",
"Mẹ góp vào cuốn sách những công thức nấu ăn gia truyền, Ông Tư góp chuyện xưa của thị trấn, Nam vẽ tranh minh họa cho từng trang sách thật sinh động đẹp.",
"Cả nhà ngồi trong thư viện viết sách đến khuya, tiếng bút sột soạt hòa cùng tiếng mưa rơi ngoài cửa sổ, không khí ấm cúng lạ thường trong đêm yên tĩnh thanh bình.",
"Thư viện bắt đầu mờ dần khi trời gần sáng, cuốn sách gia đình tự bay về nhà Nam, đặt ngay ngắn trên kệ sách phòng khách như một món quà kỳ diệu vậy.",
"Sáng hôm sau, cả nhà mở cuốn sách ra xem, trang cuối vẫn trống, Linh viết vào đó dòng chữ hôm nay cả nhà ăn sáng cùng nhau thật vui vẻ hạnh phúc.",
"Từ đó mỗi tối cả nhà thay nhau viết một dòng vào trang cuối, cuốn sách dày dần theo năm tháng, ghi lại mọi kỷ niệm đẹp của gia đình mình thân yêu.",
"Nam học văn tốt hơn hẳn, cậu thích viết truyện ngắn gửi báo trường, được thầy cô khen ngợi, bạn bè cũng thích đọc truyện của cậu viết ra thật hay ho.",
"Ông Tư bảo mỗi người đều đang viết cuốn sách đời mình, trang cuối luôn trống để ta viết tiếp những điều tốt đẹp nhất cho ngày mai tươi sáng phía trước.",
"Mẹ đặt cuốn sách gia đình ở vị trí trang trọng nhất, khách đến nhà ai cũng thích đọc, ai cũng xúc động trước tình cảm ấm áp của gia đình nhỏ này vậy.",
"Linh hứa sẽ giữ cuốn sách này suốt đời, sau này truyền lại cho con cháu, để câu chuyện gia đình không bao giờ có trang cuối buồn bã nào cả đâu nhé.",
"Nếu tự viết kết thúc cho một câu chuyện, bạn sẽ viết điều gì? Bình luận kết thúc mơ ước của bạn cho mọi người nhé!"]),
E(289,"Giếng Làng Giữ Mọi Lời Hứa","LUẬT: Giếng giữ mọi lời hứa, hứa mà không làm nước giếng sẽ cạn, giữ lời nước sẽ đầy",[
"Nam hứa với Linh sẽ dạy em đi xe đạp, nhưng mải chơi quên mất, sáng hôm sau giếng làng cạn khô khiến cả làng lo lắng vô cùng hoảng hốt.",
"Đầu làng có một chiếc giếng cổ trong veo, người già kể giếng này giữ mọi lời hứa của dân làng từ bao đời nay chưa từng sai lệch bao giờ cả vậy.",
"Ông Tư giải thích luật Roloc: giếng giữ mọi lời hứa, hứa mà không làm nước giếng sẽ cạn, giữ lời nước sẽ đầy tràn quanh năm suốt tháng luôn đấy.",
"Linh hứa với Mẹ sẽ học bài chăm chỉ, cô giữ lời học thật tốt, nước giếng dâng cao thêm một chút trong veo mát lạnh thật kỳ diệu vô cùng luôn.",
"Mẹ hứa với bà cụ hàng xóm sẽ mang thuốc sang, bà giữ lời đúng hẹn, nước giếng lại dâng cao, dân làng vui mừng khôn xiết cảm ơn bà rối rít mãi.",
"Nam nhớ ra lời hứa dạy Linh đi xe đạp, cậu vội dắt xe ra sân dạy em cả buổi chiều, Linh đi được vòng đầu tiên cười vang khắp ngõ nhỏ yên bình.",
"Nước giếng dâng lên rõ rệt sau khi Nam giữ lời, dân làng reo hò, Ông Tư gật đầu hài lòng nhìn hai cháu của mình trưởng thành từng ngày một thật tốt.",
"Một chú hàng xóm hứa sửa mái nhà cho cụ già nhưng quên mất, nước giếng lại cạn đi một ít, chú xấu hổ vội vàng đến sửa ngay trong ngày hôm đó luôn.",
"Cả làng bắt đầu nhắc nhau giữ lời hứa, ai hứa gì cũng ghi vào sổ tay, giếng nước đầy dần lên trong veo như gương soi bầu trời xanh thẳm trên cao vời vợi.",
"Linh hứa sẽ trồng cây bên giếng, cô trồng một cây phượng nhỏ, tưới nước mỗi ngày, cây lớn nhanh xanh tốt che mát cho cả giếng làng thân thuộc quê hương.",
"Nam hứa giúp Ông Tư sửa hàng rào, cậu làm thật chăm chỉ cả cuối tuần, hàng rào chắc chắn đẹp đẽ, Ông Tư khen cậu đã lớn thật rồi đấy cháu trai ạ.",
"Mẹ hứa nấu cơm mời cả làng khi giếng đầy nước trở lại, bà giữ lời nấu bữa cơm lớn, cả làng quây quần ăn uống vui vẻ bên giếng nước trong veo mát lành.",
"Ông Tư kể chuyện giếng làng ngày xưa, khi dân làng giữ lời với nhau, giếng không bao giờ cạn, mùa khô cũng đủ nước cho cả làng dùng thoải mái quanh năm.",
"Cả làng quyết định lập sổ lời hứa chung đặt bên giếng, ai hứa gì ghi vào đó, giữ lời rồi gạch đi, như một trò chơi vui mà ý nghĩa vô cùng sâu sắc.",
"Trẻ con trong làng thi nhau giữ lời hứa nhỏ, hứa học bài, hứa giúp mẹ, hứa không nói dối, giếng nước đầy tràn lấp lánh dưới ánh nắng vàng rực rỡ đẹp.",
"Một mùa khô kéo đến, giếng làng vẫn đầy nước nhờ dân làng giữ lời với nhau, các làng bên sang xin nước, dân làng chia sẻ nhiệt tình không hề keo kiệt chút nào.",
"Nam và Linh trở thành người giữ sổ lời hứa của làng, hai anh em cẩn thận ghi chép, nhắc mọi người giữ lời đúng hẹn mỗi ngày thật chăm chỉ và trách nhiệm cao.",
"Mẹ tự hào nhìn hai con trưởng thành, bà biết bài học giữ lời hứa sẽ theo chúng suốt đời, làm nên uy tín và tình cảm của mọi người xung quanh chúng mãi mãi.",
"Hoàng hôn buông xuống giếng làng, nước giếng phản chiếu bầu trời đỏ rực, cả gia đình ngồi bên giếng uống nước mát, lòng bình yên hạnh phúc vô bờ bến thật sự luôn.",
"Lời hứa nào bạn quyết tâm giữ bằng được trong năm nay? Bình luận lời hứa của bạn cho mọi người cùng chứng kiến và động viên nhé!"]),
E(290,"Ngôi Làng Có Hai Mặt Trời","LUẬT: Làng có hai mặt trời, một cho ngày làm việc, một cho ngày nghỉ, tắt một cái làng sẽ buồn",[
"Nam thức dậy thấy hai mặt trời cùng mọc trên bầu trời, một vàng rực, một cam dịu, cả thị trấn ngỡ ngàng nhìn lên trời không nói nên lời nào cả.",
"Sáng nay, thị trấn Mười Ba có hai mặt trời, bóng của mọi người đổ thành hai hướng khác nhau, trẻ con thích thú chạy nhảy dưới nắng ấm áp rực rỡ vàng tươi.",
"Ông Tư giải thích luật Roloc: làng có hai mặt trời, một cho ngày làm việc, một cho ngày nghỉ, tắt một cái làng sẽ buồn bã vô cùng đấy các cháu ạ.",
"Linh thích mặt trời cam dịu vì nắng nhẹ nhàng dễ chịu, cô ngồi đọc sách dưới gốc cây, gió mát thổi qua làm trang sách bay nhẹ nhàng thật thư thái bình yên.",
"Mẹ phơi quần áo dưới hai mặt trời, đồ khô nhanh gấp đôi, bà cười bảo hôm nay tha hồ giặt giũ dọn dẹp nhà cửa sạch sẽ thơm tho đón cuối tuần vui vẻ.",
"Nam đá bóng với bạn bè dưới nắng vàng, hai cái bóng chạy theo cậu như hai người bạn đồng hành, trận bóng vui hơn bao giờ hết trong sân trường rộng lớn xanh mát.",
"Ông Tư bảo hai mặt trời nhắc người ta cân bằng làm việc và nghỉ ngơi, chỉ biết làm mà không nghỉ, mặt trời nghỉ sẽ tắt dần khiến lòng người buồn bã mệt mỏi.",
"Một chú hàng xóm làm việc không nghỉ cả tuần, mặt trời cam phía trên nhà chú mờ dần, chú mệt mỏi cáu gắt với mọi người xung quanh mình thật đáng thương vô cùng.",
"Mẹ khuyên chú nghỉ ngơi một ngày, đi dạo cùng gia đình, mặt trời cam sáng trở lại, chú cười tươi cảm ơn Mẹ đã nhắc nhở mình kịp thời đúng lúc cần thiết nhất.",
"Cả thị trấn quyết định tổ chức ngày hội hai mặt trời, buổi sáng làm việc chăm chỉ, buổi chiều nghỉ ngơi vui chơi cùng gia đình bạn bè thân thiết yêu quý của mình.",
"Nam và Linh giúp Mẹ dọn nhà buổi sáng, chiều cả nhà đi picnic dưới hai mặt trời, ăn bánh, thả diều, cười đùa thỏa thích trên bãi cỏ xanh mướt rộng lớn bao la.",
"Ông Tư nằm võng đọc sách dưới nắng cam dịu, thỉnh thoảng ngước nhìn hai mặt trời mỉm cười, bảo đời người cần cả hai thứ ánh sáng này mới trọn vẹn hạnh phúc được.",
"Hoàng hôn đến, hai mặt trời cùng lặn xuống hai phía chân trời, bầu trời nhuộm đủ màu sắc rực rỡ đẹp nhất mà cả thị trấn từng thấy từ trước đến nay luôn vậy.",
"Trẻ con trong phố vẽ tranh hai mặt trời tặng nhau, bức tranh nào cũng rực rỡ sắc màu, thầy cô treo khắp hành lang trường học cho mọi người cùng ngắm nhìn thưởng thức.",
"Cả gia đình ăn tối ngoài sân dưới ánh trăng, kể chuyện hai mặt trời kỳ lạ, Nam hứa sẽ cân bằng học tập và vui chơi, không học đến kiệt sức như trước nữa đâu.",
"Linh hứa sẽ nghỉ ngơi đầy đủ, ngủ sớm dậy sớm, để mặt trời nghỉ của mình luôn sáng, cô còn nhắc anh Nam đi ngủ đúng giờ mỗi tối thật đều đặn chăm chỉ luôn.",
"Mẹ nhìn hai con biết cân bằng cuộc sống, lòng bà yên tâm hạnh phúc, bà biết đó là bài học quý giá nhất hai mặt trời mang đến cho gia đình mình hôm nay vậy.",
"Sáng hôm sau chỉ còn một mặt trời như cũ, nhưng cả thị trấn vẫn nhớ bài học cân bằng, ai cũng làm việc chăm chỉ và nghỉ ngơi hợp lý mỗi ngày thật khoa học hiệu quả.",
"Nam dán tranh hai mặt trời lên tường phòng học, nhắc mình học hết sức, chơi hết mình, nghỉ ngơi đầy đủ để luôn khỏe mạnh vui vẻ tràn đầy năng lượng sống tích cực.",
"Nếu làng bạn có hai mặt trời, bạn sẽ dùng ngày nghỉ để làm gì? Bình luận kế hoạch nghỉ ngơi mơ ước của bạn nhé!"]),
]
for eid,title,rule,raw in EPS:
 assert len(raw)==20,(eid,len(raw))
 slug=f"{eid}_{slugify(title)}"
 scenes=[]
 for i,(env,codes,narr) in enumerate(raw,1):
  w=len(narr.split())
  if w>28: narr=' '.join(narr.split()[:28]).rstrip(',;:')+'.'; w=28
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
      "chars":chars,"autoShots":True,"shotLen":1.6,"pad":0.5,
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
