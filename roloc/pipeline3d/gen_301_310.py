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
E(301,"Chiếc Bàn Không Chịu Chứa Đồ Vật","LUẬT: Bàn chỉ chứa đồ vật được đặt xuống bằng cả hai tay và lời cảm ơn, đặt vội một tay đồ sẽ tự rơi xuống sàn",[
"Nam đặt bát cơm lên bàn bằng một tay, bát cơm trượt dài rồi rơi xuống sàn vỡ tan, Linh và Mẹ hoảng hốt chạy đến xem ngay.",
"Sáng nay nhà Nam Linh dọn bữa sáng như mọi ngày, nhưng mọi đồ vật đặt lên bàn đều tự trượt xuống, không món nào chịu nằm yên trên mặt bàn.",
"Ông Tư giải thích luật Roloc: bàn chỉ chứa đồ vật được đặt bằng cả hai tay kèm lời cảm ơn, đặt vội một tay đồ sẽ tự rơi xuống.",
"Linh thử đặt ly nước bằng hai tay và nói cảm ơn chiếc bàn, ly nước đứng yên vững vàng, cả nhà ngạc nhiên nhìn nhau không nói nên lời.",
"Mẹ đặt nồi canh bằng hai tay thật chậm rãi, nồi canh nằm yên trên bàn bốc khói thơm, bà mỉm cười cảm ơn chiếc bàn gỗ cũ kỹ này.",
"Nam vẫn quen tay đặt điện thoại một tay lên bàn, điện thoại trượt xuống ghế rồi rơi xuống sàn, cậu nhăn mặt nhặt lên kiểm tra màn hình ngay.",
"Ông Tư nhắc luật lần hai: chiếc bàn dạy người ta trân trọng bữa ăn, đặt đồ vội vàng là không tôn trọng người nấu và người cùng ăn với mình.",
"Hai anh em tập đặt từng món bằng hai tay, nói cảm ơn trước mỗi món, bàn ăn dần đầy đủ ngăn nắp như chưa từng có chuyện kỳ lạ xảy ra.",
"Hàng xóm nghe tin chạy sang xem, ai đặt đồ một tay đều bị rơi, ai đặt hai tay cảm ơn đều yên, cả xóm học theo cách mới này.",
"Một cậu bé hàng xóm đặt bánh bằng hai tay tặng Mẹ, chiếc bánh nằm yên thơm phức, Mẹ cảm động xoa đầu cậu bé ngoan ngoãn lễ phép ấy.",
"Bữa trưa hôm ấy cả nhà ăn chậm rãi hơn mọi ngày, ai cũng đặt bát bằng hai tay, câu chuyện bên bàn ăn rộn ràng ấm áp lạ thường vô cùng.",
"Nam nhận ra trước đây cậu ăn vội vàng cắm mặt vào điện thoại, chưa từng cảm ơn Mẹ nấu ăn, cậu thấy xấu hổ với chính mình rất nhiều luôn.",
"Linh trang trí bàn ăn bằng hoa tươi đặt bằng hai tay, hoa đứng vững rực rỡ, căn bếp nhỏ bừng sáng như có nắng xuân tràn vào nhà vậy.",
"Ông Tư kể chiếc bàn này theo gia đình ba thế hệ, nó chứng kiến bao bữa cơm đoàn viên, giờ nó nhắc con cháu trân trọng những bữa ăn bên nhau.",
"Chiều xuống Mẹ nấu bữa tối thịnh soạn, cả nhà cùng dọn bàn bằng hai tay, tiếng cảm ơn vang lên không ngớt trong căn bếp nhỏ ấm cúng này.",
"Nam tắt điện thoại trong bữa ăn lần đầu tiên, cậu nghe Linh kể chuyện trường lớp, Mẹ cười hạnh phúc nhìn hai con trưởng thành từng ngày một rồi.",
"Cả nhà nâng ly nước cảm ơn chiếc bàn và cảm ơn nhau, bàn ăn bỗng phát sáng nhẹ, mọi món ăn như ngon hơn gấp nhiều lần bình thường vậy.",
"Từ đó nhà Nam Linh có thói quen đặt đồ bằng hai tay và cảm ơn trước bữa ăn, hàng xóm cũng học theo, xóm nhỏ ấm áp hơn hẳn lên.",
"Ông Tư ghi luật chiếc bàn vào sổ, dặn hai cháu trân trọng bữa ăn là trân trọng người thương, đừng bao giờ ăn vội vàng vô tâm nữa nhé các cháu.",
"Nhà bạn có thói quen cảm ơn trước bữa ăn không vậy? Bình luận điều bạn muốn cảm ơn nhất trong bữa cơm hôm nay nhé mọi người ơi!"]),
E(302,"Chiếc Hộp Không Chịu Đựng Đồ Nhẹ","LUẬT: Hộp chỉ đựng được đồ vật nặng hơn một ký, đồ nhẹ bỏ vào sẽ tự bay ra, muốn giữ phải kèm theo một kỷ niệm nặng ký",[
"Linh bỏ chiếc khăn tay vào hộp gỗ, khăn bay vút ra ngoài như có cánh, Nam chụp mãi không được, Mẹ đứng nhìn sững sờ không hiểu chuyện gì xảy ra.",
"Sáng nay dọn kho, nhà Nam Linh phát hiện chiếc hộp gỗ cũ không chịu đựng đồ nhẹ, khăn giấy bút chì bỏ vào đều tự bay ra khắp phòng kho bụi bặm.",
"Ông Tư giải thích luật Roloc: hộp chỉ đựng đồ nặng hơn một ký, đồ nhẹ sẽ tự bay ra, muốn giữ phải kèm theo một kỷ niệm nặng ký trong lòng.",
"Nam bỏ cục đá nặng vào hộp, đá nằm yên không nhúc nhích, cậu lại bỏ thêm tờ giấy nhẹ, tờ giấy lập tức bay ra đậu trên đầu Linh luôn.",
"Linh bỏ chiếc vòng tay kỷ niệm bà ngoại tặng vào hộp, vòng tay nhẹ hều mà nằm yên, vì kỷ niệm trong đó nặng hơn bất cứ cục đá nào trên đời.",
"Mẹ bỏ lá thư cũ của bố vào hộp, lá thư nằm yên phẳng phiu, bà rưng rưng nhớ lại những ngày tháng xưa cũ đầy yêu thương và nhung nhớ ấy.",
"Ông Tư nhắc luật lần hai: đồ vật nhẹ hay nặng không nằm ở cân nặng, mà ở kỷ niệm và tình cảm người ta gửi gắm vào trong đó mỗi ngày.",
"Nam bỏ chiếc huy chương thi chạy vào hộp, huy chương nằm yên, cậu nhớ những buổi sáng tập chạy mệt nhoài mà vẫn cố gắng không bỏ cuộc lần nào cả.",
"Hai anh em lục tìm đồ kỷ niệm trong nhà, mỗi món đồ nhẹ chứa kỷ niệm đều nằm yên trong hộp, món đồ vô nghĩa đều bay ra ngoài hết sạch.",
"Hàng xóm mang đồ kỷ niệm đến gửi hộp, chiếc nhẫn cưới, tấm ảnh cũ, tất cả đều nằm yên, ai cũng xúc động kể lại câu chuyện của món đồ mình.",
"Một bà cụ bỏ chiếc khăn len tự đan cho cháu vào hộp, khăn nằm yên ấm áp, bà cười hiền hậu nói tình thương bà nặng lắm cháu ơi nhớ nhé.",
"Chiếc hộp gỗ dần đầy những kỷ niệm quý giá của cả xóm, nó trở thành hộp ký ức chung, ai buồn cũng đến mở hộp xem lại kỷ niệm đẹp xưa.",
"Nam bỏ vào hộp bài kiểm tra điểm mười đầu tiên, tờ giấy nhẹ mà nằm yên, cậu tự hào nhớ ngày mình cố gắng học bài đến khuya hôm ấy lắm.",
"Linh bỏ bức tranh vẽ gia đình vào hộp, tranh nằm yên rực rỡ, cô bé nói gia đình là kỷ niệm nặng ký nhất trong lòng em đó anh Nam ơi.",
"Chiều xuống cả nhà ngồi quanh chiếc hộp kể chuyện kỷ niệm, tiếng cười và nước mắt hòa lẫn, căn nhà nhỏ ấm áp như được ôm ấp bởi quá khứ đẹp.",
"Mẹ nói từ nay nhà mình chỉ giữ đồ có kỷ niệm, đồ vô nghĩa thì cho đi, sống nhẹ nhàng mà lòng đầy ắp yêu thương mới là giàu có nhất.",
"Ông Tư đặt chiếc hộp ở phòng khách trang trọng, ông bảo hộp này dạy ta biết điều gì thật sự nặng ký trong cuộc đời ngắn ngủi của mỗi người chúng ta.",
"Từ đó thị trấn Mười Ba ai cũng trân trọng đồ kỷ niệm, chiếc hộp gỗ thành báu vật chung, trẻ con đến nghe kể chuyện xưa mỗi cuối tuần vui vẻ.",
"Ông Tư ghi luật chiếc hộp vào sổ, dặn hai cháu kỷ niệm đẹp nặng hơn vàng, hãy giữ gìn cẩn thận đừng để mất đi bao giờ nhé các cháu yêu.",
"Món đồ nhẹ nào chứa kỷ niệm nặng ký nhất của bạn vậy? Bình luận kể câu chuyện của món đồ ấy cho mọi người cùng nghe nhé bạn ơi!"]),
E(303,"Cánh Cửa Chỉ Mở Khi Có Đủ Ba Vật","LUẬT: Cánh cửa kho chỉ mở khi ba người cùng mang ba vật khác nhau đến, thiếu một vật cửa sẽ khóa chặt không ai vào được",[
"Nam kéo mạnh cửa kho mà cửa không nhúc nhích, Linh đẩy phụ cũng vô ích, Mẹ đứng sau lo lắng vì thuốc của Ông Tư để trong kho chưa lấy ra.",
"Sáng nay Ông Tư cần hộp thuốc trong kho, nhưng cánh cửa kho bỗng khóa chặt kỳ lạ, chìa khóa tra vào ổ cũng không xoay được dù cố gắng hết sức mình.",
"Ông Tư giải thích luật Roloc: cửa kho chỉ mở khi ba người cùng mang ba vật khác nhau đến, thiếu một vật cửa sẽ khóa chặt không ai vào được đâu.",
"Nam mang chiếc đèn pin đến trước cửa, cửa rung nhẹ một cái rồi im, Linh mang chiếc khăn tay đến, cửa rung mạnh hơn nhưng vẫn chưa chịu mở ra.",
"Mẹ mang ly nước ấm đến đứng cạnh hai con, ba vật khác nhau đã đủ, cánh cửa kho từ từ mở ra trong tiếng kẽo kẹt dài đầy ngạc nhiên luôn.",
"Cả nhà vào kho lấy hộp thuốc cho Ông Tư, ông uống thuốc xong khỏe lại, mọi người thở phào nhẹ nhõm cảm ơn cánh cửa kỳ lạ đã mở đúng lúc này.",
"Ông Tư nhắc luật lần hai: cánh cửa dạy ta đoàn kết, một mình không làm được việc lớn, ba người chung tay việc khó mấy cũng xong xuôi hết cả thôi.",
"Chiều hôm ấy Linh muốn vào kho lấy đồ chơi cũ một mình, cửa lại khóa chặt, cô bé gọi Nam và Mẹ mang đồ đến mới mở được cửa kho ra.",
"Hàng xóm nghe chuyện cánh cửa ba vật, nhà nào cũng thử, cửa kho nhà họ cũng chỉ mở khi ba người cùng mang ba vật khác nhau đến trước cửa.",
"Một gia đình hàng xóm hay cãi nhau, nhờ cánh cửa này họ phải hợp tác mỗi ngày, dần dần họ hòa thuận yêu thương nhau hơn trước rất nhiều lần luôn.",
"Nam nhận ra trước đây cậu hay làm việc một mình không nhờ ai, cánh cửa dạy cậu biết chia sẻ và nhờ giúp đỡ khi cần thiết trong cuộc sống này.",
"Linh vẽ bức tranh ba người mang ba vật đứng trước cửa, bức tranh được treo ngay cạnh cửa kho nhắc cả nhà bài học đoàn kết quý giá mỗi ngày qua.",
"Mẹ nấu chè đãi hàng xóm mừng Ông Tư khỏe lại, mọi người cùng mang đồ đến góp, bữa tiệc nhỏ ấm áp tình làng nghĩa xóm của thị trấn Mười Ba.",
"Ông Tư kể cánh cửa kho này có từ thời ông nội, nó giữ đồ quý của gia đình và chỉ mở cho những ai biết đoàn kết yêu thương nhau thật lòng.",
"Tối đến cả nhà ngồi kể chuyện cánh cửa ba vật, Nam hứa từ nay việc gì cũng rủ Linh và Mẹ cùng làm, không tự ý làm một mình nữa đâu nhé.",
"Từ đó mỗi lần mở kho cả nhà đều đi cùng nhau mang ba vật, kho đồ thành nơi gắn kết gia đình, tiếng cười vang lên mỗi lần cửa mở ra.",
"Thị trấn Mười Ba lan truyền bài học cánh cửa ba vật, các gia đình đoàn kết hơn, trẻ con học cách hợp tác chia sẻ với nhau từ nhỏ luôn rồi.",
"Ông Tư ghi luật cánh cửa ba vật vào sổ, dặn hai cháu đoàn kết là sức mạnh, một cây làm chẳng nên non ba cây chụm lại nên hòn núi cao.",
"Mẹ đặt ba chiếc giỏ nhỏ trước cửa kho cho mỗi người một chiếc, từ nay mở kho là cả nhà cùng đi, không ai bị bỏ lại phía sau nữa cả.",
"Việc gì bạn từng làm một mình mãi không xong vậy? Bình luận chia sẻ, biết đâu rủ thêm hai người nữa là xong ngay hôm nay đó bạn ơi!"]),
E(304,"Sợi Dây Không Chịu Được Thắt Nút","LUẬT: Sợi dây tự tháo mọi nút thắt trong nhà, chỉ nút thắt bằng lời hứa giữ lời mới bền chặt không bao giờ tự tháo ra được",[
"Nam thắt dây giày thật chặt đi học, vừa bước ra cửa dây đã tự tháo tung, Linh cũng vậy, hai anh em ngã dúi dụi trước sân nhà buổi sáng sớm.",
"Sáng nay mọi sợi dây trong nhà Nam Linh đều tự tháo nút, dây giày dây buộc tóc dây gói hàng, không nút thắt nào chịu yên được quá một phút đồng hồ.",
"Ông Tư giải thích luật Roloc: sợi dây tự tháo mọi nút thắt, chỉ nút thắt bằng lời hứa giữ lời mới bền chặt không bao giờ tự tháo ra được đâu nhé.",
"Linh thắt dây buộc tóc và hứa sẽ chăm chỉ học bài, nút thắt nằm yên cả ngày, cô bé ngạc nhiên sờ mãi chiếc nơ xinh trên đầu mình luôn rồi.",
"Nam thắt dây giày hứa sẽ không đi học muộn nữa, dây giày yên ổn suốt buổi sáng, cậu đến trường đúng giờ lần đầu tiên sau nhiều tuần liền luôn.",
"Mẹ thắt dây gói bánh hứa sẽ gửi cho bà ngoại, nút thắt bền chặt, gói bánh đến tay bà nguyên vẹn thơm ngon làm bà vui mừng khôn xiết luôn rồi.",
"Ông Tư nhắc luật lần hai: nút thắt vật chất dễ tháo, nút thắt lời hứa mới bền, hứa mà không giữ lời thì dây sẽ tự tháo nhắc nhở người hứa ngay.",
"Nam hứa với Linh sẽ phụ em làm bài tập tối nay, cậu thắt nút dây đeo tay, tối đến cậu giữ lời thật, nút thắt vẫn bền chặt đẹp đẽ vô cùng.",
"Hàng xóm nghe chuyện sợi dây lời hứa, ai cũng thắt dây kèm lời hứa tốt đẹp, thị trấn Mười Ba hôm ấy đầy những lời hứa được giữ trọn vẹn luôn.",
"Một cậu bé hứa với mẹ sẽ không nghịch điện thoại khi ăn cơm, dây đeo tay của cậu bền chặt, mẹ cậu vui mừng ôm con vào lòng thật chặt luôn.",
"Một người bán hàng hứa bán đúng giá không gian dối, dây buộc sạp hàng của ông bền chặt, khách hàng tin tưởng mua đông nghịt cả buổi chợ hôm ấy luôn.",
"Nam từng hứa nhiều điều rồi quên mất, hôm nay cậu viết hết lời hứa vào sổ, thắt dây đeo tay nhắc mình giữ lời với mọi người xung quanh mỗi ngày.",
"Linh hứa sẽ tưới cây mỗi sáng, dây buộc tóc của cô bền chặt nhiều ngày, cây trong vườn xanh tốt nở hoa rực rỡ dưới nắng sớm mai trong lành.",
"Chiều xuống cả nhà kiểm tra nút thắt lời hứa của nhau, ai cũng giữ lời trọn vẹn, tiếng cười vang khắp căn nhà nhỏ ấm áp của gia đình này.",
"Mẹ nói lời hứa là sợi dây nối lòng tin giữa người với người, giữ lời là giữ tình thương, phá lời là tự tay cắt đứt sợi dây quý giá ấy.",
"Ông Tư thắt nút dây hứa sẽ kể chuyện cho hai cháu mỗi tối, ông giữ lời đều đặn, hai anh em mê mẩn những câu chuyện xưa của ông kể lại.",
"Từ đó thị trấn Mười Ba nổi tiếng là nơi lời hứa luôn được giữ, trẻ con đeo dây lời hứa nhiều màu sắc rực rỡ khắp các con phố nhỏ yên bình.",
"Ông Tư ghi luật sợi dây vào sổ, dặn hai cháu hứa ít thôi nhưng giữ lời trọn vẹn, đừng hứa nhiều rồi quên mất làm mất lòng tin của người khác.",
"Linh làm dây đeo tay lời hứa tặng cả nhà, mỗi người một màu khác nhau, cả nhà đeo vào hứa yêu thương nhau mãi mãi không bao giờ thay đổi nữa.",
"Lời hứa nào bạn muốn giữ trọn vẹn nhất trong năm nay? Bình luận lời hứa của bạn để sợi dây Roloc giữ chặt giúp bạn nhé mọi người ơi!"]),
E(305,"Hạt Muối Không Chịu Nằm Yên","LUẬT: Hạt muối tự nhảy ra khỏi món ăn nấu bằng sự giận dữ, chỉ món ăn nấu bằng tình thương muối mới nằm yên đậm đà ngon miệng",[
"Mẹ vừa giận Nam làm vỡ bát, quay vào bếp nêm canh, hạt muối nhảy tung tóe ra khỏi nồi, Linh và Nam sững sờ nhìn cảnh tượng kỳ lạ ấy.",
"Sáng nay căn bếp nhà Nam Linh náo loạn, muối trong lọ tự nhảy ra ngoài, rắc vào món nào cũng văng tung tóe, không món ăn nào nêm được cho vừa miệng.",
"Ông Tư giải thích luật Roloc: hạt muối tự nhảy khỏi món ăn nấu bằng giận dữ, chỉ món nấu bằng tình thương muối mới nằm yên đậm đà ngon miệng thôi.",
"Mẹ hít thở sâu bình tĩnh lại, nghĩ đến hai con với tình thương, bà nêm muối lần nữa, hạt muối nằm yên tan đều trong nồi canh thơm phức luôn rồi.",
"Nam xin lỗi Mẹ vì làm vỡ bát, Mẹ ôm con tha thứ, căn bếp yên bình trở lại, muối trong lọ không còn nhảy nhót lung tung nữa rồi đấy nhé.",
"Linh phụ Mẹ nấu ăn bằng tình thương, cô nêm muối món nào món ấy vừa miệng ngon lành, cả nhà khen Linh nấu ăn khéo tay như đầu bếp chuyên nghiệp vậy.",
"Ông Tư nhắc luật lần hai: món ăn ngon không chỉ ở gia vị, mà ở tâm trạng người nấu, giận dữ nấu ăn món nào cũng khó nuốt trôi được đâu các cháu.",
"Hàng xóm nghe chuyện hạt muối kỳ lạ, các bà nội trợ học cách bình tĩnh trước khi vào bếp, bữa cơm nhà nào cũng ngon và ấm áp hơn trước nhiều.",
"Một bà cụ hàng xóm hay giận con cháu, từ ngày muối nhảy bà học cách tha thứ, bữa cơm nhà bà rộn tiếng cười con cháu quây quần bên nhau vui vẻ.",
"Nam học nấu món trứng chiên tặng Mẹ, cậu nấu bằng tình thương biết ơn, muối nằm yên, món trứng ngon đến mức Mẹ ăn hết sạch không chừa miếng nào.",
"Linh viết công thức nấu ăn bằng tình thương dán trong bếp: bình tĩnh, mỉm cười, nghĩ đến người ăn, rồi mới nêm muối, cả nhà ai cũng thuộc lòng công thức.",
"Chiều hôm ấy cả nhà cùng nấu bữa tối, ai cũng vui vẻ yêu thương nhau, muối nằm yên ngoan ngoãn, bữa cơm ngon nhất từ trước đến nay của gia đình này.",
"Mẹ nói từ nay giận ai cũng không mang vào bếp, bếp là nơi của tình thương, món ăn nấu bằng yêu thương mới nuôi dưỡng cả thân thể lẫn tâm hồn người ăn.",
"Ông Tư kể ngày xưa bà ngoại nấu ăn luôn mỉm cười hát nhỏ, món ăn của bà ngon nhất thị trấn, hóa ra bí quyết là tình thương trong từng hạt muối nhỏ.",
"Từ đó thị trấn Mười Ba có tục lệ trước khi nấu ăn phải mỉm cười và nghĩ điều tốt đẹp, bữa cơm nhà nào cũng đậm đà ấm áp tình thân gia đình.",
"Nam và Linh thay phiên phụ Mẹ nấu ăn mỗi ngày, hai anh em học được bài học kiên nhẫn và yêu thương qua từng bữa cơm gia đình nhỏ bé này luôn.",
"Ông Tư ghi luật hạt muối vào sổ, dặn hai cháu giận dữ đừng vào bếp, hãy bình tĩnh yêu thương rồi món ăn tự nhiên sẽ ngon miệng đậm đà thôi nhé.",
"Mẹ đặt lọ muối mới tinh trong bếp, trên lọ dán giấy ghi nấu bằng tình thương, mỗi lần nêm muối bà lại mỉm cười nhớ bài học hạt muối kỳ lạ.",
"Hàng xóm mang món ăn ngon sang chia sẻ với nhà Nam Linh, tình làng nghĩa xóm đậm đà như hạt muối nằm yên trong món ăn nấu bằng tình thương vậy.",
"Món ăn nào của mẹ làm bạn nhớ nhất đến giờ vậy? Bình luận tên món ăn ấy và gửi lời cảm ơn đến mẹ ngay hôm nay nhé bạn ơi!"]),
E(306,"Chiếc Quạt Không Chịu Thổi Gió","LUẬT: Quạt chỉ thổi gió cho người biết chia sẻ mát mẻ với người khác, người giữ quạt một mình quạt sẽ đứng yên không quay nữa",[
"Nam giành chiếc quạt điện thổi một mình giữa trưa nóng, quạt bỗng đứng yên không quay nữa, Linh và Mẹ ngồi cạnh nóng bức nhìn cậu đầy trách móc luôn rồi.",
"Trưa nay thị trấn Mười Ba nóng như lò lửa, nhà Nam Linh chỉ có một chiếc quạt, ai giành quạt một mình quạt đều đứng yên không chịu thổi gió nữa.",
"Ông Tư giải thích luật Roloc: quạt chỉ thổi gió cho người biết chia sẻ mát mẻ, người giữ quạt một mình quạt sẽ đứng yên không quay nữa đâu các cháu nhé.",
"Linh đặt quạt quay vòng cho cả nhà cùng mát, quạt quay mạnh gió mát rượi, cả nhà reo lên vui mừng trong cái nóng oi bức của buổi trưa hè này.",
"Mẹ cắt dưa hấu chia cho mọi người, gió quạt thổi mát cả phòng, bữa trưa hè bỗng trở nên dễ chịu ấm áp tình thân gia đình vô cùng luôn rồi đấy.",
"Nam ngượng ngùng xin lỗi vì giành quạt, cậu quay quạt hướng về Ông Tư trước, gió thổi mạnh hơn, ông mỉm cười khen cháu trai biết nghĩ cho người khác rồi.",
"Ông Tư nhắc luật lần hai: mát mẻ chia sẻ mới mát lâu, giữ một mình thì nóng cả lòng, biết nhường nhau cuộc sống mới dễ chịu cho mọi người xung quanh.",
"Hàng xóm nghe chuyện chiếc quạt chia sẻ, nhà nào cũng đặt quạt quay vòng, xóm nhỏ mát mẻ tiếng cười, không còn ai giành quạt cãi nhau nữa rồi luôn.",
"Một cậu bé hàng xóm mang quạt giấy ra quạt cho bà cụ ngồi cạnh, gió mát tự nhiên thổi đến, bà cụ cảm động khen cậu bé ngoan ngoãn hiếu thảo vô cùng.",
"Chiều xuống trời dịu mát, cả nhà ngồi ngoài sân hóng gió trời, Nam kể chuyện chiếc quạt kỳ lạ, Linh cười bảo anh học được bài học chia sẻ rồi đó.",
"Mẹ nấu chè đậu xanh mát lạnh đãi cả nhà và hàng xóm, mọi người quây quần dưới gốc cây, gió chiều thổi mát rượi dễ chịu vô cùng luôn rồi đấy nhé.",
"Nam làm chiếc quạt giấy tặng Linh, cậu quạt cho em gái trước rồi mới quạt cho mình, Linh cảm động ôm anh trai cảm ơn rối rít không ngừng luôn rồi.",
"Từ đó nhà Nam Linh luôn đặt quạt quay vòng chia sẻ, khách đến nhà cũng được mát cùng, ai cũng khen gia đình này hiếu khách ấm áp tình người vô cùng.",
"Ông Tư kể ngày xưa chưa có quạt điện, cả nhà quây quần quạt tay cho nhau, mát ít mà tình nhiều, giờ có quạt điện càng phải biết chia sẻ nhau hơn.",
"Thị trấn Mười Ba lan truyền bài học chiếc quạt chia sẻ, mùa hè năm ấy nóng mà lòng người mát, không nhà nào cãi nhau vì chiếc quạt nữa cả luôn rồi.",
"Linh vẽ bức tranh cả nhà ngồi quanh chiếc quạt quay vòng, bức tranh treo ở phòng khách nhắc mọi người bài học chia sẻ mát mẻ quý giá mỗi ngày qua đi.",
"Ông Tư ghi luật chiếc quạt vào sổ, dặn hai cháu chia sẻ niềm vui niềm vui nhân đôi, giữ một mình niềm vui cũng tự tắt như chiếc quạt đứng yên vậy.",
"Mẹ mua thêm chiếc quạt nhỏ đặt ở phòng khách cho khách đến chơi, cả nhà và hàng xóm đều mát mẻ vui vẻ trong những ngày hè nóng bức này luôn rồi.",
"Nam hứa từ nay có gì ngon đẹp cũng chia sẻ với Linh và mọi người trước, cậu thấy chia sẻ làm mình vui hơn giữ một mình rất nhiều lần luôn rồi.",
"Điều gì bạn muốn chia sẻ với người thân nhất hôm nay vậy? Bình luận chia sẻ của bạn để gió mát Roloc thổi đến mọi người nhé bạn thân mến ơi!"]),
E(307,"Những Viên Đá Không Chịu Nằm Cạnh Nhau","LUẬT: Viên đá chỉ nằm cạnh nhau khi người xếp đá nói lời hòa giải, người còn giận nhau đá sẽ tự lăn ra xa không xếp được",[
"Nam xếp đá làm bờ vườn sau trận cãi nhau với Linh, đá lăn tứ tung không viên nào chịu nằm cạnh nhau, Mẹ nhìn cảnh tượng kỳ lạ mà sững sờ luôn.",
"Sáng nay hai anh em Nam Linh cãi nhau vì chuyện nhỏ, ra vườn xếp đá phụ Mẹ, đá cứ tự lăn ra xa, xếp mãi không thành hàng được chút nào cả.",
"Ông Tư giải thích luật Roloc: đá chỉ nằm cạnh nhau khi người xếp nói lời hòa giải, người còn giận nhau đá sẽ tự lăn ra xa không xếp được đâu.",
"Linh chủ động xin lỗi anh trai trước, cô xếp viên đá đầu tiên, đá nằm yên vững vàng, Nam ngạc nhiên nhìn em gái rồi cũng xin lỗi lại thật lòng luôn.",
"Hai anh em cùng xếp đá nói lời hòa giải, đá nằm cạnh nhau thành hàng thẳng đẹp, bờ vườn dần thành hình dưới nắng sớm mai trong lành mát mẻ này.",
"Mẹ mang nước ra cho hai con, bà khen hai anh em biết làm hòa, đá xếp càng lúc càng đẹp, khu vườn nhỏ xinh xắn hơn trước rất nhiều lần luôn.",
"Ông Tư nhắc luật lần hai: đá cứng còn biết nằm cạnh nhau khi lòng người hòa thuận, người giận nhau thì việc gì cũng khó thành công được đâu các cháu nhé.",
"Hàng xóm nghe chuyện viên đá hòa giải, hai nhà hàng xóm giận nhau lâu năm cũng ra xếp đá nói lời làm hòa, đá nằm yên, tình làng nghĩa xóm trở lại ấm áp.",
"Một đôi bạn thân giận nhau cũng đến vườn nhà Nam Linh xếp đá, nói lời xin lỗi thật lòng, đá thành hàng, hai bạn ôm nhau cười vui vẻ trở lại luôn.",
"Nam nhận ra giận dỗi chỉ làm mọi việc khó khăn thêm, làm hòa sớm thì lòng nhẹ nhõm, công việc cũng thuận lợi suôn sẻ hơn rất nhiều lần so với trước kia.",
"Linh trồng hoa dọc bờ đá mới xếp, hoa nở rực rỡ bên hàng đá thẳng đẹp, khu vườn thành góc đẹp nhất nhà ai đi qua cũng dừng lại ngắm nhìn luôn.",
"Chiều xuống cả nhà ngồi trong vườn uống trà ngắm bờ đá hoa, Ông Tư kể chuyện xưa, tiếng cười vang khắp khu vườn nhỏ yên bình của gia đình này luôn.",
"Mẹ nói đá xếp thành bờ giữ đất cho hoa, người hòa thuận giữ tình cho gia đình, cả hai đều cần sự kiên nhẫn và yêu thương mới bền chặt lâu dài được.",
"Từ đó thị trấn Mười Ba ai giận nhau cũng ra xếp đá nói lời hòa giải, những bờ đá hoa đẹp khắp thị trấn nhắc mọi người bài học hòa thuận quý giá này.",
"Nam và Linh hứa từ nay cãi nhau cũng làm hòa trong ngày, không để giận dỗi qua đêm, hai anh em ngoắc tay nhau dưới gốc cây trong vườn nhà mình.",
"Ông Tư ghi luật viên đá vào sổ, dặn hai cháu hòa giải sớm lòng nhẹ việc thành, giận lâu chỉ thiệt mình và làm khổ người thương xung quanh mình thôi nhé.",
"Linh vẽ bức tranh bờ đá hoa tặng Mẹ, bức tranh đẹp rực rỡ treo ở phòng khách, ai đến nhà cũng hỏi về câu chuyện viên đá hòa giải kỳ lạ này.",
"Hàng xóm mang hoa đến trồng dọc bờ đá nhà Nam Linh, khu vườn thành vườn hoa chung của cả xóm, mọi người quây quần chăm hoa vui vẻ mỗi cuối tuần luôn.",
"Nam đặt viên đá lớn nhất ở góc vườn khắc chữ hòa, mỗi lần nhìn thấy cậu lại nhớ bài học làm hòa với em gái và mọi người xung quanh mình mỗi ngày.",
"Bạn đang giận ai mà chưa làm hòa được vậy bạn ơi? Bình luận lời xin lỗi của bạn, biết đâu đá Roloc sẽ nằm yên cạnh nhau ngay hôm nay nhé!"]),
E(308,"Chiếc Đèn Không Chiếu Được Vật Tròn","LUẬT: Đèn không chiếu sáng được vật tròn khi người cầm đèn còn giấu điều gì, nói thật ra ánh sáng sẽ chiếu rõ mọi vật tròn xung quanh",[
"Nam cầm đèn pin soi quả bóng trong góc phòng tối, ánh đèn xuyên qua quả bóng như không có gì, Linh và Mẹ sững sờ nhìn cảnh tượng kỳ lạ ấy luôn.",
"Tối nay nhà Nam Linh mất điện, Nam cầm đèn pin đi tìm đồ, nhưng mọi vật tròn như bóng chén đĩa đều không được đèn chiếu sáng, tối đen như mực vậy.",
"Ông Tư giải thích luật Roloc: đèn không chiếu được vật tròn khi người cầm còn giấu điều gì, nói thật ra ánh sáng sẽ chiếu rõ mọi vật tròn xung quanh mình.",
"Nam giật mình nhớ mình giấu bài kiểm tra điểm kém trong cặp, cậu thú nhận với Mẹ thật lòng, đèn pin lập tức chiếu rõ quả bóng tròn trong góc phòng ngay.",
"Mẹ không mắng Nam, bà bảo nói thật là tốt, điểm kém còn cố gắng được, giấu giếm mới làm lòng nặng và đèn không chiếu sáng được đường đi phía trước con.",
"Linh cầm đèn soi chiếc đĩa tròn, đĩa sáng rõ mồn một vì Linh không giấu điều gì, cô bé cười bảo em luôn nói thật với cả nhà mình mà anh ơi.",
"Ông Tư nhắc luật lần hai: điều giấu giếm làm mờ mắt người ta, nói thật ra mọi thứ sáng rõ, đường đi phía trước cũng dễ dàng hơn rất nhiều lần luôn đấy.",
"Hàng xóm nghe chuyện chiếc đèn vật tròn, ai cầm đèn không soi được đồ tròn đều thú nhận điều mình giấu, xóm nhỏ hôm ấy đầy những lời nói thật chân thành.",
"Một cậu bé thú nhận làm vỡ bình hoa của mẹ, đèn pin chiếu rõ chiếc chén tròn trên bàn, mẹ cậu tha thứ vì con đã dám nói thật với mình rồi.",
"Một người bán hàng thú nhận từng cân thiếu cho khách, đèn chiếu rõ đồng xu tròn trong tay ông, ông hứa từ nay buôn bán trung thực với mọi người xung quanh luôn.",
"Nam hứa từ nay có chuyện gì cũng nói thật với Mẹ và Linh, cậu thấy lòng nhẹ nhõm, đèn pin trong tay sáng rõ mọi ngóc ngách trong căn nhà nhỏ này.",
"Điện có lại cả nhà sáng trưng, Mẹ nấu bữa tối ngon đãi cả nhà mừng Nam dám nói thật, bữa cơm ấm áp tiếng cười và sự tha thứ yêu thương nhau.",
"Linh vẽ bức tranh chiếc đèn chiếu quả bóng tròn tặng anh trai, bức tranh nhắc Nam bài học nói thật quý giá mỗi khi nhìn thấy trong phòng học của mình luôn.",
"Từ đó thị trấn Mười Ba ai cũng tập nói thật, chiếc đèn vật tròn thành câu chuyện nhắc nhở mọi người sống trung thực với gia đình và hàng xóm xung quanh mình.",
"Ông Tư ghi luật chiếc đèn vào sổ, dặn hai cháu nói thật lòng sáng đường rõ, giấu giếm chỉ làm mình lạc lối trong bóng tối của chính mình mà thôi nhé.",
"Mẹ đặt chiếc đèn pin ở nơi dễ thấy trong nhà, mỗi lần mất điện cả nhà lại nhớ bài học nói thật, không ai còn giấu điều gì với nhau nữa cả luôn.",
"Nam học bài chăm chỉ hơn sau lần điểm kém, cậu khoe Mẹ điểm tốt mới, cả nhà vui mừng, ánh đèn học bài của cậu sáng rõ ấm áp mỗi tối luôn rồi.",
"Linh kể chuyện chiếc đèn cho bạn bè ở trường, các bạn học bài học nói thật, lớp học của Linh trở nên trung thực đoàn kết hơn trước rất nhiều lần luôn.",
"Hàng xóm mang đèn pin đến nhà Nam Linh thử soi vật tròn, ai nói thật đèn đều sáng rõ, tiếng cười và lời thú nhận vang khắp xóm nhỏ yên bình này.",
"Điều gì bạn đang giấu mà muốn nói thật ra hôm nay vậy? Bình luận chia sẻ, biết đâu nói ra lòng sẽ sáng rõ như đèn Roloc chiếu vật tròn nhé!"]),
E(309,"Chiếc Kéo Không Chịu Cắt Giấy","LUẬT: Kéo chỉ cắt được giấy khi người cầm kéo cắt bỏ một thói quen xấu, chưa bỏ thói quen xấu kéo sẽ cùn không cắt nổi tờ giấy mỏng",[
"Linh cầm kéo cắt giấy làm thiệp tặng Mẹ, kéo cùn đến mức không cắt nổi tờ giấy mỏng, Nam thử cũng vậy, hai anh em sững sờ nhìn chiếc kéo kỳ lạ này.",
"Sáng nay Linh muốn làm thiệp sinh nhật tặng Mẹ, nhưng mọi chiếc kéo trong nhà đều cùn, cắt giấy nào cũng rách nát không thành hình được chút nào cả luôn rồi.",
"Ông Tư giải thích luật Roloc: kéo chỉ cắt giấy khi người cầm cắt bỏ một thói quen xấu, chưa bỏ thói quen xấu kéo sẽ cùn không cắt nổi tờ giấy mỏng đâu.",
"Linh quyết tâm bỏ thói quen cắn móng tay, cô cầm kéo cắt giấy, kéo sắc bén cắt ngọt lịm, tấm thiệp hình trái tim dần thành hình đẹp đẽ vô cùng luôn rồi.",
"Nam bỏ thói quen chơi điện thoại khuya, cậu cầm kéo cắt giấy trang trí, kéo cắt sắc như mới, hai anh em làm thiệp cùng nhau vui vẻ rộn ràng cả buổi sáng.",
"Mẹ bỏ thói quen thức khuya lo lắng, bà cầm kéo cắt vải may áo cho hai con, kéo cắt ngọt vải, chiếc áo mới dần thành hình dưới bàn tay khéo léo của bà.",
"Ông Tư nhắc luật lần hai: cắt bỏ thói quen xấu khó như cắt giấy bằng kéo cùn, quyết tâm thật lòng thì việc gì cũng sắc bén thành công được hết các cháu nhé.",
"Hàng xóm nghe chuyện chiếc kéo thói quen, ai cũng tuyên bố bỏ một thói quen xấu, kéo nhà nào cũng sắc bén trở lại, thị trấn Mười Ba thay đổi tốt đẹp hơn hẳn.",
"Một cậu bé bỏ thói quen nói dối, kéo của cậu cắt giấy sắc ngọt, cậu làm diều giấy tặng bạn bè, chiếc diều bay cao trên bầu trời xanh thẳm của thị trấn.",
"Một bà cụ bỏ thói quen hay cáu gắt, kéo cắt vải của bà sắc bén, bà may chăn tặng cháu, chiếc chăn ấm áp tình thương bà dành cho con cháu mình luôn.",
"Tấm thiệp sinh nhật của Linh hoàn thành đẹp rực rỡ, Mẹ nhận thiệp cảm động khóc, bà ôm hai con cảm ơn món quà ý nghĩa nhất từ trước đến nay của mình.",
"Nam giữ lời bỏ điện thoại khuya, cậu ngủ sớm dậy sớm khỏe mạnh, học bài tập trung hơn, điểm số tiến bộ rõ rệt làm cả nhà vui mừng tự hào về cậu luôn.",
"Linh không còn cắn móng tay nữa, móng tay cô bé đẹp xinh, cô sơn móng hồng nhạt khoe Mẹ, cả nhà khen Linh quyết tâm giỏi giang nhất nhà mình luôn rồi đấy.",
"Chiều xuống cả nhà ngồi cắt giấy làm đồ trang trí, kéo nào cũng sắc bén, căn nhà đầy những hình giấy đẹp đẽ rực rỡ sắc màu của tình thân gia đình này.",
"Mẹ nói bỏ thói quen xấu cần quyết tâm mỗi ngày, chiếc kéo chỉ nhắc nhở ta, còn làm được hay không là ở chính mình cố gắng kiên trì không bỏ cuộc giữa chừng.",
"Từ đó thị trấn Mười Ba ai cũng có một thói quen xấu muốn cắt bỏ, trẻ con khoe nhau thành tích bỏ thói quen, thị trấn ngày càng văn minh tốt đẹp hơn lên.",
"Ông Tư ghi luật chiếc kéo vào sổ, dặn hai cháu cắt bỏ thói quen xấu là món quà đẹp nhất tặng chính mình và gia đình thương yêu của các cháu đấy nhé.",
"Linh làm thêm nhiều thiệp giấy tặng hàng xóm, mỗi tấm thiệp ghi một lời chúc tốt đẹp, xóm nhỏ rộn ràng niềm vui và sự thay đổi tích cực mỗi ngày qua đi.",
"Nam viết danh sách thói quen xấu muốn bỏ dán trên tường phòng học, mỗi lần bỏ được một thói quen cậu lại cắt một ngôi sao giấy dán lên bảng thành tích của mình.",
"Thói quen xấu nào bạn muốn cắt bỏ nhất từ hôm nay vậy? Bình luận tuyên bố của bạn để chiếc kéo Roloc sắc bén giúp bạn thực hiện nhé mọi người ơi!"]),
E(310,"Vũng Nước Biết Chỉ Đường","LUẬT: Vũng nước chỉ đường cho người biết hỏi đường lễ phép và cảm ơn, người vội vàng kiêu ngạo vũng nước sẽ chỉ sai đường lạc lối",[
"Nam lạc đường trong rừng sau thị trấn, một vũng nước nhỏ hiện mũi tên chỉ hướng về nhà, Linh và Mẹ ở nhà lo lắng chờ cậu trở về bình an luôn.",
"Chiều nay Nam đi hái nấm trong rừng rồi lạc đường, trời sắp tối, cậu hoảng hốt tìm đường về mà càng đi càng sâu vào rừng rậm rạp tối tăm đáng sợ này.",
"Ông Tư từng kể luật Roloc: vũng nước chỉ đường cho người hỏi lễ phép và cảm ơn, người vội vàng kiêu ngạo vũng nước sẽ chỉ sai đường lạc lối mãi thôi.",
"Nam nhớ lời Ông Tư, cậu cúi xuống vũng nước hỏi lễ phép đường về nhà, mặt nước hiện mũi tên sáng chỉ hướng đông, cậu cảm ơn rồi đi theo hướng ấy.",
"Đi một đoạn lại gặp vũng nước khác, Nam lại hỏi lễ phép cảm ơn, mũi tên lại hiện chỉ đường, cậu vững tin bước đi trong rừng chiều đang dần tối lại này.",
"Linh và Mẹ ở nhà thắp đèn chờ Nam, Ông Tư trấn an hai mẹ con rằng Nam biết lễ phép hỏi đường, vũng nước Roloc sẽ dẫn cậu về nhà an toàn thôi.",
"Nam gặp một người đi rừng kiêu ngạo không chịu hỏi đường, ông ta đi vòng vòng lạc lối mãi, Nam lễ phép mời ông đi cùng theo mũi tên vũng nước chỉ dẫn.",
"Người đi rừng học cách hỏi lễ phép cảm ơn vũng nước, mũi tên hiện rõ chỉ đường, ông cảm động cảm ơn Nam đã dạy mình bài học lễ phép quý giá này luôn.",
"Hai người đi theo mũi tên vũng nước ra khỏi rừng, thấy ánh đèn nhà Nam Linh phía xa, Nam reo lên vui mừng chạy về ôm chầm lấy Mẹ và Linh thật chặt.",
"Mẹ khóc mừng con trai về nhà an toàn, Linh ôm anh trai không buông, Ông Tư mỉm cười khen Nam biết lễ phép nên được vũng nước chỉ đường về nhà đúng lúc.",
"Người đi rừng cảm ơn gia đình Nam Linh, ông kể mình lạc trong rừng ba ngày vì kiêu ngạo không hỏi ai, bài học hôm nay ông nhớ suốt đời không quên được.",
"Ông Tư nhắc luật lần hai: lễ phép hỏi đường không mất gì mà được giúp đỡ, kiêu ngạo tự mình lạc lối, biết cúi đầu cảm ơn là khôn ngoan nhất đời người đấy.",
"Hàng xóm nghe chuyện vũng nước chỉ đường, ai đi rừng cũng học cách hỏi lễ phép cảm ơn, không còn ai lạc đường trong rừng sau thị trấn Mười Ba nữa cả luôn.",
"Nam vẽ bản đồ rừng đánh dấu các vũng nước chỉ đường tặng hàng xóm, bản đồ giúp nhiều người đi rừng an toàn trở về nhà mỗi buổi chiều tối muộn màng này.",
"Linh học bài học lễ phép hỏi đường, cô bé đi đâu cũng chào hỏi cảm ơn mọi người, ai cũng yêu quý cô bé lễ phép ngoan ngoãn của thị trấn Mười Ba này.",
"Mẹ nấu bữa tối thịnh soạn đãi người đi rừng và cả nhà, bữa cơm ấm áp tiếng cười, câu chuyện vũng nước chỉ đường được kể lại rộn ràng vui vẻ vô cùng.",
"Từ đó thị trấn Mười Ba nổi tiếng lễ phép hiếu khách, khách phương xa đến đều được chỉ đường tận tình, ai cũng khen người dân nơi đây thân thiện ấm áp tình người.",
"Ông Tư ghi luật vũng nước vào sổ, dặn hai cháu lễ phép và biết ơn mở mọi con đường, kiêu ngạo chỉ dẫn đến lạc lối trong rừng đời người mà thôi nhé.",
"Nam đặt tấm biển gỗ bên bìa rừng ghi hãy hỏi đường lễ phép và cảm ơn, người qua lại đọc xong đều mỉm cười cúi chào vũng nước nhỏ ven đường rừng này.",
"Bạn có dám hỏi đường lễ phép khi lạc lối không vậy? Bình luận chia sẻ lần lạc đường đáng nhớ nhất của bạn cho mọi người cùng nghe nhé bạn ơi!"]),
]
PADFIX={301:0.35,302:0.35,303:0.35,304:0.35,305:0.2,306:0.35,307:0.35,308:0.35,309:0.35,310:0.35}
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
