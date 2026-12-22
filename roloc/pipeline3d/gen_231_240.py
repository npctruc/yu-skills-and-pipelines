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

ENVS=["house_front","living_room","house_front","street_day","market","house_front","forest","living_room","hallway","house_front","living_room","house_front","bedroom","street_day","living_room","house_front","clock_tower","house_front","living_room","living_room"]
CODES=["NLMO","NLM","NLO","NL","LM","NLMO","NO","NL","NLM","NL","NLO","NL","NLM","NL","NLMO","NLMO","NLMO","NLMO","NLM","NLMO"]
def E(eid,title,rule,texts):
 assert len(texts)==20,(eid,len(texts))
 return (eid,title,rule,list(zip(ENVS,CODES,texts)))
EPS=[
E(231,"Dấu Chân Đi Trước Người","LUẬT: Dấu chân đi trước chủ nhân đúng một ngày, tuyệt đối không đặt chân lên nó",[
"Nam đứng giữa ngã tư đầy dấu chân chằng chịt, cả gia đình phát hiện chúng đang dẫn thẳng đến một vực sâu đáng sợ.",
"Buổi sáng, Nam phát hiện những dấu chân màu xanh xuất hiện trên sàn trước khi cậu thực sự bước xuống khỏi giường ngủ.",
"Ông Tư nghiêm giọng cảnh báo luật Roloc: dấu chân này luôn đi trước chủ nhân đúng một ngày, tuyệt đối không đặt chân lên.",
"Linh tò mò đi theo hàng dấu chân quanh sân, ngạc nhiên khi chúng dừng lại trước chiếc giếng đã khô từ rất lâu.",
"Mẹ mang chậu nước ra rửa sân, nhưng càng lau, những dấu chân càng hiện rõ và chuyển dần sang màu đỏ thẫm.",
"Nam nhận ra dấu chân của mình dừng bên chiếc thang gãy, trong khi dấu của Linh vòng quanh cây xoài trong sân.",
"Ông Tư rắc tro lên nền đất, lập tức thấy thêm hàng trăm dấu chân nhỏ đang nối đuôi nhau ra phía cổng nhà.",
"Linh chụp ảnh dấu chân để so sánh, nhưng trong ảnh, tất cả đều quay ngược về phía căn nhà của gia đình mình.",
"Mẹ nghe tiếng bước chân trên mái nhà, dù cả gia đình đang đứng dưới sân và không ai trèo lên đó cả.",
"Nam đặt đôi dép cạnh dấu chân bí ẩn, bất ngờ thấy chúng tự dịch chuyển như đang chờ cậu mang vào chân mình.",
"Ông Tư kể dấu chân đi trước thường báo trước một lựa chọn nguy hiểm mà chủ nhân sắp phải đối mặt trong ngày mai.",
"Linh lần theo dấu của Mẹ, phát hiện chúng dẫn đến kho thóc, nơi cánh cửa đang mở hé trong bóng tối sâu.",
"Trong kho, Mẹ tìm thấy chiếc khăn cũ của mình bị xé rách, dù sáng nay bà vẫn còn dùng nó bình thường.",
"Nam thấy dấu chân của Ông Tư biến mất giữa sân, khiến cậu lo lắng ông sẽ gặp chuyện vào ngày mai sắp tới.",
"Cả nhà quyết định ở yên trong sân, không đi theo bất kỳ dấu chân nào cho đến khi mặt trời lặn xuống hẳn.",
"Khi hoàng hôn xuống, những dấu chân bắt đầu phát sáng, kéo thành một con đường dài xuyên qua cánh đồng tối mịt phía xa.",
"Nam bất ngờ bị một lực vô hình kéo về phía vực sâu, đúng nơi dấu chân của cậu đã dừng lại trước đó.",
"Linh và Mẹ giữ chặt tay Nam, Ông Tư dùng tro trắng cắt đứt con đường phát sáng ngay dưới chân cậu bé.",
"Những dấu chân dần tan biến, chỉ còn một dấu nhỏ hướng về nhà như lời nhắc phải cẩn thận với mọi lựa chọn.",
"Nếu thấy dấu chân của mình xuất hiện trước một ngày, bạn có dám bước theo không? Bình luận lựa chọn của bạn nhé!"]),
E(232,"Cánh Cửa Mở Ra Nơi Mình Muốn Đến","LUẬT: Cửa mở ra nơi người chạm tay muốn đến nhất, nghĩ sai sẽ khó lường",[
"Linh mở cánh cửa sau nhà, bất ngờ ngã xuống bãi biển xa lạ, trong khi gia đình hoảng hốt gọi tên cô liên tục.",
"Sáng hôm sau, một cánh cửa gỗ lạ xuất hiện giữa sân, không gắn với bức tường hay căn phòng nào trong nhà.",
"Ông Tư dặn luật Roloc: cửa này mở ra nơi người chạm tay muốn đến nhất, nghĩ sai một nơi hậu quả khó lường.",
"Nam nghĩ đến trường học rồi mở cửa, lập tức nhìn thấy sân trường đông đúc ngay phía bên kia cánh cửa gỗ lạ.",
"Mẹ nghĩ về chợ quê, cánh cửa liền hiện ra những sạp hàng quen thuộc cùng mùi bánh nóng thơm phức lan khắp sân.",
"Linh muốn đến thư viện, nhưng khi mở cửa, cô lại thấy căn phòng chứa đầy những cuốn sách chưa từng đọc qua.",
"Ông Tư thử nghĩ về ngôi nhà cũ, cánh cửa mở ra khu vườn nơi ông từng sống thời còn trẻ ngày xưa.",
"Nam tò mò muốn xem đáy biển, cánh cửa lập tức rung mạnh và nước mặn bắt đầu tràn qua khe cửa hẹp.",
"Mẹ vội đóng cửa lại, nhưng một con cá nhỏ đã nhảy vào sân, bơi quanh chiếc chậu nước đặt gần đó.",
"Linh nhận ra cánh cửa không chỉ nghe điều họ nói, nó còn đọc được những mong muốn sâu kín nhất trong lòng.",
"Nam nghĩ đến kho báu, phía sau cửa hiện ra căn hầm tối với tiếng vàng va vào nhau leng keng không dứt.",
"Ông Tư ngăn Nam bước vào, vì nơi càng hấp dẫn thì cái giá phải trả thường càng nguy hiểm và khó đoán.",
"Mẹ vô tình nghĩ đến cơn bão năm xưa, cánh cửa lập tức mở ra bầu trời đen kịt và gió rít mạnh dữ dội.",
"Linh tập trung nghĩ về căn nhà an toàn, cố gắng kéo cánh cửa trở lại hình ảnh sân nhà quen thuộc của mình.",
"Cánh cửa liên tục thay đổi địa điểm theo suy nghĩ hỗn loạn của mọi người, khiến cả sân rung chuyển dữ dội không ngừng.",
"Nam nhận ra họ phải cùng nghĩ về một nơi duy nhất thì cánh cửa mới ổn định trở lại như lúc ban đầu.",
"Cả gia đình nắm tay nhau, cùng nghĩ về bữa cơm tối trong căn bếp nhỏ ấm cúng của chính mình tối nay.",
"Cánh cửa mở ra đúng căn bếp quen thuộc, rồi khép lại biến mất trước khi cơn bão kịp tràn vào trong nhà mình.",
"Trên nền sân chỉ còn chiếc chìa khóa gỗ nhỏ, như món quà dành cho những người biết mình thật sự muốn gì.",
"Nếu có cánh cửa thần kỳ này, bạn muốn bước đến đâu nhất? Bình luận địa điểm đầu tiên bạn nghĩ tới nhé!"]),
E(233,"Mưa Rơi Ngược Lên Trời","LUẬT: Mưa ngược cuốn mọi vật nhẹ hơn nước, cầm ô mở sẽ bị kéo lên cao",[
"Nam bị kéo bay lên cùng chiếc ô, Linh, Mẹ và Ông Tư hoảng hốt chạy theo dưới cơn mưa ngược kỳ lạ.",
"Buổi chiều, những hạt mưa bất ngờ rời khỏi mặt đất, bay vút lên trời như hàng nghìn viên ngọc trong suốt lấp lánh sáng.",
"Ông Tư cảnh báo luật Roloc: mưa ngược sẽ cuốn mọi vật nhẹ hơn nước, ai cầm ô mở sẽ bị kéo lên.",
"Linh thả một chiếc lá xuống sân, lập tức thấy nó bay ngược lên mái nhà rồi biến mất trong đám mây trắng.",
"Mẹ vội thu quần áo đang phơi ngoài sân, nhưng vài chiếc khăn vẫn bị cơn mưa kéo bay qua ngọn cây cao.",
"Nam tò mò hứng mưa bằng chiếc cốc úp ngược, ngạc nhiên khi nước tự chảy lên và đầy dần trong cốc nhỏ.",
"Ông Tư dùng dây thừng buộc các vật dụng trong sân, tránh để chúng bị cuốn lên bầu trời cao phía trên nhà.",
"Linh nhìn thấy cá trong ao bơi ngược theo dòng nước, tạo thành một vòng xoáy lấp lánh giữa không trung trên cao.",
"Mẹ đặt những viên đá nặng lên nắp chum, nhưng nước bên trong vẫn sôi lên, bay thành từng giọt nhỏ li ti.",
"Nam phát hiện cơn mưa chỉ rơi ngược quanh nhà mình, còn ngoài cổng trời vẫn hoàn toàn khô ráo và yên tĩnh lạ.",
"Ông Tư giải thích một đám mây cổ đang hút nước trở lại để sửa chữa sai lầm của bầu trời Roloc hôm nay.",
"Linh buộc dây vào chiếc diều giấy, thích thú nhìn nó bay thẳng đứng mà không cần chút gió nào thổi qua sân.",
"Mẹ nghe tiếng mưa rơi trên mái từ phía dưới, tạo thành âm thanh kỳ lạ như ai đang gõ ngược lên trên.",
"Nam vô tình mở chiếc ô cũ, lập tức cảm thấy cơ thể nhẹ bẫng và đôi chân rời khỏi mặt đất dưới sân.",
"Linh nắm lấy chân Nam, Mẹ giữ chặt Linh, Ông Tư buộc dây thừng quanh gốc cây xoài thật chắc chắn nhất có thể.",
"Cơn mưa mạnh dần, kéo cả chiếc ô, dây thừng và những giọt nước thành một cột sáng khổng lồ giữa sân nhà.",
"Nam bị kéo lên ngang mái nhà, nhìn thấy trong đám mây có một chiếc hồ treo ngược giữa bầu trời cao rộng.",
"Ông Tư cắt dây ô đúng lúc, giúp Nam rơi xuống đống rơm an toàn trước khi bị cuốn vào hồ mây kia.",
"Mưa dần trở lại bình thường, để lại trên sân những giọt nước hình ngôi sao lấp lánh dưới nắng chiều vàng ấm áp.",
"Nếu được bay cùng một món đồ trong cơn mưa kỳ lạ, bạn sẽ chọn vật gì? Hãy bình luận ngay bên dưới nhé!"]),
E(234,"Chiếc Đồng Hồ Đếm Ngược Ký Ức","LUẬT: Mỗi hạt rơi xuống lấy đi một ký ức, không lật ngược khi đồng hồ đang chạy",[
"Mẹ đứng sững giữa sân, không còn nhớ tên Nam và Linh, khiến cả gia đình hoảng sợ tột độ nhìn bà trân trân.",
"Nam tìm thấy chiếc đồng hồ cát cũ trong kho, bên trong không có cát mà chứa đầy những hạt sáng li ti.",
"Ông Tư nghiêm mặt cảnh báo luật Roloc: mỗi hạt rơi xuống sẽ lấy đi một ký ức, không được lật ngược đồng hồ.",
"Linh nhìn hạt sáng đầu tiên rơi xuống, lập tức quên mất bài hát mình vừa ngân nga vài phút trước đó trong bếp.",
"Nam cố giữ đồng hồ nằm ngang thật yên, nhưng những hạt sáng vẫn tự trượt về phía đáy như bị hút mạnh.",
"Mẹ quên mất vị trí cất chìa khóa nhà, dù bà vừa đặt nó vào ngăn kéo cách đó không lâu chút nào.",
"Ông Tư dùng khăn bọc kín chiếc đồng hồ, nhưng tiếng hạt rơi vẫn vang lên rõ ràng trong căn phòng yên tĩnh.",
"Linh viết tên mọi người lên giấy, hy vọng những dòng chữ sẽ giúp gia đình giữ lại ký ức quan trọng nhất của mình.",
"Nam bất ngờ quên đường về phòng mình, đứng ngơ ngác giữa hành lang quen thuộc trong chính ngôi nhà thân thuộc này đây.",
"Mẹ nhìn ảnh gia đình, chỉ nhận ra Ông Tư, còn hai đứa trẻ trong ảnh trở nên xa lạ với bà quá.",
"Ông Tư kể chiếc đồng hồ từng thuộc về người giữ ký ức của làng, chuyên cất giữ mọi chuyện đã qua ngày xưa.",
"Linh nhận ra mỗi hạt sáng mang một hình ảnh nhỏ, lướt qua trước khi biến mất ở đáy đồng hồ cát cũ.",
"Nam thấy ký ức về ngày đầu đi học đang rơi xuống, vội vàng gọi tên bạn bè để giữ lại trong đầu.",
"Mẹ ôm chặt hai con vào lòng, dù trong đầu bà lúc này chỉ còn cảm giác thân quen mơ hồ khó gọi.",
"Ông Tư bảo mọi người kể lại kỷ niệm chung thật to, vì ký ức được chia sẻ sẽ khó bị lấy mất hơn.",
"Cả nhà cùng nhắc lại những bữa cơm, chuyến đi và tiếng cười, khiến các hạt sáng chậm dần rồi đứng yên hẳn.",
"Chiếc đồng hồ rung mạnh dữ dội, cố hút lấy ký ức quý nhất của gia đình về ngày họ chuyển vào ngôi nhà.",
"Nam, Linh, Mẹ và Ông Tư cùng nắm tay, đồng thanh kể lại ngày hôm đó cho đến khi đồng hồ nứt vỡ.",
"Những hạt sáng bay trở lại, mang theo mọi ký ức đã mất, khiến Mẹ bật khóc vì nhận ra các con mình.",
"Ký ức nào bạn muốn giữ mãi không bao giờ quên? Bình luận kỷ niệm quý giá nhất của bạn cho mọi người nhé!"]),
E(235,"Cái Bóng Không Đi Theo Chủ","LUẬT: Bóng tách khỏi chủ sẽ học sống riêng, trước hoàng hôn phải gọi nó trở về",[
"Linh chạy khắp sân tìm cái bóng của mình, trong khi nó đang đứng yên bên cổng, vẫy tay chào cô từ xa.",
"Buổi trưa, Nam phát hiện cái bóng của mình vẫn ngồi dưới gốc cây dù cậu đã bước vào trong nhà từ lâu.",
"Ông Tư cảnh báo luật Roloc: bóng tách khỏi chủ sẽ học cách sống riêng, trước hoàng hôn phải gọi nó trở về.",
"Linh thử nhảy lên thật cao, nhưng cái bóng của cô chỉ đứng nhìn rồi bắt chước động tác chậm hơn vài giây.",
"Mẹ mang đèn ra sân chiếu sáng, ánh sáng khiến các cái bóng kéo dài, bắt đầu di chuyển độc lập khắp nơi quanh sân.",
"Nam thấy bóng của mình nhặt chiếc mũ vô hình, đội lên đầu rồi cúi chào rất lịch sự trước mặt mọi người.",
"Ông Tư vẽ vòng tròn bằng phấn quanh sân, ngăn những cái bóng rời khỏi khu vực của gia đình mình đang đứng đây.",
"Linh trò chuyện với cái bóng bằng cử chỉ tay, bất ngờ hiểu rằng nó muốn được tự do chơi một ngày trọn vẹn.",
"Mẹ nấu cơm trong bếp một mình, còn cái bóng của bà tự cầm chổi quét sân dù bà không hề cử động.",
"Nam đuổi theo bóng của mình quanh giếng nước, nhưng nó luôn né tránh, chạy nhanh hơn cậu một bước chân dài nữa.",
"Ông Tư giải thích bóng ghi nhớ mọi việc chủ nhân từng làm, nên có thể bắt chước gần như hoàn hảo mọi động tác.",
"Linh thấy bóng của mình viết chữ lên nền đất, nhắn rằng nó sợ bóng tối sẽ nuốt mất nó đêm nay mất.",
"Mẹ thắp nhiều ngọn đèn quanh sân nhà, tạo thành vùng sáng an toàn cho các cái bóng trú tạm qua đêm nay.",
"Nam nhận ra nếu bóng không trở về, cậu sẽ không còn phản chiếu trong gương vào sáng hôm sau khi thức dậy nữa.",
"Cả gia đình ngồi xuống kể chuyện cho những cái bóng nghe, giúp chúng bình tĩnh, tiến lại gần hơn với mọi người xung quanh.",
"Mặt trời dần lặn xuống phía xa, các cái bóng bắt đầu mờ đi, run rẩy như sắp tan vào bóng tối sâu thẳm.",
"Bóng của Linh bị một vệt tối lớn kéo về phía cổng, khiến cô phải chạy theo giữ chặt nó lại ngay lập tức.",
"Nam, Mẹ và Ông Tư dùng ánh đèn tạo thành con đường sáng, dẫn tất cả cái bóng trở về đúng chủ nhân.",
"Khi bóng nhập lại vào chân mình, Linh cảm thấy như vừa đón một người bạn thân trở về nhà sau chuyến đi.",
"Nếu cái bóng của bạn tự đi chơi một ngày, bạn nghĩ nó sẽ làm gì? Bình luận tưởng tượng của bạn nhé!"]),
E(236,"Giếng Nước Phản Chiếu Ngày Mai","LUẬT: Giếng chỉ cho xem một khoảnh khắc ngày mai, nhìn lâu tương lai sẽ tự xảy ra",[
"Nam nhìn xuống giếng nước sâu, thấy chính mình đang khóc bên một ngôi nhà cháy, khiến cậu hoảng hốt lùi lại phía sau.",
"Sáng sớm, mặt nước trong giếng cũ bỗng trong như gương, dù đêm qua trời không hề có mưa rơi xuống sân nhà.",
"Ông Tư dặn luật Roloc: giếng chỉ cho xem một khoảnh khắc của ngày mai, nhìn quá lâu tương lai sẽ tự xảy ra.",
"Linh nhìn xuống mặt nước trong giếng, thấy mình đang cầm chiếc cúp vàng, đứng giữa sân trường đầy tiếng vỗ tay vang.",
"Mẹ thấy khu vườn nở đầy hoa rực rỡ, dù hiện tại những luống rau sau nhà vẫn còn xanh non chưa lớn hẳn.",
"Nam tò mò nhìn lại lần nữa, hình ảnh ngôi nhà cháy biến mất, thay bằng cảnh cậu đang sửa mái cùng Ông Tư.",
"Ông Tư giải thích giếng phản chiếu nhiều khả năng khác nhau, không phải một tương lai duy nhất đã được định sẵn từ trước.",
"Linh ghi lại những hình ảnh đã thấy, cố tìm dấu hiệu giúp gia đình tránh khỏi nguy hiểm sắp tới trong ngày mai.",
"Mẹ phát hiện trong giếng có chiếc nồi đang sôi trào, liền kiểm tra bếp, khóa chặt van gas cho thật an toàn.",
"Nam thấy con chó hàng xóm chạy vào sân ngày mai, đúng lúc một chiếc xe đạp lao qua cổng nhà mình nhanh.",
"Ông Tư nhìn xuống giếng nước sâu, chỉ thấy mặt nước yên tĩnh, như thể tương lai của ông đã được che giấu.",
"Linh nhận ra hình ảnh trong giếng thay đổi mỗi khi họ đưa ra một quyết định mới trong hiện tại hôm nay này.",
"Mẹ quyết định dọn sạch củi khô quanh bếp, lập tức hình ảnh ngôi nhà cháy trong giếng mờ dần rồi biến mất hẳn.",
"Nam sửa lại chiếc thang gãy, cất kỹ dụng cụ làm việc, khiến cảnh tai nạn ngày mai biến mất hoàn toàn khỏi giếng.",
"Cả gia đình cùng kiểm tra nhà cửa kỹ lưỡng, biến những cảnh báo trong giếng thành cơ hội để phòng tránh rủi ro.",
"Khi hoàng hôn đến gần sân nhà, mặt nước bắt đầu xoáy mạnh, cố kéo ánh nhìn của mọi người xuống sâu hơn nữa.",
"Linh bất ngờ thấy một người lạ đứng sau lưng mình trong giếng, dù ngoài sân không hề có ai đứng đó cả.",
"Ông Tư đậy nắp giếng bằng tấm ván nặng, Nam, Linh và Mẹ cùng kéo dây giữ chặt không cho mở ra nữa.",
"Sáng hôm sau, mọi việc diễn ra yên bình, chứng minh tương lai có thể thay đổi bằng hành động hôm nay của mình.",
"Nếu được nhìn thấy một khoảnh khắc của ngày mai, bạn muốn xem điều gì nhất? Bình luận lựa chọn của bạn nhé!"]),
E(237,"Tiếng Vọng Trả Lời Trước Câu Hỏi","LUẬT: Tiếng vọng trả lời trước khi nghe câu hỏi, đừng hỏi điều chưa sẵn sàng biết",[
"Nam chưa kịp hỏi điều gì cả, tiếng vọng trong hang đã hét lên đừng bước thêm nữa, khiến cả nhà sững lại.",
"Trong chuyến đi qua ngọn đồi sau làng, Linh phát hiện một hang đá nhỏ phát ra tiếng vọng rất kỳ lạ vang xa.",
"Ông Tư cảnh báo luật Roloc: tiếng vọng ở đây trả lời trước khi nghe câu hỏi, đừng hỏi điều chưa sẵn sàng biết.",
"Mẹ vừa định hỏi đường về nhà, tiếng vọng đã đáp rẽ trái, nhưng tránh cây cầu gỗ mục phía trước mặt mình.",
"Nam tò mò nghĩ đến kho báu giấu kín, hang lập tức vang lên tiếng kim loại va chạm từ sâu bên trong tối.",
"Linh hỏi thầm trong đầu về bài kiểm tra, tiếng vọng đáp lại một con số khiến cô giật mình đứng lặng người lại.",
"Ông Tư bảo mọi người giữ im lặng tuyệt đối, vì tiếng vọng có thể nghe cả những suy nghĩ chưa thành lời nói ra.",
"Mẹ nghe thấy giọng của chính mình từ tương lai, dặn bà nhớ mang theo chiếc khăn đỏ khi trời lạnh giá buốt.",
"Nam thử hỏi một câu vô nghĩa vu vơ, nhưng tiếng vọng trả lời bằng tên của người cậu sắp gặp ngày mai.",
"Linh nhận ra hang đá không tiên tri tương lai, nó chỉ phản chiếu nỗi lo, mong muốn của người đứng trước nó.",
"Ông Tư kể người xưa dùng hang này để tự hỏi lòng mình trước những quyết định quan trọng nhất trong đời người ta.",
"Mẹ hỏi liệu gia đình có bình an không, tiếng vọng đáp bằng âm thanh cười nói ấm áp quen thuộc trong nhà mình.",
"Nam muốn biết bí mật của Ông Tư, nhưng hang chỉ vang lên tiếng thở dài rất khẽ từ sâu bên trong tối.",
"Linh phát hiện càng hỏi nhiều câu hỏi, tiếng vọng càng méo mó, bắt đầu nói những điều gây hoang mang cho mọi người.",
"Cả gia đình quyết định rời hang đá trước khi sự tò mò khiến họ nghe phải điều không nên biết thêm nữa.",
"Khi quay lưng đi khỏi hang đá, tiếng vọng gọi đúng tên từng người, như muốn giữ họ ở lại lâu hơn nữa.",
"Nam nghe thấy lời cảnh báo về cây cầu sắp sập, đúng lúc Linh chuẩn bị đặt chân lên ván gỗ mục nát kia.",
"Mẹ kéo Linh lại phía sau mình, Ông Tư kiểm tra cầu, phát hiện thanh gỗ chính đã mục ruỗng từ bên trong.",
"Gia đình chọn đường vòng an toàn hơn, thầm cảm ơn tiếng vọng đã trả lời trước câu hỏi quan trọng nhất hôm nay.",
"Nếu tiếng vọng có thể trả lời một câu hỏi của bạn, bạn sẽ hỏi điều gì? Hãy bình luận ngay bên dưới nhé!"]),
E(238,"Hạt Giống Mọc Thành Kỷ Niệm","LUẬT: Hạt giống lớn lên bằng kỷ niệm của người gieo xuống, không phải cây thường",[
"Linh đứng khóc dưới tán cây khổng lồ vừa mọc lên, nơi treo đầy những bức ảnh kỷ niệm của gia đình mình yêu quý.",
"Nam tìm thấy một hạt giống phát sáng trong chiếc hộp cũ của Ông Tư, bên trên khắc hình chiếc lá nhỏ xinh.",
"Ông Tư dặn luật Roloc: hạt này không mọc thành cây thường, nó lớn lên bằng kỷ niệm của người gieo xuống đất.",
"Linh gieo hạt vào chậu đất ẩm, lập tức một mầm xanh nhỏ nhú lên, tỏa mùi thơm như bánh mới nướng xong.",
"Mẹ kể kỷ niệm ngày cưới của mình, mầm cây liền mọc thêm một cành mang những bông hoa trắng tinh khôi đẹp.",
"Nam nhớ lại lần đầu tập xe đạp, trên lá cây xuất hiện hình ảnh cậu ngã rồi tự đứng dậy một mình.",
"Ông Tư kể chuyện thời trẻ của mình, thân cây dày lên, hiện rõ những vòng gỗ mang dấu ấn năm tháng dài.",
"Linh treo chiếc chuông gió lên cành cây, tiếng chuông khiến những bức ảnh kỷ niệm đung đưa như đang sống lại thật vậy.",
"Mẹ tưới cây bằng nước mưa mát, bất ngờ thấy hình ảnh bữa cơm gia đình hiện lên trên từng chiếc lá xanh non.",
"Nam phát hiện cây chỉ lớn lên khi kỷ niệm được kể bằng cảm xúc thật, không phải những lời nói dối bịa đặt.",
"Linh thử bịa một câu chuyện vui vẻ, nhưng cành cây lập tức héo đi, lá chuyển sang màu xám xịt buồn bã ngay.",
"Ông Tư giải thích ký ức giả sẽ làm cây yếu đi, vì nó chỉ sống nhờ sự chân thành của con người.",
"Mẹ kể lại những ngày khó khăn đã qua, cây mọc thêm rễ sâu như muốn giữ chặt gia đình trước giông bão lớn.",
"Nam nhớ đến lần cãi nhau với Linh, một cành gai xuất hiện khiến cả hai lặng người suy nghĩ rất lâu sau đó.",
"Linh chủ động xin lỗi anh trai mình, cành gai dần biến thành nhánh hoa mềm mại tỏa hương dịu nhẹ khắp sân nhà.",
"Cây lớn nhanh đến mức tán lá phủ kín sân, mang theo hàng trăm hình ảnh kỷ niệm lấp lánh dưới ánh nắng vàng.",
"Một cơn gió mạnh cuốn những bức ảnh bay lên trời, đe dọa mang theo ký ức quý giá của gia đình đi mất.",
"Nam, Linh, Mẹ và Ông Tư cùng ôm thân cây, kể lại kỷ niệm chung để giữ những hình ảnh ở lại đây.",
"Cây thu nhỏ thành một chậu cảnh xinh xắn, vẫn giữ trên lá những khoảnh khắc đẹp nhất của cả nhà mình yêu thương.",
"Kỷ niệm nào bạn muốn gieo thành một cái cây để giữ mãi? Bình luận câu chuyện của bạn cho mọi người nhé!"]),
E(239,"Chiếc Thang Đi Xuống Bầu Trời","LUẬT: Thang đi xuống bầu trời, mỗi bậc là tầng mây, trượt chân sẽ rơi rất lâu",[
"Nam trèo lên chiếc thang giữa sân nhà, bất ngờ rơi xuống một bầu trời đầy sao ngay dưới chân mình đang đứng.",
"Buổi tối, một chiếc thang gỗ dài xuất hiện cạnh cây xoài, đầu thang chạm vào khoảng không tối đen phía trên cao.",
"Ông Tư cảnh báo luật Roloc: thang này đi xuống bầu trời, mỗi bậc là tầng mây, trượt chân sẽ rơi rất lâu.",
"Linh đặt chân lên bậc đầu tiên của thang, cảm thấy như đang bước trên lớp bông mềm mại, mát lạnh dễ chịu vô cùng.",
"Mẹ buộc dây an toàn quanh eo hai con, dù bà vẫn chưa tin chiếc thang có thể dẫn đi đâu xa được.",
"Nam nhìn xuống khoảng không bên dưới, thấy những ngôi sao sáng lấp lánh, gần đến mức cậu có thể chạm tay vào chúng.",
"Ông Tư leo xuống trước mọi người, dùng gậy gõ từng bậc để kiểm tra độ chắc chắn của chiếc thang kỳ lạ này.",
"Linh phát hiện mỗi bậc thang phát ra một nốt nhạc khác nhau khi chân cô chạm vào bề mặt gỗ mát lạnh ấy.",
"Mẹ nhìn thấy những đám mây hình con vật trôi ngang qua, giống hệt tranh vẽ thời thơ ấu của mình ngày xưa ấy.",
"Nam bắt gặp một ngôi sao nhỏ bị mắc vào bậc thang, nhẹ nhàng gỡ nó ra, thả về bầu trời cao rộng lớn.",
"Ông Tư kể chiếc thang chỉ xuất hiện khi bầu trời cần người giúp sửa những vì sao bị lệch khỏi vị trí.",
"Linh nhận ra một chòm sao đang thiếu một điểm sáng, khiến hình dáng của nó trở nên méo mó khó nhận ra.",
"Mẹ dùng chiếc khăn đỏ làm dấu hiệu, giúp cả nhà không bị lạc giữa những tầng mây giống hệt nhau xung quanh mình.",
"Nam leo xuống sâu hơn nữa phía dưới, bất ngờ nghe thấy tiếng gió hát như một bài ru quen thuộc từ xa vọng.",
"Cả gia đình cùng đẩy ngôi sao nhỏ trở lại đúng vị trí, khiến chòm sao sáng bừng lên rực rỡ giữa bầu trời đêm.",
"Chiếc thang bắt đầu rung mạnh dữ dội, báo hiệu cánh cửa giữa mặt đất và bầu trời sắp khép lại rất nhanh chóng.",
"Linh trượt chân khỏi bậc thang gỗ, rơi chậm giữa những đám mây trong tiếng gọi hoảng hốt của Mẹ phía trên cao.",
"Nam và Ông Tư nắm chặt tay Linh, kéo cô trở lại thang trước khi khoảng không bên dưới đóng lại hoàn toàn.",
"Khi cả nhà chạm đất an toàn trở về, chiếc thang tan thành bụi sáng, để lại trên sân một ngôi sao giấy.",
"Nếu có chiếc thang đi xuống bầu trời, bạn có dám leo xuống không? Bình luận lựa chọn của bạn bên dưới nhé!"]),
E(240,"Ngôi Nhà Nhớ Tên Mọi Người","LUẬT: Nhà sống nhờ ký ức người ở trong, quên tên ai sẽ không mở cửa cho người đó",[
"Mẹ mở cửa bước vào trong nhà, nhưng ngôi nhà lập tức khóa chặt, vì nó không còn nhận ra tên của bà.",
"Sáng hôm ấy, Nam nghe thấy tiếng thì thầm từ các bức tường, gọi đúng tên từng thành viên trong gia đình mình yêu quý.",
"Ông Tư giải thích luật Roloc: ngôi nhà sống nhờ ký ức người ở trong, quên tên ai sẽ không mở cửa nữa.",
"Linh thử gọi tên ngôi nhà thân thuộc, cánh cửa sổ lập tức mở ra như đang vui vẻ đáp lại lời chào hỏi.",
"Mẹ đặt tay lên tường nhà ấm, kể kỷ niệm nấu bữa cơm đầu tiên, căn bếp liền tỏa ra mùi thơm quen thuộc.",
"Nam chạy khắp nhà gọi tên từng căn phòng, khiến đèn trong nhà sáng lên theo từng tiếng gọi của cậu bé nhỏ.",
"Ông Tư treo lại những bức ảnh cũ trên tường, giúp ngôi nhà nhớ về các thế hệ từng sống tại đây lâu.",
"Linh phát hiện một góc tường đang mờ dần đi, nơi gia đình ít khi lui tới, gần như bị lãng quên hoàn toàn.",
"Mẹ mang hoa đến đặt ở góc nhà ấy, biến nơi bị lãng quên thành góc đọc sách ấm cúng cho cả nhà.",
"Nam nghe tiếng sàn nhà kêu cọt kẹt như đang cười, mỗi khi cậu kể chuyện vui cho Linh nghe trong phòng khách.",
"Ông Tư kể ngôi nhà đã chứng kiến bao niềm vui, nỗi buồn, luôn bảo vệ những người yêu thương nó thật lòng nhất.",
"Linh viết tên cả gia đình lên tấm bảng gỗ, treo ngay trước cửa để ngôi nhà không bao giờ quên ai nữa.",
"Mẹ bất ngờ bị khóa ngoài sân nhà mình, vì một cơn gió lạ đã xóa tên bà khỏi ký ức ngôi nhà.",
"Nam và Linh đứng bên trong gọi tên Mẹ thật to, cố gắng nhắc ngôi nhà nhớ người phụ nữ quan trọng ấy.",
"Ông Tư kể lại những việc Mẹ đã làm cho gia đình, từ bữa cơm nóng đến những đêm thức trắng chăm con.",
"Các bức tường rung nhẹ liên hồi không ngừng, cánh cửa hé mở nhưng vẫn chưa đủ rộng để Mẹ bước vào nhà.",
"Một cơn mưa lớn bất ngờ đổ xuống sân, Mẹ đứng ngoài trong khi ngôi nhà vẫn chần chừ không mở cửa cho bà.",
"Nam, Linh và Ông Tư cùng đặt tay lên cửa, đồng thanh gọi tên Mẹ bằng tất cả yêu thương của mình dành.",
"Cánh cửa mở tung ra thật rộng lớn, ngôi nhà tỏa ánh sáng ấm áp như vòng tay chào đón Mẹ trở về nhà.",
"Nếu ngôi nhà của bạn biết gọi tên mọi người, bạn muốn nó nói điều gì đầu tiên? Hãy bình luận bên dưới nhé!"]),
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
