#!/usr/bin/env python3
# Convert 211-220 Roloc (ChatGPT scripts from parent handoff)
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

EPS=[
(221,"Bàn Ăn Không Được Nói Dối","LUẬT: Ngồi quanh bàn ăn, ai cũng phải nói thật điều mình đang nghĩ",[
("living_room","NLM","Nam vừa ngồi xuống bàn ăn đã buộc phải thú nhận làm mất chìa khóa nhà, bữa tối yên bình thành phiên điều tra căng thẳng."),
("living_room","NLM","Linh cố đổi chủ đề bằng món canh mới nấu, mọi lời tránh né đều biến thành sự thật cô không muốn tiết lộ."),
("street_day","NLO","Ông Tư thông báo luật Roloc hôm nay: ai ngồi quanh bàn đều phải nói thật điều mình nghĩ, dù cố im lặng."),
("living_room","NM","Nam thừa nhận giấu chìa khóa dưới chậu cây vì sợ bị mắng, Mẹ lặng lẽ lắng nghe thay vì nổi giận như cậu tưởng."),
("living_room","LM","Linh bất ngờ thú nhận chính mình ăn hết phần bánh của Nam, rồi đổ lỗi cho con mèo hàng xóm để tránh bị phát hiện."),
("house_front","NL","Sau bữa ăn, hai anh em cùng tìm lại chìa khóa, nhận ra nói thật tuy khó nhưng nhẹ lòng hơn che giấu rất nhiều."),
("living_room","NLM","Mẹ cũng thú nhận đã giả vờ không biết mọi chuyện, bà muốn các con tự học chịu trách nhiệm trước việc mình làm."),
("house_front","NO","Ông Tư giải thích sự thật không nhằm làm ai xấu hổ, mà giúp mọi người hiểu nhau, sửa lỗi trước khi chúng lớn hơn."),
("street_day","NL","Trên đường đi học, Linh quyết định xin lỗi bạn cùng lớp vì mượn bút chưa hỏi, tình bạn của hai người tốt đẹp hơn."),
("classroom","NL","Khi cô giáo hỏi ai làm rơi phấn, Nam lập tức giơ tay nhận lỗi, thay vì nhìn sang người khác như thói quen cũ."),
("classroom","NL","Nam muốn nói món ăn hôm nay quá mặn nhưng sợ đầu bếp buồn, cậu chọn góp ý nhẹ nhàng, chân thành nhất có thể."),
("living_room","NLM","Buổi tối hôm sau, cả nhà chủ động chia sẻ điều chưa nói, bàn ăn thành nơi gắn kết thay vì nơi mọi người sợ hãi."),
("market","LO","Linh trả lại tiền thừa cho người bán rau dù không ai phát hiện, trung thực cần bắt đầu ngay cả khi không ai chứng kiến."),
("street_day","NL","Một người bạn nhờ Nam nói dối giúp trốn học, cậu từ chối, khuyên bạn thành thật với gia đình trước khi mọi chuyện nghiêm trọng."),
("living_room","NM","Nam thú nhận sợ bị xem là đứa trẻ hư, Mẹ ôm cậu nói sai lầm không quyết định giá trị của một con người."),
("house_front","LO","Ông Tư kể ngày trẻ từng đánh mất một người bạn chỉ vì lời nói dối nhỏ, điều đó khiến ông hối tiếc suốt nhiều năm."),
("living_room","NLMO","Trong bữa ăn cuối tuần, Nam bất ngờ tiết lộ đã làm vỡ chiếc bình quý của Ông Tư, căn phòng chìm trong im lặng nặng nề."),
("living_room","NLMO","Thay vì trách mắng, Ông Tư cảm ơn Nam dũng cảm nói thật, cùng cả nhà sửa chiếc bình thành chậu cây nhỏ xinh."),
("house_front","NL","Nhìn thành phố lên đèn, hai anh em hứa luôn thành thật với nhau, kể cả khi sự thật khiến họ đối mặt hậu quả."),
("living_room","NLMO","Nếu bàn ăn nhà bạn cũng buộc mọi người nói thật, bạn sẽ thú nhận điều gì đầu tiên? Bình luận cho Nam và Linh nhé!"),
]),
(222,"Ngày Mọi Người Đổi Giọng","LUẬT: Giọng nói chuyển sang người mà mình thường không chịu lắng nghe nhất",[
("bedroom","NL","Nam vừa mở miệng chào buổi sáng thì giọng Linh phát ra, Linh lại nói bằng giọng trầm của anh trai, cả hai hoảng loạn."),
("living_room","NLM","Mẹ tưởng các con đang trêu mình, khi chính bà cất tiếng bằng giọng Ông Tư, cả gia đình mới hiểu Roloc lại thay đổi."),
("street_day","NLMO","Ông Tư thông báo luật hôm nay: giọng nói mỗi người chuyển sang người họ thường xuyên không chịu lắng nghe nhất trong nhà."),
("street_day","NL","Linh dùng giọng Nam ra lệnh anh làm việc nhà, nhanh chóng nhận ra bị người khác sai khiến chẳng hề dễ chịu chút nào."),
("classroom","NL","Khi Nam trả lời bài bằng giọng Linh, cả lớp bật cười, cậu hiểu cảm giác bị trêu chọc mà em gái từng phải chịu."),
("street_day","NL","Linh thừa nhận thường bắt chước giọng anh chọc cười bạn bè, chưa từng nghĩ điều đó khiến Nam cảm thấy xấu hổ đến vậy."),
("house_front","MO","Ông Tư nói bằng giọng trẻ trung của Mẹ, kể chuyện ngày xưa, mọi người nhận ra sau vẻ nghiêm nghị là tâm hồn vui vẻ."),
("market","NLM","Người bán hàng không tin Mẹ vì giọng quá giống Ông Tư, Nam và Linh phải giải thích luật mới cho mọi người xung quanh."),
("forest","NL","Hai anh em luyện nói chậm rãi bằng giọng của nhau, dần hiểu mỗi người đều có nỗi lo riêng khó bày tỏ thành lời."),
("living_room","NM","Nghe giọng mình phát ra từ Nam, Mẹ nhận ra những lời nhắc nhở hằng ngày đôi khi khiến các con cảm thấy áp lực."),
("living_room","NLM","Nam xin lỗi vì thường cắt ngang lời Linh, Linh hứa không dùng giọng anh biến cậu thành trò đùa trước bạn bè nữa."),
("classroom","LO","Ông Tư cho Linh nghe đoạn ghi âm cũ của bà, giúp cô hiểu giọng nói lưu giữ ký ức, tình yêu qua nhiều năm."),
("street_day","NL","Nam giúp một cụ già tìm đường bằng giọng Linh, sự dịu dàng bất ngờ ấy khiến cậu thay đổi cách nói chuyện với mọi người."),
("classroom","NL","Linh dùng giọng Nam trình bày bài thuyết trình, nội dung chân thành của cô mới khiến cả lớp chăm chú lắng nghe nhất."),
("house_front","MO","Mẹ và Ông Tư cùng cười khi nghe giọng của nhau, hứa sẽ lắng nghe nhiều hơn thay vì vội đưa ra lời khuyên."),
("living_room","NLMO","Bữa tối hỗn loạn vì ai cũng nói bằng giọng người khác, lần đầu tiên cả nhà thật sự lắng nghe từng câu chuyện của nhau."),
("clock_tower","NLMO","Khi chuông thành phố vang lên, mọi người phải nói một điều chân thành bằng giọng hiện tại, giọng gốc mới trở về được."),
("clock_tower","NLMO","Nam cảm ơn Linh luôn ở bên mình, Linh nói cô tự hào về anh, giọng nói cả hai lập tức trở lại bình thường."),
("house_front","NL","Hai anh em ngồi nghe thành phố dần yên tĩnh, hứa từ nay lắng nghe nhau trước khi phán xét bất kỳ điều gì nữa."),
("living_room","NLMO","Nếu một ngày thức dậy với giọng nói của người thân, bạn sẽ nói điều gì đầu tiên? Bình luận để Nam và Linh đọc nhé!"),
]),
(223,"Chiếc Bóng Không Nghe Lời","LUẬT: Bóng rời khỏi chủ nhân khi người đó phớt lờ cảm xúc thật của mình",[
("house_front","NL","Cái bóng của Nam bất ngờ tự đứng dậy, vẫy tay chào Linh rồi chạy mất, để cậu đứng giữa sân không còn bóng."),
("street_day","NL","Hai anh em đuổi theo chiếc bóng qua nhiều con phố, nó càng chạy càng nhanh, liên tục trêu họ bằng động tác kỳ lạ."),
("street_day","NLO","Ông Tư nói luật Roloc: chiếc bóng rời khỏi chủ nhân khi người đó liên tục phớt lờ cảm xúc thật của chính mình."),
("forest","NL","Linh hỏi Nam có đang giấu chuyện gì không, cậu chỉ cười gượng nói mình ổn, dù ánh mắt đầy mệt mỏi rõ ràng."),
("classroom","NL","Không có bóng, Nam thành tâm điểm chú ý của cả lớp, cậu càng muốn trốn tránh thay vì giải thích điều đang xảy ra."),
("street_day","NL","Chiếc bóng xuất hiện trên bức tường, làm động tác khóc, như muốn nói Nam đang buồn nhưng không chịu thừa nhận với ai."),
("living_room","NM","Mẹ nhận ra Nam nhiều ngày không ngủ ngon, cậu vẫn khẳng định mình ổn, nhanh chóng chạy lên phòng tránh cuộc trò chuyện."),
("bedroom","NL","Linh ngồi bên cửa nói cô không cần Nam luôn mạnh mẽ, anh trai cũng có quyền buồn, cần người khác giúp đỡ."),
("house_front","NO","Ông Tư kể chiếc bóng không phản bội Nam, nó chỉ dẫn cậu đến nơi cảm xúc bị chôn giấu cần được nhìn thấy."),
("street_day","NL","Hai anh em lần theo dấu chân đen của chiếc bóng đến sân bóng cũ, nơi Nam từng bị loại khỏi đội vì sai lầm."),
("street_day","NL","Nam thừa nhận vẫn xấu hổ vì cú sút hỏng hôm ấy, luôn sợ mọi người nghĩ mình là người thất bại trong đội."),
("street_day","NL","Linh nhắc một sai lầm không định nghĩa cả con người, đưa quả bóng cho anh để cậu thử sút lại một lần nữa."),
("street_day","NLM","Mẹ xuất hiện nói bà luôn tự hào về Nam, không phải vì thắng thua, mà vì cậu chưa từng bỏ cuộc bao giờ."),
("forest","NL","Chiếc bóng bắt đầu đi chậm lại bên cạnh Nam, nhưng vẫn chưa chịu trở về vị trí cũ dưới đôi chân cậu."),
("house_front","NLO","Ông Tư nói Nam cần cảm ơn chiếc bóng đã buộc cậu đối diện nỗi buồn, thay vì tiếp tục chạy trốn khỏi chính mình."),
("house_front","NL","Nam xin lỗi Linh vì cáu gắt khi cô quan tâm, hứa sẽ nói ra khi buồn thay vì im lặng chịu đựng một mình."),
("clock_tower","NLMO","Khi mặt trời sắp lặn, chiếc bóng đứng đối diện Nam, chờ cậu nói điều thật lòng nhất trước khi biến mất mãi mãi."),
("clock_tower","NLMO","Nam nói mình không hoàn hảo nhưng vẫn xứng đáng được yêu thương, chiếc bóng mỉm cười, nhẹ nhàng trở về dưới chân cậu."),
("street_sunset","NL","Hai anh em bước về nhà cùng chiếc bóng dài trên mặt đường, nhẹ lòng hơn sau khi dám đối diện cảm xúc thật."),
("house_front","NLMO","Nếu chiếc bóng của bạn bỗng bỏ đi, nó sẽ dẫn bạn đến điều gì đang giấu kín? Bình luận câu chuyện của bạn nhé!"),
]),
(224,"Cửa Hàng Bán Ký Ức","LUẬT: Trao đổi ký ức trong một ngày, người bán quên điều quan trọng nhất gắn với nó",[
("market","NL","Linh bước ra khỏi cửa hàng kỳ lạ, không còn nhớ sinh nhật Nam, cậu đứng lặng vì món quà trên tay bỗng vô nghĩa."),
("market","NL","Chủ cửa hàng biến mất, chỉ để lại chiếc lọ chứa ánh sáng vàng, tờ giấy ghi mọi ký ức đều có thể mua bán."),
("street_day","NLO","Ông Tư nói luật Roloc cho phép trao đổi ký ức trong một ngày, người bán quên điều quan trọng nhất gắn với ký ức ấy."),
("living_room","NLM","Linh thừa nhận đã bán ký ức buổi cắm trại đầu tiên lấy tiền mua quà, không ngờ lại quên cả sinh nhật của anh."),
("bedroom","NL","Nam nói cậu không cần món quà đắt tiền, điều quý giá nhất là kỷ niệm hai anh em đã cùng nhau tạo nên."),
("market","NLO","Ba người quay lại cửa hàng, cánh cửa đã biến thành bức tường trống, chỉ còn tiếng chuông nhỏ vang sau con hẻm."),
("market","NL","Họ tìm thấy hàng trăm chiếc lọ ký ức bị bỏ quên, mỗi chiếc chứa tiếng cười, nước mắt, khoảnh khắc không ai còn nhớ."),
("market","NL","Linh nghe tiếng cười của chính mình trong một chiếc lọ, chạm vào chỉ thấy trống rỗng vì ký ức đã bị tách rời."),
("house_front","NLO","Ông Tư nói ký ức không chỉ nằm trong đầu, còn sống trong trái tim những người từng cùng ta trải qua khoảnh khắc ấy."),
("house_front","NLM","Mẹ kể lại buổi cắm trại năm xưa, từ chiếc lều bị gió thổi đến bữa tối cháy khét, Linh dần thấy ấm áp quen thuộc."),
("forest","NL","Nam dựng lại chiếc lều nhỏ trong công viên, cùng Linh nướng bánh, tạo ký ức mới thay vì chỉ cố giành lại ký ức cũ."),
("market","NL","Cửa hàng bất ngờ xuất hiện trở lại, đề nghị trả ký ức nếu Linh trao đổi một kỷ niệm quý giá khác của mình."),
("market","NLO","Linh từ chối đánh đổi thêm, cô hiểu không nên đánh mất một phần trái tim chỉ để sửa chữa sai lầm trước đó."),
("market","NLM","Cả gia đình cùng kể lại kỷ niệm chung trước cửa hàng, các chiếc lọ rung lên như đang đáp lại tình yêu của họ."),
("market","NLO","Ông Tư yêu cầu cửa hàng trả lại mọi ký ức bị lấy đi, tình cảm gia đình không phải món hàng để mua bán trao đổi."),
("market","NL","Chiếc lọ vàng mở ra, ánh sáng bay về phía Linh, mang theo hình ảnh buổi cắm trại cùng tiếng cười cả gia đình."),
("market","NLMO","Khi cửa hàng sắp biến mất, hàng trăm ký ức khác cũng bay ra, tìm về với những người chủ đã vô tình đánh mất chúng."),
("clock_tower","NLMO","Linh ôm Nam chúc mừng sinh nhật muộn, Nam nói món quà tuyệt vời nhất là em gái đã nhớ lại kỷ niệm của họ."),
("living_room","NLMO","Cả nhà cùng xem album ảnh cũ, hứa trân trọng từng khoảnh khắc, ký ức là kho báu không tiền bạc nào mua được."),
("living_room","NLMO","Nếu có thể mua lại một ký ức đã mất, bạn sẽ chọn khoảnh khắc nào trong cuộc đời? Bình luận để cùng chia sẻ nhé!"),
]),
(225,"Mưa Ngược Lên Trời","LUẬT: Thành phố giữ quá nhiều điều chưa nói, mưa cuốn chúng ngược lên trời",[
("house_front","NL","Những giọt mưa bất ngờ bay ngược từ mặt đất lên bầu trời, kéo theo chiếc ô của Linh, cô suýt bị nhấc bổng khỏi sân."),
("street_day","NLM","Nước trong các vũng mưa liên tục bốc lên thành dòng, đường phố khô ráo, mọi vật nhẹ đều bay theo lên cao."),
("street_day","NLMO","Ông Tư nói luật Roloc: khi thành phố giữ quá nhiều điều chưa nói, mưa cuốn chúng ngược lên trời, mọi người phải đối diện."),
("market","NL","Mỗi giọt mưa bay lên đều phát ra câu nói bị giấu kín, từ lời xin lỗi chưa gửi đến nỗi buồn chưa chia sẻ."),
("living_room","NLM","Một giọt mưa mang theo lời Mẹ từng muốn nói với bà ngoại, bà lặng người, quyết định gọi điện ngay buổi chiều."),
("house_front","NO","Ông Tư nghe lời xin lỗi mình chưa kịp nói với người bạn cũ, lặng lẽ viết lá thư dài gửi gia đình ông ấy."),
("forest","NL","Nam và Linh nhận ra họ cũng có nhiều điều chưa nói với nhau, dù mỗi ngày vẫn sống chung một mái nhà."),
("classroom","NL","Linh xin lỗi người bạn cô từng vô tình làm tổn thương, cơn mưa quanh trường dần chậm lại, trở nên dịu dàng hơn."),
("living_room","NLM","Nam thú nhận từng giận Mẹ vì không cho đi chơi, Mẹ mỉm cười nói bà chỉ lo cậu về nhà quá muộn."),
("street_day","NL","Giọt mưa của Nam bay lên mang theo lời cảm ơn chưa nói với Linh, cô nghe thấy rồi bật cười thật tươi."),
("market","LMO","Ông Tư giúp người bán hàng nói lời xin lỗi với khách cũ, những giọt mưa quanh chợ dần rơi xuống bình thường trở lại."),
("supermarket","NLM","Trong siêu thị, mọi người lần lượt nói điều giấu kín, tiếng mưa ngược nhỏ dần, không khí nhẹ nhõm hơn hẳn lúc trước."),
("bus_stop","NL","Tại bến xe, một cụ già nói lời tạm biệt chưa kịp gửi, giọt mưa của ông hóa thành ánh sáng rồi tan biến."),
("forest","NL","Hai anh em hứa từ nay có chuyện gì sẽ nói thẳng với nhau, không để nỗi buồn tích tụ thành cơn mưa ngược."),
("clock_tower","NLMO","Chuông tháp vang lên, những giọt mưa cuối cùng bay ngược mang theo lời chúc của cả thành phố gửi lên bầu trời đêm."),
("street_night","NLMO","Mọi người ngước nhìn bầu trời đầy ánh sáng, mỗi giọt mưa là một điều chưa nói cuối cùng đã được giải tỏa nhẹ nhàng."),
("house_front","NLMO","Nam nói lời xin lỗi với Mẹ, Linh nói lời cảm ơn với Ông Tư, cơn mưa ngược quanh nhà lập tức dừng hẳn."),
("street_night","NLMO","Mưa bắt đầu rơi xuống bình thường, cả thành phố thở phào, những điều chưa nói không còn nặng trĩu trong lòng mọi người nữa."),
("living_room","NLM","Cả nhà ngồi bên cửa sổ ngắm mưa, hứa sẽ nói ra cảm xúc thật thay vì giữ kín trong lòng quá lâu."),
("living_room","NLMO","Nếu cơn mưa ngược mang theo điều bạn chưa nói, đó sẽ là lời gì? Bình luận chia sẻ với Nam và Linh nhé!"),
]),
]
EPS += [
(226,"Chiếc Đèn Chỉ Sáng Khi Có Người Cần","LUẬT: Đèn đường chỉ sáng cho người đang thật sự cần giúp đỡ, tắt với kẻ ích kỷ",[
("street_night","NL","Đèn đường trước nhà bỗng tắt phụt khi Nam bước qua, Linh đứng cạnh lại được ánh sáng vàng bao quanh thật ấm áp."),
("street_night","NLM","Mẹ cầm đèn pin ra sân, ánh sáng cũng né tránh Nam, cả nhà hoang mang không hiểu chuyện gì đang xảy ra tối nay."),
("street_night","NLO","Ông Tư nói luật mới: đèn chỉ sáng cho người thật sự cần giúp đỡ, sẽ tắt với người chỉ nghĩ cho riêng mình."),
("street_night","NL","Nam nhớ chiều nay đã bỏ mặc một cụ già qua đường để kịp chơi game, cậu cúi đầu xấu hổ không nói nên lời."),
("market","NL","Ở chợ đêm, Linh giúp người bán hàng nhặt đồ rơi, đèn quanh cô sáng rực, Nam đứng trong bóng tối lặng lẽ nhìn theo."),
("street_night","NO","Ông Tư khuyên Nam muốn đèn sáng lại, hãy làm một việc tốt thật lòng, không tính toán thiệt hơn cho bản thân mình."),
("bus_stop","NL","Tại bến xe, Nam nhường ghế cho một bà cụ mệt mỏi, ngọn đèn gần đó chớp sáng yếu ớt rồi lại tắt đi."),
("street_night","NLM","Mẹ nói việc tốt không phải để đổi lấy ánh sáng, mà vì người khác đang cần mình giúp đỡ lúc khó khăn nhất."),
("supermarket","NL","Trong siêu thị, Nam giúp một em nhỏ tìm lại mẹ bị lạc, đèn trên trần bừng sáng chiếu thẳng xuống chỗ cậu đứng."),
("street_night","NL","Linh mỉm cười nói ánh sáng đang dần trở lại, Nam hiểu lòng tốt thật sự không cần ai chứng kiến hay khen ngợi."),
("forest","NL","Đi qua đoạn đường rừng tối, Nam dìu Linh tránh vũng nước sâu, đèn hai bên đường lần lượt sáng lên dẫn lối."),
("street_night","LMO","Ông Tư kể ngày trẻ từng bị đèn tắt cả tuần vì ích kỷ, từ đó ông học cách giúp người không cần báo đáp."),
("house_front","NLM","Về gần nhà, Nam thấy một chú mèo mắc kẹt trên mái hiên, cậu trèo lên cứu nó dù trời đã tối mịt."),
("house_front","NL","Chú mèo an toàn trong tay Linh, đèn trước nhà sáng lên một nửa, nhưng vẫn còn chập chờn chưa ổn định hẳn."),
("street_night","NM","Mẹ hỏi Nam có hối hận vì bỏ lỡ buổi chơi game không, cậu lắc đầu nói giúp người khác vui hơn nhiều."),
("clock_tower","NLMO","Dưới tháp đồng hồ, một người lạ đánh rơi ví tiền, Nam nhặt lên đuổi theo trả lại mà không hề do dự chút nào."),
("clock_tower","NLMO","Ngay khi ví tiền về tay chủ nhân, toàn bộ đèn đường Roloc bừng sáng, Nam đứng giữa ánh sáng vàng ấm áp rực rỡ."),
("street_night","NLMO","Linh reo lên đèn đã sáng lại hoàn toàn, Ông Tư gật đầu nói lòng tốt thật lòng luôn tìm được đường trở về."),
("living_room","NLM","Cả nhà ngồi dưới ánh đèn ấm, Nam hứa từ nay sẽ giúp người khác khi có thể, không chờ đợi điều kiện gì."),
("living_room","NLMO","Nếu đèn đường chỉ sáng cho người tốt bụng, bạn có tự tin bước ra phố đêm nay không? Bình luận cho mình biết nhé!"),
]),
(227,"Bước Chân Để Lại Hoa","LUẬT: Mỗi bước chân của người nói lời tử tế sẽ nở một bông hoa",[
("street_day","NL","Nam vừa nói lời cảm ơn với Linh, dưới chân cậu bỗng nở một bông hoa vàng nhỏ xinh giữa vỉa hè xám xịt."),
("street_day","NLM","Linh thử nói lời khen Mẹ, hoa hồng nở dọc lối đi, cả nhà kinh ngạc nhìn con đường bỗng rực rỡ sắc màu."),
("street_day","NLO","Ông Tư thông báo luật mới: mỗi bước chân của người nói lời tử tế sẽ nở một bông hoa trên mặt đất Roloc."),
("classroom","NL","Trong lớp, Nam khen bài vẽ của bạn, hoa tím nở quanh bàn học, cô giáo mỉm cười nhìn cả lớp ngạc nhiên."),
("classroom","NL","Một bạn nói lời chê bai, bước chân để lại vết xám khô cằn, Linh nhận ra lời nói xấu làm hoa héo úa."),
("market","NLM","Ở chợ, Mẹ nói lời cảm ơn người bán hàng, hoa trắng nở thành lối đi, mọi người xung quanh đều mỉm cười theo."),
("street_day","NO","Ông Tư nhắc hoa chỉ nở khi lời tử tế xuất phát từ trái tim, nói cho có lệ sẽ không có tác dụng gì."),
("supermarket","NL","Nam thử nói lời khen giả tạo để khoe với bạn bè, mặt đất vẫn trơ trọi, không một bông hoa nào xuất hiện."),
("bus_stop","NL","Tại bến xe, Linh an ủi một bạn nhỏ đang khóc, hoa xanh nở quanh ghế chờ, bạn nhỏ nín khóc mỉm cười."),
("forest","NL","Đi trong rừng, hai anh em nói lời cảm ơn thiên nhiên, hoa dại nở rộ hai bên đường mòn thật đẹp mắt."),
("street_day","LMO","Ông Tư kể thành phố từng ngập hoa khi mọi người tử tế với nhau, rồi dần khô cằn vì lời nói cay nghiệt."),
("house_front","NLM","Về nhà, Nam xin lỗi Mẹ vì cãi lời buổi sáng, hoa đỏ nở ngay trước cửa, Mẹ ôm cậu thật chặt."),
("living_room","NLM","Cả nhà thi nhau nói lời tử tế, phòng khách dần biến thành vườn hoa nhỏ, hương thơm lan khắp căn nhà ấm cúng."),
("street_sunset","NL","Hoàng hôn xuống, con phố Roloc rực rỡ hoa nở từ những lời tử tế, người dân ra đường ngắm nhìn đầy thích thú."),
("clock_tower","NLMO","Dưới tháp đồng hồ, mọi người cùng nói lời chúc tốt đẹp, quảng trường biến thành biển hoa khổng lồ đẹp như tranh vẽ."),
("clock_tower","NLMO","Nam nói lời cảm ơn Linh vì luôn ở bên mình, bông hoa lớn nhất nở rộ ngay giữa quảng trường đông người."),
("street_night","NLMO","Đêm xuống, những bông hoa phát sáng nhẹ nhàng dẫn lối mọi người về nhà, thành phố đẹp như trong truyện cổ tích vậy."),
("house_front","NLM","Mẹ nói hoa sẽ tàn vào sáng mai, nhưng lời tử tế mọi người trao nhau hôm nay sẽ còn mãi trong lòng."),
("living_room","NLM","Cả nhà hứa mỗi ngày nói ít nhất ba lời tử tế, để Roloc luôn rực rỡ hoa nở khắp mọi con đường."),
("living_room","NLMO","Hôm nay bạn đã nói lời tử tế với ai chưa, hoa có nở dưới chân bạn không? Bình luận chia sẻ ngay nhé!"),
]),
(228,"Chiếc Gương Đổi Tuổi","LUẬT: Soi gương lúc bình minh, tuổi của hai người đứng cạnh sẽ hoán đổi một ngày",[
("bedroom","NL","Sáng sớm, Nam soi gương cùng Linh, bỗng cậu già đi trông thấy, Linh lại trẻ lại như học sinh tiểu học vậy."),
("living_room","NLM","Mẹ hoảng hốt nhìn hai con đổi tuổi, Nam tóc bạc phơ, Linh nhỏ xíu mặc áo rộng thùng thình trông thật buồn cười."),
("house_front","NLO","Ông Tư nói luật mới: soi gương lúc bình minh, tuổi của hai người đứng cạnh sẽ hoán đổi trong đúng một ngày."),
("classroom","NL","Đến lớp, Nam già nua bị bạn bè trêu là ông cụ, Linh nhỏ bé phải ngồi bàn đầu vì không nhìn thấy bảng."),
("classroom","NL","Nam nhận ra làm người lớn mệt mỏi thế nào, lưng đau, mắt mờ, còn Linh thích thú vì được mọi người cưng chiều."),
("market","NLM","Ở chợ, Mẹ phải dắt tay Linh nhỏ đi mua đồ, Nam già chậm chạp xách túi nặng, thở hổn hển không ngừng."),
("house_front","NO","Ông Tư cười nói ngày mai mọi thứ trở lại bình thường, hãy tận hưởng bài học quý giá về tuổi tác hôm nay."),
("street_day","NL","Nam giúp Linh nhỏ qua đường như một ông anh già, Linh nắm tay anh thật chặt, cảm thấy an toàn vô cùng."),
("supermarket","NL","Trong siêu thị, Linh nhỏ đòi mua kẹo, Nam già phải tính toán tiền bạc cẩn thận như người lớn thật sự vậy."),
("bus_stop","NL","Tại bến xe, mọi người nhường ghế cho Nam già, cậu hiểu sự tôn trọng dành cho người cao tuổi quan trọng thế nào."),
("forest","NL","Đi dạo trong rừng, Linh nhỏ chạy nhảy tung tăng, Nam già ngồi nghỉ liên tục, nhớ lại tuổi trẻ của mình hôm qua."),
("living_room","LMO","Ông Tư kể ai cũng sẽ già đi, quan trọng là sống tử tế với mọi người ở mọi lứa tuổi khác nhau."),
("living_room","NLM","Mẹ nấu món ăn mềm cho Nam già, pha sữa cho Linh nhỏ, cả nhà cười nghiêng ngả vì cảnh tượng kỳ lạ này."),
("bedroom","NL","Buổi tối, Linh nhỏ ngủ sớm vì mệt, Nam già đọc sách báo như ông cụ, cảm thấy thời gian trôi thật chậm rãi."),
("clock_tower","NLMO","Chuông tháp điểm mười hai giờ đêm, ánh sáng kỳ lạ bao quanh hai anh em, tuổi tác bắt đầu hoán đổi trở lại dần."),
("bedroom","NLMO","Sáng hôm sau, Nam trẻ lại như cũ, Linh trở về tuổi mười bảy, cả hai ôm nhau mừng rỡ khôn xiết luôn."),
("living_room","NLM","Mẹ nói một ngày đổi tuổi dạy cả nhà biết trân trọng hiện tại, yêu thương nhau ở mọi giai đoạn cuộc đời."),
("street_day","NL","Nam nhường ghế cho cụ già trên xe buýt, Linh giúp một em nhỏ qua đường, cả hai đều mỉm cười thật tươi."),
("house_front","NLMO","Ông Tư nhìn hai anh em trưởng thành hơn sau một ngày kỳ lạ, gật đầu hài lòng với bài học của Roloc."),
("living_room","NLMO","Nếu được đổi tuổi một ngày với người thân, bạn muốn thử làm người lớn hay trẻ lại? Bình luận lựa chọn của bạn nhé!"),
]),
(229,"Tiếng Chuông Gọi Tên Người Tốt","LUẬT: Chuông tháp chỉ vang khi có người làm việc tốt mà không ai biết",[
("clock_tower","NL","Giữa trưa yên tĩnh, chuông tháp bỗng vang lên một tiếng ngân dài, Nam và Linh ngước nhìn đầy ngạc nhiên khó hiểu."),
("street_day","NLM","Mẹ nói sáng nay không ai gõ chuông cả, tiếng chuông tự vang lên như có bàn tay vô hình nào đó vậy."),
("clock_tower","NLO","Ông Tư giải thích luật mới: chuông tháp chỉ vang khi có người làm việc tốt mà không ai biết đến việc ấy."),
("market","NL","Ở chợ, một người lặng lẽ trả lại tiền thừa, chuông tháp vang lên xa xa, mọi người nhìn nhau mỉm cười hiểu chuyện."),
("classroom","NL","Trong lớp, Linh âm thầm giúp bạn học yếu làm bài, tiếng chuông ngân vang ngoài cửa sổ khiến cả lớp ngạc nhiên."),
("street_day","NO","Ông Tư nhắc việc tốt khoe khoang sẽ không làm chuông vang, chỉ lòng tốt thầm lặng mới được thành phố ghi nhận."),
("supermarket","NL","Nam thử làm việc tốt rồi quay video khoe bạn bè, chuông tháp im lặng hoàn toàn, cậu xấu hổ tắt máy ngay."),
("bus_stop","NL","Tại bến xe, một thanh niên nhường chỗ cho bà cụ rồi lặng lẽ đứng xa, chuông vang lên ấm áp khắp phố phường."),
("forest","NL","Hai anh em nhặt rác trong rừng không ai nhìn thấy, tiếng chuông ngân dài xuyên qua tán cây xanh mát rượi."),
("house_front","NLM","Mẹ âm thầm nấu thêm phần cơm cho hàng xóm khó khăn, chuông tháp vang lên như lời cảm ơn gửi đến bà."),
("living_room","LMO","Ông Tư kể thành phố Roloc luôn ghi nhớ lòng tốt thầm lặng, chuông tháp là cách thành phố nói lời cảm ơn."),
("street_night","NL","Đêm xuống, Nam lặng lẽ sửa chiếc xe đạp hỏng của bạn hàng xóm, chuông vang khẽ trong màn đêm yên tĩnh thật dịu dàng."),
("street_day","NL","Linh để lại hộp bút mới trên bàn bạn học nghèo không ký tên, tiếng chuông vang lên khiến cô mỉm cười hạnh phúc."),
("market","NLM","Cả chợ cùng làm việc tốt thầm lặng, chuông tháp vang liên hồi như bản nhạc vui vẻ nhất thành phố từng nghe thấy."),
("clock_tower","NLMO","Hoàng hôn buông xuống, mọi người tụ tập dưới tháp nghe chuông vang, ai cũng tự hào về lòng tốt của thành phố mình."),
("clock_tower","NLMO","Nam và Linh cùng làm một việc tốt bí mật cho Ông Tư, chuông vang lớn nhất trong ngày khiến ông xúc động."),
("house_front","NLMO","Ông Tư nhận món quà vô danh trước cửa, mỉm cười nói ông biết đó là tấm lòng của hai đứa cháu ngoan."),
("living_room","NLM","Cả nhà hứa mỗi ngày làm một việc tốt thầm lặng, để chuông tháp Roloc luôn ngân vang khắp thành phố thân yêu."),
("street_night","NLM","Đêm khuya, tiếng chuông vẫn vang khẽ đâu đó, chứng tỏ vẫn có người tốt đang âm thầm giúp đỡ người khác ngoài kia."),
("living_room","NLMO","Hôm nay bạn đã làm việc tốt thầm lặng nào chưa, chuông có vang lên không? Bình luận chia sẻ với mọi người nhé!"),
]),
(230,"Cánh Cửa Mở Ra Ngày Mai","LUẬT: Cánh cửa cuối phố mở ra đúng một ngày tương lai, chỉ được nhìn, không được bước qua",[
("street_day","NL","Cuối con phố bỗng xuất hiện cánh cửa gỗ kỳ lạ, Nam mở ra thấy chính mình của ngày mai đang mỉm cười vẫy tay."),
("street_day","NLM","Linh nhìn qua cửa thấy ngày mai cả nhà đi dã ngoại vui vẻ, Mẹ kinh ngạc không tin vào mắt mình nữa."),
("street_day","NLO","Ông Tư cảnh báo luật mới: cánh cửa mở ra đúng một ngày tương lai, chỉ được nhìn, tuyệt đối không được bước qua."),
("street_day","NL","Nam tò mò muốn bước qua xem trước bài kiểm tra ngày mai, Linh vội kéo tay anh lại ngăn cản kịp thời."),
("classroom","NL","Trong lớp, Nam vẫn nghĩ về cánh cửa, cậu quyết định học bài chăm chỉ thay vì tìm cách gian lận tương lai."),
("market","NLM","Mẹ nhìn qua cửa thấy ngày mai chợ đông vui, bà chuẩn bị sẵn danh sách mua sắm cho bữa cơm gia đình."),
("house_front","NO","Ông Tư nói biết trước tương lai không quan trọng bằng sống tốt hôm nay, tương lai do chính mình tạo ra mỗi ngày."),
("street_day","NL","Một người hàng xóm nhìn thấy ngày mai mình bị ngã xe, hôm nay liền cẩn thận đội mũ bảo hiểm khi ra đường."),
("supermarket","NL","Linh thấy ngày mai mình quên ví ở siêu thị, hôm nay cô kiểm tra túi thật kỹ trước khi rời khỏi nhà."),
("bus_stop","NL","Tại bến xe, Nam thấy ngày mai xe buýt đến trễ, cậu quyết định dậy sớm hơn để không bị muộn học nữa."),
("forest","NL","Hai anh em thấy ngày mai trời mưa lớn trong rừng, hôm nay liền hoãn chuyến dã ngoại, ở nhà cùng Mẹ nấu ăn."),
("living_room","LMO","Ông Tư kể nhiều người từng cố bước qua cánh cửa, đều bị đẩy trở lại và quên mất những gì đã nhìn thấy."),
("street_sunset","NLM","Hoàng hôn xuống, cánh cửa phát sáng mờ dần, mọi người tranh thủ nhìn lần cuối ngày mai của chính mình thật kỹ càng."),
("house_front","NL","Nam thấy ngày mai mình giúp Linh học bài, cậu mỉm cười hứa sẽ thực hiện đúng điều tốt đẹp ấy vào ngày mai."),
("living_room","NLM","Cả nhà cùng lên kế hoạch cho ngày mai dựa trên những gì đã thấy, không khí ấm cúng, đầy hy vọng mới mẻ."),
("clock_tower","NLMO","Chuông tháp vang lên, cánh cửa cuối phố từ từ biến mất, để lại con phố bình thường như chưa từng có gì xảy ra."),
("street_night","NLMO","Mọi người ra về với bài học quý giá: tương lai đẹp hay xấu phụ thuộc vào lựa chọn của chính mình hôm nay."),
("living_room","NLM","Nam và Linh chuẩn bị sách vở cho ngày mai thật chu đáo, Mẹ mỉm cười nhìn hai con trưởng thành hơn hẳn."),
("bedroom","NL","Trước khi ngủ, hai anh em hứa sẽ sống tốt mỗi ngày, để ngày mai luôn là một ngày đáng mong chờ nhất."),
("living_room","NLMO","Nếu được nhìn thấy ngày mai của mình qua cánh cửa kỳ lạ, bạn muốn xem điều gì nhất? Bình luận cho mình biết nhé!"),
]),
]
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
