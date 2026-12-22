#!/usr/bin/env python3
# Convert 291-300 Roloc (10 new rules, self-created)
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
E(291,"Người Nặng Gấp Mười Lần","LUẬT: Ai giấu một lời nói dối sẽ nặng gấp mười lần, nói thật và chia sẻ gánh nặng cơ thể mới nhẹ lại",[
"Nam bước xuống giường, sàn nhà nứt toác dưới chân, Linh kéo anh mà không nhúc nhích, Mẹ hoảng hốt gọi Ông Tư đến cứu ngay.",
"Sáng nay Nam nói dối Mẹ rằng đã làm xong bài tập, vừa dứt lời, cơ thể cậu nặng trĩu như đeo mười bao gạo trên lưng vậy.",
"Ông Tư giải thích luật Roloc: ai giấu một lời nói dối sẽ nặng gấp mười lần, nói thật ra cơ thể mới nhẹ lại được thôi.",
"Linh thử đỡ Nam đứng dậy nhưng ngã ngồi xuống sàn, chiếc ghế gỗ dưới chân cậu gãy đôi kêu răng rắc thật đáng sợ vô cùng luôn.",
"Mẹ hỏi Nam đang giấu điều gì, cậu cúi đầu im lặng, mỗi giây im lặng lại làm dấu chân cậu lún sâu thêm xuống nền nhà.",
"Nam cố bò ra sân cho thoáng, mặt đất lún thành rãnh dài, hàng xóm chạy đến xem mà không ai dám bước lại gần cậu cả.",
"Ông Tư nhắc luật lần hai: lời nói dối càng giấu lâu càng nặng, chia sẻ gánh nặng với người thân sẽ nhẹ đi một nửa ngay.",
"Linh ngồi xuống cạnh anh, nắm tay Nam thật chặt, kỳ lạ là cơ thể cậu nhẹ bớt, dấu chân không còn lún sâu nữa rồi.",
"Mẹ cũng ngồi xuống ôm vai con trai, Nam bắt đầu khóc, cậu thú nhận mình làm mất tiền quỹ lớp mà chưa dám nói với ai.",
"Cả nhà sững sờ nhưng không ai mắng cậu, Mẹ bảo mất tiền còn kiếm lại được, giấu giếm mới làm lòng người nặng trĩu nhất đời.",
"Nam kể hết mọi chuyện, cậu đã làm rơi phong bì tiền trên đường về, tìm mãi không thấy nên sợ hãi nói dối mọi người xung quanh.",
"Cơ thể Nam nhẹ dần từng chút, cậu đứng dậy được một nửa, nhưng đôi chân vẫn nặng như đeo chì không bước đi nổi nữa rồi.",
"Ông Tư bảo còn một phần chưa nói thật, Nam đỏ mặt thú nhận cậu từng nghi ngờ Linh lấy tiền dù biết em gái không làm vậy.",
"Linh nghe xong buồn lắm nhưng vẫn nắm tay anh, cô nói em tha thứ cho anh, điều quan trọng là anh đã dám nói thật rồi.",
"Nam nhẹ bẫng như vừa trút mười bao gạo, cậu nhảy lên vui mừng, sàn nhà nứt nẻ bỗng lành lại như chưa từng xảy ra chuyện gì.",
"Cả nhà cùng Nam quay lại con đường hôm qua tìm phong bì tiền, Linh là người nhìn thấy nó kẹt dưới cống thoát nước ven đường nhỏ.",
"Tiền quỹ lớp còn nguyên không thiếu một đồng, Nam mừng đến khóc, cậu hứa từ nay có chuyện gì cũng nói thật với gia đình mình.",
"Ngày hôm sau Nam đến lớp kể thật mọi chuyện với cô giáo, cả lớp vỗ tay vì sự dũng cảm nhận lỗi của cậu bạn nhỏ này.",
"Mẹ nấu bữa cơm ngon đãi cả nhà, Ông Tư ghi luật người nặng vào sổ, dặn hai cháu nói thật luôn nhẹ lòng nhất trên đời.",
"Bạn đã từng giấu một chuyện khiến lòng nặng trĩu chưa? Bình luận điều bạn muốn nói thật nhất ngay hôm nay cho mọi người nhé!"]),
E(292,"Bức Tường Mọc Hoa Khi Nói Lời Tử Tế","LUẬT: Bức tường mọc hoa mỗi khi nghe lời tử tế thật lòng, nói lời cay nghiệt hoa sẽ héo và tường nứt ra",[
"Linh vừa khen chiếc váy của bạn hàng xóm, bức tường nhà cô bỗng nở đầy hoa hồng thơm ngát, Nam và Mẹ sững sờ nhìn nhau.",
"Sáng nay thị trấn Mười Ba thức dậy, mọi bức tường đều trơ trụi xám xịt, chỉ riêng nhà Nam Linh có hoa nở rực rỡ khắp nơi.",
"Ông Tư giải thích luật Roloc: bức tường mọc hoa khi nghe lời tử tế thật lòng, nói lời cay nghiệt hoa sẽ héo và tường nứt ra.",
"Nam thử khen Mẹ nấu ăn ngon nhất xóm, lập tức hoa cúc vàng nở dọc chân tường bếp, hương thơm lan khắp căn nhà nhỏ ấm cúng.",
"Mẹ mỉm cười cảm ơn hai con, hoa tường vi tím bung nở trên tường phòng khách, cả nhà vui như đang ở giữa khu vườn cổ tích.",
"Linh chạy sang khen ông hàng xóm khó tính có vườn rau đẹp, bức tường nhà ông cũng nở hoa, ông ngượng ngùng cười lần đầu tiên luôn.",
"Ông Tư nhắc luật lần hai: lời tử tế phải thật lòng mới có hoa, khen giả tạo chỉ làm hoa nở rồi héo ngay lập tức thôi.",
"Nam thử khen giả tạo chiếc xe cũ của Ông Tư, hoa vừa nở đã héo rũ, cậu xấu hổ nhận ra mình không thật lòng chút nào cả.",
"Hai anh em cãi nhau vì tranh điều khiển tivi, lời cay nghiệt vừa thốt ra, hoa trên tường héo úa và vết nứt xuất hiện dài ngoằng.",
"Mẹ vội can hai con, bảo lời nói làm đau nhau còn hơn dao cắt, hoa héo rồi trồng lại khó lắm các con có biết không.",
"Nam xin lỗi Linh thật lòng, Linh cũng xin lỗi anh, những bông hoa mới nở lại trên vết nứt, che kín chỗ tường vừa bị tổn thương.",
"Cả xóm học theo nói lời tử tế với nhau, thị trấn Mười Ba biến thành vườn hoa khổng lồ, ai đi qua cũng phải dừng lại ngắm nhìn.",
"Người bán hàng khen khách, khách cảm ơn người bán, hoa nở khắp chợ, buổi chợ hôm ấy vui vẻ lạ thường không ai cãi vã gì nữa.",
"Ông hàng xóm khó tính mang rau sang tặng nhà Nam Linh, ông nói cảm ơn lời khen của Linh đã làm ông vui cả ngày hôm nay.",
"Chiều xuống, hoa trên tường phát sáng nhẹ trong hoàng hôn, cả nhà ngồi ngoài sân uống trà ngắm hoa, lòng ai cũng nhẹ nhàng thanh thản lắm.",
"Một cơn gió lớn thổi qua làm vài cánh hoa rơi, Linh nhặt ép vào sổ tay, cô muốn giữ lại ngày thị trấn nở hoa này mãi.",
"Nam viết lên bảng nhỏ trước nhà: hôm nay bạn đã nói lời tử tế nào chưa, người qua đường đọc xong đều mỉm cười với nhau thân thiện.",
"Từ đó thị trấn Mười Ba nổi tiếng là nơi tường mọc hoa, khách phương xa đến thăm chỉ để nghe những lời tử tế thật lòng nhất.",
"Ông Tư ghi luật bức tường hoa vào sổ, dặn hai cháu lời tử tế không tốn tiền mà làm đẹp cả thế gian này đấy nhé các cháu.",
"Hôm nay bạn muốn nói lời tử tế thật lòng với ai nhất? Bình luận lời khen của bạn để hoa nở khắp nơi nhé mọi người ơi!"]),
E(293,"Cái Bóng Biết Viết Chữ","LUẬT: Bóng biết viết chữ những điều chủ nhân không dám nói, đọc và đối mặt với nó bóng sẽ trở lại bình thường",[
"Nam nhìn xuống sàn nhà, cái bóng của cậu đang tự viết chữ xin lỗi lên nền gạch, Linh và Mẹ đứng chết lặng không nói nên lời.",
"Đêm qua Nam cãi nhau với Linh rồi bỏ về phòng, sáng nay bóng của cậu bắt đầu viết những dòng chữ lạ khắp sàn nhà lạnh lẽo ấy.",
"Ông Tư giải thích luật Roloc: bóng biết viết chữ những điều chủ nhân không dám nói, đọc và đối mặt nó sẽ trở lại bình thường thôi.",
"Bóng của Linh cũng viết chữ em buồn lắm lên tường, cô bé đỏ mắt nhìn anh trai, hai anh em vẫn chưa ai chịu nói lời nào.",
"Mẹ nhìn bóng của mình viết chữ mẹ mệt quá trên sàn bếp, bà giật mình nhận ra mình chưa từng nói điều ấy với ai cả đâu.",
"Nam cố lau chữ trên sàn nhưng chữ lại hiện ra chỗ khác, càng lau càng nhiều dòng chữ xin lỗi xuất hiện khắp căn nhà nhỏ này.",
"Ông Tư nhắc luật lần hai: bóng viết thay tiếng lòng, càng trốn tránh chữ càng to, đối mặt rồi chữ sẽ tự biến mất nhẹ nhàng thôi.",
"Linh đọc to dòng chữ của bóng mình, cô khóc nói em buồn vì anh không nghe em giải thích chuyện hôm qua ở trường học nữa rồi.",
"Nam nghe em nói mới hiểu mình đã hiểu lầm, cậu đọc dòng chữ xin lỗi của bóng mình rồi quay sang xin lỗi Linh thật lòng luôn.",
"Hai anh em ôm nhau khóc rồi cười, chữ trên sàn nhà mờ dần biến mất, cái bóng trở lại lặng lẽ dưới chân như mọi ngày thường nhật.",
"Mẹ đọc dòng chữ mẹ mệt quá, bà ngồi xuống nghỉ ngơi, hai con vội pha trà và phụ Mẹ làm việc nhà thay cho bà nghỉ ngơi.",
"Ông Tư nhìn bóng mình viết chữ nhớ bạn cũ, ông mỉm cười gọi điện cho người bạn năm xưa, hẹn nhau uống trà ôn chuyện cũ vui vẻ.",
"Cả nhà ngồi quanh bàn kể nhau nghe điều mình không dám nói, căn nhà ấm áp lạ thường, không còn dòng chữ nào trên sàn nữa rồi.",
"Hàng xóm cũng thấy bóng mình viết chữ, thị trấn Mười Ba hôm ấy đầy những lời xin lỗi và cảm ơn được nói ra thật lòng nhất.",
"Nam viết nhật ký mỗi tối để nói ra điều trong lòng, cậu bảo viết ra rồi lòng nhẹ hơn, không cần cái bóng viết thay nữa đâu.",
"Linh vẽ tranh tặng anh trai làm hòa, bức tranh vẽ hai anh em nắm tay nhau dưới nắng, Nam treo ngay đầu giường ngủ của mình luôn.",
"Mẹ học cách nói mình mệt khi cần nghỉ ngơi, hai con cũng học cách lắng nghe, gia đình nhỏ càng thêm gắn bó yêu thương nhau hơn.",
"Ông Tư ghi luật cái bóng viết chữ vào sổ, dặn hai cháu điều không dám nói sẽ tìm cách tự nói ra bằng mọi giá đấy nhé.",
"Từ đó mỗi tối cả nhà dành thời gian kể nhau nghe một điều trong lòng, không để cái bóng phải viết thay bất cứ ai nữa cả.",
"Điều gì bạn không dám nói ra với người thân của mình nhất? Bình luận chia sẻ, biết đâu nói ra sẽ nhẹ lòng hơn nhiều nhé!"]),
E(294,"Ngôi Sao Rơi Vào Giếng Ước","LUẬT: Sao rơi vào giếng ước chỉ ban điều ước cho người khác, ước cho riêng mình sao sẽ tắt và giếng cạn nước",[
"Một ngôi sao sáng chói rơi thẳng xuống giếng sau nhà, nước giếng phát sáng xanh biếc, Nam Linh và Mẹ chạy đến nhìn không chớp mắt luôn.",
"Đêm nay thị trấn Mười Ba có mưa sao băng, nhưng chỉ một ngôi sao rơi xuống đúng chiếc giếng cũ sau nhà Nam Linh mà thôi đấy.",
"Ông Tư giải thích luật Roloc: sao rơi vào giếng chỉ ban điều ước cho người khác, ước cho riêng mình sao sẽ tắt và giếng cạn nước.",
"Nam vội ước mình có máy chơi game mới nhất, ngôi sao trong giếng lập tức mờ đi, nước giếng rút xuống thấy rõ bằng mắt thường luôn rồi.",
"Linh kéo tay anh lại, bảo luật nói rõ rồi, ước cho người khác mới được, anh đừng tham lam làm sao tắt mất của cả nhà mình.",
"Mẹ ước cho Ông Tư khỏe mạnh sống lâu, ngôi sao sáng rực trở lại, nước giếng dâng lên mát lạnh trong vắt như chưa từng cạn đi vậy.",
"Ông Tư nhắc luật lần hai: điều ước đẹp nhất là ước cho người mình thương, lòng tham sẽ làm tắt mọi ngôi sao trên trời cao kia.",
"Linh ước cho Nam học giỏi và vui vẻ, ngôi sao nhấp nháy vui mừng, một luồng sáng nhỏ bay lên đậu trên vai Nam ấm áp lạ thường.",
"Nam ngượng ngùng ước cho Linh luôn mỉm cười hạnh phúc, ngôi sao sáng hơn nữa, cả khu vườn sau nhà bừng sáng như ban ngày vậy đó.",
"Hàng xóm nghe tin chạy đến giếng ước, ai cũng ước cho người thân của mình, ngôi sao sáng rực cả một góc thị trấn Mười Ba nhỏ bé.",
"Một cậu bé ước cho mẹ mình hết bệnh, nước giếng dâng trào mát lạnh, mọi người vỗ tay mừng cho tấm lòng hiếu thảo của cậu bé nhỏ.",
"Một bà cụ ước cho cháu gái thi đỗ, ngôi sao bay lên cao một chút rồi lại rơi xuống giếng, như đang gật đầu đồng ý với bà cụ.",
"Cả thị trấn lần lượt ước cho nhau, không ai ước cho riêng mình, đêm ấy thị trấn Mười Ba sáng nhất trong lịch sử của nó luôn rồi.",
"Đến lượt Ông Tư, ông ước cho cả thị trấn bình an hạnh phúc, ngôi sao bay vút lên trời, để lại vệt sáng dài đẹp như dải lụa bạc.",
"Nước giếng vẫn trong vắt mát lạnh, Mẹ múc nước pha trà mời hàng xóm, ai uống cũng thấy lòng nhẹ nhàng thanh thản lạ thường vô cùng luôn.",
"Nam nhận ra ước cho người khác vui hơn ước cho mình nhiều, cậu viết điều ước cho bạn bè vào sổ tay nhỏ của mình mỗi tối.",
"Linh vẽ ngôi sao rơi vào giếng tặng Mẹ, bức tranh được treo ở phòng khách, ai đến nhà cũng hỏi về đêm kỳ diệu hôm ấy cả.",
"Từ đó chiếc giếng sau nhà được gọi là giếng ước, mỗi năm mưa sao băng mọi người lại đến ước cho nhau những điều tốt đẹp nhất đời.",
"Ông Tư ghi luật ngôi sao giếng ước vào sổ, dặn hai cháu cho đi điều ước là nhận lại niềm vui gấp nhiều lần đấy nhé các cháu.",
"Nếu được một điều ước, bạn sẽ ước cho ai đầu tiên nhất? Bình luận điều ước của bạn cho người ấy ngay hôm nay nhé mọi người!"]),
E(295,"Chiếc Thang Máy Đi Xuống Ký Ức","LUẬT: Thang máy đi xuống từng tầng ký ức, muốn trở lên phải tha thứ cho một kỷ niệm buồn ở mỗi tầng",[
"Nam bước vào thang máy chung cư, bảng số tầng hiện chữ ký ức, thang đi xuống mãi không dừng, Linh nắm chặt tay anh hoảng hốt vô cùng.",
"Chiều nay hai anh em đi thăm nhà bạn ở chung cư mười hai tầng, thang máy bỗng rung lên rồi đi xuống những tầng không có trong tòa nhà.",
"Ông Tư nói qua điện thoại luật Roloc: thang máy đi xuống từng tầng ký ức, muốn trở lên phải tha thứ một kỷ niệm buồn ở mỗi tầng.",
"Tầng đầu tiên mở ra là sân trường năm lớp một, Nam thấy mình bị bạn bè trêu chọc vì chiếc cặp sách cũ rách của cậu ngày xưa.",
"Linh nắm tay anh động viên, Nam hít thở sâu tha thứ cho những người bạn cũ, thang máy rung nhẹ rồi đi lên được một tầng đầu tiên.",
"Tầng tiếp theo là phòng học nơi Linh bị điểm kém, cô bé khóc vì xấu hổ, Nam ôm em bảo điểm số không định nghĩa con người em.",
"Linh tha thứ cho chính mình vì đã quá khắt khe, thang máy đi lên thêm một tầng, ánh đèn trong thang sáng hơn một chút nữa rồi.",
"Tầng nữa hiện ra căn bếp cũ, Mẹ đang khóc một mình vì mệt mỏi, hai anh em nhìn nhau thương Mẹ vô cùng không nói nên lời được.",
"Hai anh em hứa sẽ phụ giúp Mẹ nhiều hơn, tha thứ cho những lần mình vô tâm, thang máy lại đi lên gần mặt đất hơn nữa rồi đấy.",
"Tầng cuối cùng là ngày Ông Tư mất người bạn thân nhất, ông ngồi lặng lẽ bên cửa sổ, hai cháu ôm ông qua màn ký ức mờ ảo ấy.",
"Ông Tư qua điện thoại nói ông đã tha thứ cho số phận từ lâu, thang máy bỗng sáng rực, cửa mở ra đúng tầng trệt chung cư quen thuộc.",
"Hai anh em bước ra ngoài trời nắng, cảm giác nhẹ nhõm như vừa trút bỏ gánh nặng nhiều năm, họ gọi điện cảm ơn Ông Tư ngay lập tức luôn.",
"Mẹ nghe kể chuyện thang máy ký ức, bà ôm hai con thật chặt, hứa từ nay cả nhà sẽ chia sẻ mọi buồn vui với nhau thật lòng nhất.",
"Nam viết thư cho người bạn từng trêu chọc mình năm xưa, cậu nói mình đã tha thứ, hai người trở thành bạn tốt của nhau từ đó luôn.",
"Linh không còn sợ điểm kém nữa, cô học tập chăm chỉ vì yêu thích chứ không vì sợ hãi, kết quả của cô tiến bộ rõ rệt từng ngày.",
"Cả nhà cùng nhau dọn dẹp những kỷ niệm buồn, giữ lại những điều đẹp đẽ, căn nhà nhỏ tràn ngập tiếng cười và sự ấm áp yêu thương nhau.",
"Ông Tư ghi luật thang máy ký ức vào sổ, dặn hai cháu tha thứ không phải quên đi mà là buông bỏ gánh nặng trong lòng mình xuống.",
"Từ đó mỗi khi buồn, Nam và Linh lại nhớ chuyến thang máy kỳ lạ, họ học cách tha thứ cho người khác và cho chính mình nữa.",
"Thị trấn Mười Ba kể nhau nghe câu chuyện thang máy ký ức, ai cũng học được bài học tha thứ quý giá cho cuộc sống của mình sau này.",
"Kỷ niệm buồn nào bạn vẫn chưa tha thứ được cho ai đó? Bình luận chia sẻ, biết đâu hôm nay là lúc buông bỏ nhẹ nhàng nhé!"]),
E(296,"Cánh Đồng Gió Thổi Ngược Lời Nói","LUẬT: Gió thổi ngược lời nói dối về phía người nói, lời nói thật sẽ bay xa mang theo hạt giống tốt lành khắp nơi",[
"Nam nói dối Linh rằng mình không ăn vụng bánh, lập tức cơn gió thổi ngược câu nói vào mặt cậu, Linh và Mẹ sững sờ nhìn nhau luôn.",
"Sáng nay cánh đồng sau thị trấn Mười Ba nổi gió lạ, gió chỉ thổi ngược những lời nói dối, còn lời nói thật bay xa tít tắp chân trời.",
"Ông Tư giải thích luật Roloc: gió thổi ngược lời nói dối về phía người nói, lời nói thật bay xa mang hạt giống tốt lành khắp nơi.",
"Linh nói thật rằng cô yêu quý anh trai mình, lời nói bay theo gió thành những hạt giống nhỏ rơi xuống cánh đồng xanh mướt phía xa kia.",
"Mẹ nói lời cảm ơn Ông Tư thật lòng, hạt giống từ lời nói của bà nảy mầm thành hoa dại nở rực rỡ dọc bờ ruộng nhỏ xinh đẹp.",
"Nam thử nói dối lần nữa xem sao, gió thổi mạnh làm cậu ngã ngồi xuống đất, cả nhà bật cười còn cậu thì xấu hổ đỏ mặt luôn.",
"Ông Tư nhắc luật lần hai: lời nói dối luôn quay về làm đau người nói, lời nói thật gieo mầm tốt lành cho cả thế gian này đấy.",
"Người bán hàng ở chợ nói dối về giá cả, gió thổi ngược làm sạp hàng của ông rung lắc, ông vội nói thật giá với khách hàng ngay.",
"Khách hàng cảm ơn sự trung thực của người bán, lời cảm ơn bay theo gió gieo hạt khắp chợ, buổi chợ hôm ấy đông vui lạ thường vô cùng.",
"Hai anh em ra cánh đồng nói những lời tốt đẹp cho nhau, hạt giống bay khắp nơi, cánh đồng nở hoa rực rỡ như tấm thảm màu sắc vậy.",
"Mẹ đứng giữa cánh đồng nói lời yêu thương gia đình, hoa nở thành hình trái tim lớn, cả nhà chụp ảnh kỷ niệm ngày gió kỳ lạ này.",
"Hàng xóm học theo nói thật với nhau, thị trấn Mười Ba hôm ấy không còn lời nói dối nào, ai cũng nhẹ lòng thanh thản vui vẻ lạ thường.",
"Một cậu bé thú nhận làm vỡ bình hoa của mẹ, lời nói thật bay xa gieo mầm, mẹ cậu ôm con tha thứ vì sự trung thực ấy.",
"Chiều xuống gió lặng dần, cánh đồng hoa vẫn nở rực rỡ trong hoàng hôn, cả nhà ngồi ngắm cảnh đẹp như tranh vẽ của thị trấn nhỏ này.",
"Nam hứa từ nay luôn nói thật dù khó khăn thế nào, Linh cũng hứa vậy, hai anh em ngoắc tay nhau dưới bầu trời đầy sao sáng lấp lánh.",
"Ông Tư ghi luật gió thổi ngược lời nói vào sổ, dặn hai cháu lời nói thật luôn bay xa và gieo mầm tốt lành cho đời này nhé.",
"Từ đó cánh đồng sau thị trấn được gọi là cánh đồng lời nói thật, mỗi mùa hoa nở mọi người lại đến nói lời tốt đẹp cho nhau nghe.",
"Khách phương xa đến thăm cánh đồng hoa, họ học được bài học trung thực quý giá từ thị trấn Mười Ba nhỏ bé mà ấm áp này luôn rồi.",
"Mẹ hái một bó hoa đồng nội về cắm trong nhà, hương hoa thơm ngát nhắc cả nhà nhớ ngày gió thổi ngược lời nói dối kỳ lạ ấy.",
"Bạn có dám nói thật một điều khó nói hôm nay không? Bình luận lời nói thật của bạn để gió mang hạt giống tốt lành đi nhé!"]),
E(297,"Chiếc Hộp Nhạc Phát Bài Hát Quên Lãng","LUẬT: Hộp nhạc phát bài hát người nghe đã quên, hát theo đến hết bài ký ức đẹp sẽ trở lại nguyên vẹn như xưa",[
"Linh mở chiếc hộp nhạc cũ trong kho, giai điệu quen thuộc vang lên làm cô khóc, Nam và Mẹ chạy đến không hiểu chuyện gì xảy ra cả.",
"Chiếc hộp nhạc gỗ này của bà ngoại để lại, nhiều năm không ai mở, hôm nay Linh tình cờ tìm thấy nó trong góc kho bụi bặm nhà mình.",
"Ông Tư giải thích luật Roloc: hộp nhạc phát bài hát người nghe đã quên, hát theo đến hết bài ký ức đẹp sẽ trở lại nguyên vẹn như xưa.",
"Mẹ nghe giai điệu hộp nhạc, bà nhớ lại bài hát ru con ngày xưa bà hát cho hai con nghe mỗi đêm trước khi đi ngủ say giấc.",
"Nam nghe hộp nhạc phát bài hát sinh nhật cũ, cậu nhớ bữa tiệc sinh nhật năm lên bảy tuổi có cả nhà quây quần bên chiếc bánh kem lớn.",
"Linh hát theo giai điệu hộp nhạc, ký ức về bà ngoại ùa về, bà dạy cô hát bài này dưới gốc cây xoài sau nhà năm xưa ấy.",
"Ông Tư nhắc luật lần hai: bài hát quên lãng chứa ký ức đẹp nhất, hát bằng cả trái tim ký ức sẽ trở lại rõ ràng như mới hôm qua.",
"Cả nhà cùng hát theo hộp nhạc, những kỷ niệm đẹp lần lượt hiện về, căn phòng nhỏ tràn ngập tiếng hát và nước mắt hạnh phúc của mọi người.",
"Mẹ kể chuyện bà ngoại cho hai con nghe, bà ngoại là người phụ nữ hiền hậu nhất thị trấn, ai cũng yêu quý và kính trọng bà vô cùng.",
"Nam ghi lại lời bài hát vào sổ tay, cậu muốn học thuộc để hát cho Mẹ nghe mỗi khi bà buồn hay mệt mỏi trong cuộc sống này.",
"Linh dạy bạn bè bài hát của bà ngoại, giai điệu lan khắp thị trấn Mười Ba, trẻ con hát vang khắp các con phố nhỏ yên bình ấy.",
"Hàng xóm mang hộp nhạc cũ của nhà mình đến, mỗi chiếc hộp phát một bài hát quên lãng khác nhau, thị trấn thành buổi hòa nhạc ký ức lớn.",
"Một ông cụ nghe lại bài hát thời trẻ, ông khóc mừng vì nhớ lại người vợ quá cố, mọi người xung quanh lặng lẽ chia sẻ niềm xúc động ấy.",
"Chiều xuống hộp nhạc vẫn phát giai điệu nhẹ nhàng, cả nhà ngồi uống trà nghe nhạc, lòng ai cũng ấm áp bình yên lạ thường vô cùng luôn rồi.",
"Mẹ đặt hộp nhạc ở phòng khách trang trọng nhất, từ nay mỗi tối cả nhà sẽ mở hộp nhạc nghe một bài hát kỷ niệm cùng nhau vui vẻ.",
"Nam và Linh học thuộc bài hát của bà ngoại, hai anh em hát tặng Mẹ vào ngày sinh nhật bà, Mẹ khóc vì hạnh phúc ngập tràn lòng mình.",
"Ông Tư ghi luật hộp nhạc quên lãng vào sổ, dặn hai cháu ký ức đẹp không bao giờ mất, chỉ chờ được hát lên trở lại mà thôi nhé.",
"Từ đó thị trấn Mười Ba có lễ hội hộp nhạc mỗi năm, mọi người mang hộp nhạc cũ đến chia sẻ ký ức đẹp với nhau thật ấm áp luôn.",
"Linh vẽ bức tranh bà ngoại bên hộp nhạc tặng Mẹ, bức tranh treo cạnh hộp nhạc, ai đến nhà cũng xúc động khi nghe câu chuyện này kể lại.",
"Bài hát nào gắn với kỷ niệm đẹp nhất của bạn ngày xưa? Bình luận tên bài hát ấy cho mọi người cùng nhớ lại nhé bạn ơi!"]),
E(298,"Con Mèo Mang Thư Từ Ngày Mai","LUẬT: Mèo mang thư từ ngày mai chỉ giao cho người biết trân trọng hôm nay, người chỉ lo lắng ngày mai thư sẽ biến mất",[
"Một con mèo đen đeo túi thư nhỏ gõ cửa nhà Nam Linh, trong túi có phong thư ghi ngày mai, cả nhà sững sờ nhìn nhau không chớp mắt.",
"Con mèo này không ai trong thị trấn từng thấy, nó xuất hiện đúng lúc chuông đồng hồ điểm mười ba tiếng giữa trưa nắng gắt của thị trấn nhỏ.",
"Ông Tư giải thích luật Roloc: mèo mang thư từ ngày mai chỉ giao cho người trân trọng hôm nay, người chỉ lo lắng ngày mai thư sẽ biến mất.",
"Nam vội mở phong thư của mình, nhưng chữ trong thư mờ dần biến mất, vì cậu chỉ nghĩ đến ngày mai mà quên mất hôm nay của mình.",
"Linh bình tĩnh pha trà mời cả nhà, trân trọng buổi trưa yên bình này, phong thư của cô hiện rõ chữ từng dòng một thật kỳ diệu luôn.",
"Thư của Linh viết ngày mai sẽ là ngày đẹp trời, hãy mỉm cười nhiều hơn, cô bé đọc xong cười tươi như nắng sớm mai trong lành mát mẻ.",
"Mẹ nhận thư của mình sau khi nấu bữa cơm ngon cho cả nhà, thư viết cảm ơn mẹ vì những bữa cơm ấm áp mỗi ngày qua đi vậy.",
"Ông Tư nhắc luật lần hai: ngày mai đẹp bắt đầu từ hôm nay trọn vẹn, lo lắng quá nhiều sẽ đánh mất cả hai ngày quý giá của đời người.",
"Nam học cách trân trọng hôm nay, cậu phụ Mẹ rửa bát, chơi với Linh, phong thư của cậu dần hiện rõ chữ trở lại từng chút một rồi.",
"Thư của Nam viết ngày mai cậu sẽ làm được điều mình mong muốn nếu hôm nay cố gắng hết sức, cậu đọc xong quyết tâm học bài chăm chỉ luôn.",
"Hàng xóm cũng nhận thư từ con mèo đen, ai trân trọng hôm nay đều đọc được thư, ai chỉ lo lắng ngày mai thư đều trắng xóa không chữ nào.",
"Một bà cụ nhận thư viết cháu gái sẽ về thăm ngày mai, bà vui mừng chuẩn bị bánh trái, cả xóm đến chúc mừng bà cụ hiền hậu ấy luôn.",
"Con mèo đen ở lại nhà Nam Linh ăn bữa cơm tối, nó ngủ ngoan bên lò sưởi, sáng hôm sau biến mất không để lại dấu vết gì nữa cả.",
"Ngày hôm sau đúng như thư viết, trời đẹp trong xanh, Linh mỉm cười cả ngày, Nam làm được bài toán khó mà cậu mong muốn bấy lâu nay rồi.",
"Mẹ nhận được lời cảm ơn từ hàng xóm vì bữa cơm ngon, bà nhớ lại lá thư kỳ lạ, lòng tràn ngập hạnh phúc ấm áp vô cùng luôn rồi.",
"Cả nhà học bài học trân trọng hôm nay, mỗi tối họ kể nhau nghe điều đẹp nhất trong ngày, không còn lo lắng quá nhiều về ngày mai nữa.",
"Ông Tư ghi luật con mèo mang thư vào sổ, dặn hai cháu hôm nay là món quà, ngày mai là điều bí ẩn chờ đón phía trước đấy nhé.",
"Từ đó thị trấn Mười Ba kể nhau nghe chuyện con mèo đen, ai cũng học cách sống trọn vẹn hôm nay thay vì lo lắng ngày mai mãi thôi.",
"Linh vẽ con mèo đen đeo túi thư tặng Mẹ, bức tranh treo ở phòng khách nhắc cả nhà nhớ bài học trân trọng hiện tại quý giá này luôn.",
"Điều đẹp nhất hôm nay của bạn là gì vậy bạn ơi? Bình luận chia sẻ để trân trọng ngày hôm nay cùng mọi người nhé bạn thân mến!"]),
E(299,"Cây Cầu Vồng Chỉ Hiện Sau Nước Mắt","LUẬT: Cầu vồng chỉ hiện sau nước mắt thật lòng, ai dám khóc và vượt qua nỗi buồn sẽ thấy cầu vồng đẹp nhất đời mình",[
"Linh khóc vì bị bạn thân hiểu lầm, nước mắt vừa rơi xuống đất, một cây cầu vồng rực rỡ hiện ra ngay trên mái nhà của cô bé nhỏ.",
"Sáng nay thị trấn Mười Ba không mưa không nắng, vậy mà cầu vồng xuất hiện khắp nơi, ai khóc thật lòng cũng thấy cầu vồng của riêng mình cả.",
"Ông Tư giải thích luật Roloc: cầu vồng chỉ hiện sau nước mắt thật lòng, ai dám khóc và vượt qua nỗi buồn sẽ thấy cầu vồng đẹp nhất đời.",
"Nam cố nín khóc khi bị điểm kém, cầu vồng của cậu không hiện ra, cậu càng cố giấu nỗi buồn lòng càng nặng trĩu khó chịu vô cùng luôn.",
"Mẹ ôm Nam bảo khóc không có gì xấu hổ cả con trai, Nam khóc òa trong lòng Mẹ, cầu vồng bảy sắc hiện ra rực rỡ trên đầu cậu ngay.",
"Linh gọi điện làm hòa với bạn thân, hai đứa khóc rồi cười với nhau, cầu vồng đôi hiện ra nối hai mái nhà của hai cô bạn nhỏ ấy.",
"Ông Tư nhắc luật lần hai: nước mắt thật lòng rửa sạch nỗi buồn, sau cơn khóc lòng người sáng trong như bầu trời sau mưa vậy đấy các cháu.",
"Một cậu bé khóc vì nhớ mẹ đi làm xa, cầu vồng hiện ra dẫn đường về nhà, mẹ cậu vừa về đến cổng ôm con vào lòng thật chặt luôn.",
"Bà cụ khóc vì nhớ người chồng quá cố, cầu vồng dịu dàng hiện trên vườn hoa của bà, bà mỉm cười thanh thản sau bao năm chờ đợi mòn mỏi.",
"Cả thị trấn hôm ấy đầy cầu vồng rực rỡ, mọi người dám khóc dám nói ra nỗi buồn, lòng ai cũng nhẹ nhõm hơn rất nhiều so với trước kia.",
"Nam và Linh chạy dưới những cây cầu vồng, màu sắc phản chiếu lên mặt hai anh em, tiếng cười vang khắp con phố nhỏ yên bình của thị trấn.",
"Mẹ chụp ảnh cầu vồng trên mái nhà mình, bức ảnh đẹp đến mức hàng xóm xin in ra treo trong nhà làm kỷ niệm ngày kỳ diệu hôm ấy luôn.",
"Chiều xuống cầu vồng mờ dần trong hoàng hôn, nhưng lòng mọi người vẫn sáng rực, nỗi buồn đã được khóc ra và vượt qua nhẹ nhàng thanh thản rồi.",
"Cả nhà ăn cơm tối kể nhau nghe chuyện cầu vồng, ai cũng học được bài học dám đối mặt với nỗi buồn thay vì giấu kín trong lòng mình mãi.",
"Nam viết nhật ký về ngày cầu vồng, cậu bảo khóc xong thấy nhẹ lòng hơn nhiều, từ nay cậu không giấu nỗi buồn nữa đâu nhé mọi người ơi.",
"Linh vẽ cầu vồng tặng bạn thân làm hòa, hai cô bạn lại thân thiết như xưa, tình bạn của họ đẹp hơn cả cầu vồng bảy sắc kia nữa.",
"Ông Tư ghi luật cầu vồng sau nước mắt vào sổ, dặn hai cháu sau nỗi buồn luôn có điều đẹp đẽ chờ đón nếu dám vượt qua nó nhé.",
"Từ đó thị trấn Mười Ba không ai sợ khóc nữa, họ hiểu nước mắt là cách lòng người rửa sạch để đón cầu vồng đẹp nhất đời mình đến.",
"Mẹ treo bức ảnh cầu vồng ở phòng khách, mỗi khi buồn cả nhà lại nhìn ảnh nhớ rằng sau nước mắt luôn có ánh sáng chờ đợi phía trước kia.",
"Lần gần nhất bạn khóc thật lòng là khi nào vậy? Bình luận chia sẻ, biết đâu sau nước mắt cầu vồng của bạn sắp hiện ra rồi đấy!"]),
E(300,"Mọi Lời Nói Đều Có Bóng","LUẬT: Mọi lời nói đều có bóng đi theo người nghe, lời tử tế bóng sáng, lời cay nghiệt bóng đen bám theo không rời được đâu",[
"Nam vừa nói lời cay nghiệt với Linh, một cái bóng đen nhỏ bám theo cô bé khắp nhà, Mẹ và Ông Tư hoảng hốt chạy đến xem ngay lập tức.",
"Sáng nay thị trấn Mười Ba thức dậy với luật mới, mọi lời nói đều có bóng, lời tử tế bóng sáng vàng, lời cay nghiệt bóng đen u ám đáng sợ.",
"Ông Tư giải thích luật Roloc: mọi lời nói đều có bóng đi theo người nghe, lời tử tế bóng sáng, lời cay nghiệt bóng đen bám theo không rời được.",
"Linh nói lời cảm ơn Mẹ thật lòng, bóng sáng vàng ấm áp đi theo Mẹ khắp bếp, bà mỉm cười hạnh phúc suốt buổi sáng hôm ấy luôn rồi đấy.",
"Nam nhìn bóng đen bám theo Linh mà hối hận vô cùng, cậu xin lỗi em gái thật lòng, bóng đen mờ dần rồi biến mất không còn dấu vết gì.",
"Mẹ nói lời yêu thương với Ông Tư, bóng sáng đi theo ông ra vườn, hoa trong vườn nở rực rỡ dưới ánh sáng ấm áp của lời nói tử tế ấy.",
"Ông Tư nhắc luật lần hai: lời nói không mất đi đâu cả, nó đi theo người nghe rất lâu, hãy nói lời tử tế để bóng sáng theo họ mãi.",
"Người bán hàng nói lời cay nghiệt với khách, bóng đen bám theo khách khắp chợ, ông vội xin lỗi và tặng khách món quà nhỏ để chuộc lỗi lầm.",
"Thầy giáo nói lời động viên học trò, bóng sáng vàng đi theo các em về nhà, buổi tối hôm ấy nhà nào cũng ấm áp tiếng cười vui vẻ luôn.",
"Hai anh em thi nhau nói lời tử tế với hàng xóm, bóng sáng bay khắp con phố nhỏ, thị trấn Mười Ba sáng rực như lễ hội đèn lồng vậy đó.",
"Một cậu bé nói lời xin lỗi mẹ vì nghịch ngợm, bóng đen bám theo mẹ biến mất, thay bằng bóng sáng ấm áp của tình mẫu tử thiêng liêng nhất.",
"Cả thị trấn học cách cân nhắc lời nói trước khi thốt ra, không còn lời cay nghiệt nào nữa, chỉ toàn bóng sáng vàng ấm áp khắp mọi nơi chốn.",
"Chiều xuống bóng sáng của những lời tử tế vẫn lấp lánh khắp thị trấn, trẻ con chạy nhảy dưới ánh sáng ấy cười vang không ngớt chút nào cả luôn.",
"Cả nhà ăn cơm tối nói lời cảm ơn nhau, bóng sáng quây quần quanh bàn ăn, bữa cơm hôm ấy ngon và ấm áp nhất từ trước đến nay rồi.",
"Nam viết lên bảng trước nhà: lời nói có bóng, hãy nói lời tử tế, người qua đường đọc xong đều mỉm cười nói lời hay ý đẹp với nhau.",
"Linh vẽ bức tranh thị trấn đầy bóng sáng vàng tặng Mẹ, bức tranh đẹp lung linh như chứa cả ánh nắng mùa xuân trong từng nét vẽ nhỏ xinh.",
"Ông Tư ghi luật lời nói có bóng vào sổ, dặn hai cháu lời nói tử tế là món quà đi theo người nghe suốt cả cuộc đời dài phía trước.",
"Từ đó thị trấn Mười Ba nổi tiếng là nơi lời nói sáng nhất, khách phương xa đến chỉ để nghe những lời tử tế ấm áp lòng người nơi đây.",
"Mẹ treo bức tranh của Linh ở phòng khách, mỗi ngày nhìn tranh cả nhà lại nhắc nhau nói lời tử tế với mọi người xung quanh mình thật lòng nhất.",
"Hôm nay bạn sẽ nói lời tử tế với ai đầu tiên nhất? Bình luận lời nói ấy để bóng sáng đi theo họ suốt ngày hôm nay nhé bạn!"]),
]
PADFIX={291:0.45,292:0.4,293:0.4,294:0.35,295:0.3,296:0.3,297:0.25,298:0.25,299:0.2,300:0.15}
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
