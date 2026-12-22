#!/usr/bin/env python3
# Convert 271-280 Roloc (10 new rules, self-created)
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
E(271,"Trung Tâm Của Mọi Thứ","LUẬT: Ai đứng đúng trung tâm thị trấn sẽ nghe mọi bí mật, ở quá lâu sẽ quên chính mình",[
"Nam đứng giữa quảng trường, hàng trăm giọng nói bí mật vang trong đầu khiến cậu ôm tai quỳ xuống giữa đám đông hoảng loạn.",
"Sáng nay, một vòng tròn vàng kỳ lạ hiện ra giữa quảng trường Mười Ba, đúng nơi mọi con đường trong thị trấn giao nhau.",
"Ông Tư cảnh báo luật Roloc: ai đứng đúng trung tâm thị trấn sẽ nghe mọi bí mật, ở quá lâu sẽ quên chính mình.",
"Linh bước thử một chân vào vòng tròn, lập tức nghe tiếng bà bán bánh đang lo con trai ốm ở nhà một mình.",
"Mẹ đứng ở mép vòng, nghe được nỗi lo của người hàng xóm mất việc, bà lặng lẽ ghi nhớ để tối nay sang giúp đỡ.",
"Nam tò mò bước hẳn vào giữa vòng tròn, mọi bí mật của thị trấn đổ vào đầu cậu như một cơn lũ dữ dội.",
"Cậu nghe thấy Linh sợ thi trượt, Mẹ lo tiền điện, Ông Tư nhớ người bạn cũ đã mất từ rất lâu về trước.",
"Ông Tư kéo Nam ra ngoài, dặn trung tâm không phải nơi để tò mò, bí mật của người khác không thuộc về mình đâu.",
"Nhưng Nam đã nghe một bí mật nguy hiểm: tối nay có người định đốt kho hàng ở chợ để lấy tiền bảo hiểm gian lận.",
"Linh bảo phải báo cho mọi người, nhưng nếu nói ra, cả thị trấn sẽ biết Nam đã nghe lén bí mật của họ.",
"Mẹ khuyên Nam nói thật với chú bảo vệ chợ, dù có bị trách, ngăn được hỏa hoạn vẫn quan trọng hơn danh tiếng của mình.",
"Nam chạy đến chợ kể lại mọi chuyện, chú bảo vệ ban đầu không tin, nhưng vẫn kiểm tra kho hàng theo lời cậu nói.",
"Trong kho, họ phát hiện can xăng giấu sau thùng gạo, người đàn ông lạ mặt bỏ chạy khi thấy bảo vệ xuất hiện kịp thời.",
"Cả chợ xôn xao cảm ơn Nam, nhưng cậu bắt đầu quên mất tên của chính mình, chỉ nhớ bí mật của người khác mà thôi.",
"Linh hoảng hốt nắm tay anh, nhắc lại từng kỷ niệm tuổi thơ để kéo Nam trở về với chính con người thật của cậu ấy.",
"Mẹ ôm Nam thật chặt, kể chuyện ngày cậu chào đời, Ông Tư đọc to tên cậu ba lần giữa quảng trường đang dần tối.",
"Vòng tròn vàng sáng rực rồi nứt vỡ, mọi giọng nói trong đầu Nam im bặt, cậu thở phào nhớ lại tên mình là Nam.",
"Cả nhà dìu nhau về nhà trong ánh hoàng hôn, thị trấn Mười Ba yên bình trở lại sau một ngày đầy biến động lạ kỳ.",
"Nam hứa từ nay không nghe lén bí mật của ai nữa, vì ai cũng xứng đáng giữ riêng những điều thầm kín trong lòng mình.",
"Nếu đứng ở trung tâm nghe được mọi bí mật, bạn có dám bước vào không? Bình luận lựa chọn thật lòng của bạn nhé!"]),
E(272,"Khu Vườn Dấu Chân","LUẬT: Mỗi dấu chân trong vườn sẽ nở một bông hoa, dấu chân giận dữ sẽ mọc gai nhọn",[
"Linh bước vào khu vườn sau nhà, mỗi bước chân của cô nở thành một bông hoa hồng rực rỡ dưới ánh nắng ban mai.",
"Sau cơn mưa đêm qua, khu vườn trống sau nhà bỗng phủ đầy đất mềm, in sẵn những dấu chân lạ không rõ của ai cả.",
"Ông Tư giải thích luật Roloc: mỗi dấu chân trong vườn sẽ nở một bông hoa, dấu chân giận dữ sẽ mọc gai nhọn nguy hiểm.",
"Nam thử dậm chân thật mạnh vì bực mình, lập tức một bụi gai đen mọc lên quấn quanh giày cậu không sao gỡ ra được.",
"Mẹ bước đi nhẹ nhàng tưới cây, dấu chân của bà nở thành hoa cúc trắng thơm ngát dọc lối đi nhỏ trong vườn nhà.",
"Linh nhảy lò cò vui vẻ khắp vườn, những bông hoa đủ màu sắc nở rộ theo từng bước chân của cô bé hồn nhiên ấy.",
"Ông Tư nhắc cả nhà, khu vườn này đọc được cảm xúc qua bước chân, ai mang giận dữ vào vườn sẽ tự làm mình đau.",
"Nam vẫn giận Linh vì sáng nay cô mượn áo khoác của cậu mà không hỏi, dấu chân cậu đi đến đâu gai mọc đến đó.",
"Linh nhận ra lỗi của mình, cô xin lỗi anh thật lòng, những bụi gai quanh giày Nam lập tức mềm đi và héo dần xuống.",
"Mẹ dạy hai con, lời xin lỗi thật lòng có thể làm dịu cả những bụi gai sắc nhọn nhất trong lòng người khác nữa đấy.",
"Cả nhà quyết định trồng một khu vườn hoa bằng những bước chân vui vẻ, mỗi người đi một vòng quanh khu đất trống sau nhà.",
"Hàng xóm kéo đến xem khu vườn kỳ lạ, trẻ con trong phố thi nhau nhảy múa để hoa nở khắp nơi rực rỡ sắc màu.",
"Một cậu bé hàng xóm đang giận bạn, bước vào vườn làm gai mọc đầy lối đi, mọi người hoảng hốt lùi lại phía sau xa.",
"Linh nắm tay cậu bé, rủ cậu kể chuyện buồn của mình, cậu bé khóc rồi cười, gai nhọn dần biến thành hoa tím nhỏ xinh.",
"Nam tự tay nhổ những bụi gai còn sót lại, dù tay bị xước nhẹ, cậu vẫn kiên nhẫn dọn sạch khu vườn cho mọi người chơi.",
"Buổi chiều, khu vườn nở rộ thành một biển hoa tuyệt đẹp, ong bướm bay về khắp nơi trong ánh nắng vàng ấm áp dịu dàng.",
"Một cơn gió lớn thổi qua, cánh hoa bay khắp thị trấn, mang hương thơm đến từng ngôi nhà nhỏ trong khu phố yên bình này.",
"Cả gia đình ngồi giữa khu vườn hoa uống trà, Nam và Linh hứa sẽ không mang giận dữ vào nhà nữa từ hôm nay trở đi.",
"Khu vườn dấu chân trở thành nơi yêu thích của cả phố, ai buồn bã đến đây đi dạo đều ra về với nụ cười tươi.",
"Nếu mỗi bước chân của bạn nở thành hoa, bạn muốn trồng loài hoa nào? Bình luận loài hoa yêu thích của bạn nhé!"]),
E(273,"Luật Khoảng Trống","LUẬT: Mọi khoảng trống trong nhà sẽ tự lấp đầy, để trống quá lâu thứ lạ sẽ đến ở",[
"Mẹ mở tủ quần áo, khoảng trống bà vừa dọn hôm qua nay đã đầy ắp những chiếc áo lạ không phải của gia đình mình.",
"Cuối tuần, cả nhà tổng vệ sinh, dọn đi rất nhiều đồ cũ, căn nhà bỗng trống trải và rộng rãi hơn hẳn mọi ngày thường.",
"Ông Tư cảnh báo luật Roloc: mọi khoảng trống trong nhà sẽ tự lấp đầy, để trống quá lâu thứ lạ sẽ đến ở cùng.",
"Linh để trống một ngăn bàn học, sáng hôm sau ngăn bàn đầy những viên bi thủy tinh đủ màu mà cô chưa từng mua bao giờ.",
"Nam dọn trống góc phòng, tối đến góc phòng xuất hiện một chiếc ghế gỗ cũ, trên ghế còn in dấu người vừa ngồi dậy.",
"Mẹ lo lắng khi khoảng trống trong tủ lạnh tự đầy những món ăn lạ, không ai trong nhà biết chúng từ đâu mà đến cả.",
"Ông Tư giải thích, khoảng trống ghét sự cô đơn, nó sẽ gọi bất cứ thứ gì đến lấp đầy mình nếu bị bỏ mặc quá lâu.",
"Linh quyết định đặt chậu cây nhỏ vào mọi góc trống trong nhà, để khoảng trống có bạn bầu bạn mỗi ngày yên bình hơn.",
"Nam đặt kệ sách vào góc phòng trống, xếp đầy truyện tranh yêu thích, chiếc ghế gỗ lạ lập tức biến mất không dấu vết gì.",
"Mẹ nấu thêm một phần cơm mỗi bữa, đặt lên bàn như mời một vị khách vô hình, không khí trong nhà ấm áp hẳn lên.",
"Cả nhà nhận ra, lấp đầy khoảng trống bằng tình thương và sự sống tốt hơn nhiều so với để nó tự gọi thứ lạ đến.",
"Một đêm, Linh nghe tiếng động trong ngăn tủ còn trống duy nhất, cô run rẩy gọi Nam và Mẹ đến xem cùng mình ngay.",
"Trong ngăn tủ là một chú mèo con đi lạc, đói và lạnh, cả nhà vội vàng lấy sữa ấm cho chú mèo uống ngon lành.",
"Ông Tư cười bảo, đôi khi khoảng trống gọi đến những điều tốt đẹp, nếu trái tim chủ nhà đủ ấm áp và rộng mở đón nhận.",
"Cả nhà quyết định nhận nuôi chú mèo con, đặt tên là Trống, vì nó đến từ khoảng trống kỳ lạ trong tủ quần áo nhà mình.",
"Từ đó căn nhà không còn góc nào trống trải nữa, tiếng mèo kêu, tiếng cười nói làm mọi khoảng trống đều đầy ắp yêu thương.",
"Một buổi tối, khoảng trống cuối cùng trên tường tự hiện một bức tranh gia đình, vẽ cả nhà đang cười bên chú mèo nhỏ xinh.",
"Mẹ treo bức tranh lên vị trí đẹp nhất phòng khách, cả nhà ngắm nhìn hạnh phúc trong ánh đèn vàng ấm cúng của buổi tối.",
"Nam và Linh hứa sẽ giữ nhà cửa luôn ấm cúng, không để góc nào cô đơn quá lâu như luật Roloc đã cảnh báo trước đây.",
"Góc trống nào trong nhà bạn đang chờ được lấp đầy bằng yêu thương? Bình luận ý tưởng trang trí của bạn cho mọi người nhé!"]),
E(274,"Cây Cầu Im Lặng","LUẬT: Cầu chỉ vững khi mọi người im lặng, nói một lời cầu sẽ rung, hét lên cầu sẽ sập",[
"Nam đứng giữa cây cầu dây bắc qua sông, chỉ một tiếng gọi của Linh cũng khiến cả cây cầu rung lắc dữ dội đáng sợ.",
"Con đường tắt qua sông sau làng xuất hiện một cây cầu dây mới, trông chắc chắn nhưng không ai dám bước lên đầu tiên cả.",
"Ông Tư cảnh báo luật Roloc: cầu này chỉ vững khi mọi người im lặng, nói một lời cầu sẽ rung, hét lên cầu sẽ sập.",
"Linh ra hiệu bằng tay cho cả nhà, mọi người gật đầu hiểu ý, lần lượt bước lên cầu trong im lặng tuyệt đối hoàn toàn yên tĩnh.",
"Mẹ nắm chặt dây cầu, bước từng bước chậm rãi, mặt sông phía dưới phẳng lặng phản chiếu bầu trời xanh trong của buổi sáng đẹp.",
"Nam đi cuối cùng, cậu muốn nói điều gì đó cho vui, nhưng nhớ lời Ông Tư nên đành cắn môi im lặng bước tiếp theo.",
"Giữa cầu, một chú chim nhỏ bay ngang qua làm Linh giật mình suýt kêu lên, may mà cô kịp bịt miệng mình lại thật nhanh.",
"Cây cầu rung nhẹ một nhịp rồi ổn định trở lại, cả nhà thở phào nhẹ nhõm nhưng vẫn không ai dám nói một lời nào.",
"Ông Tư ra hiệu dừng lại nghỉ giữa cầu, mọi người ngắm dòng sông chảy êm đềm, cảm nhận sự yên bình hiếm có của im lặng.",
"Nam nhận ra im lặng không hề đáng sợ, nó giúp cậu nghe rõ tiếng nước chảy, tiếng gió và nhịp tim của chính mình hơn.",
"Phía bờ bên kia, một cụ già đang chờ qua cầu, cụ ra hiệu cảm ơn khi thấy cả nhà nhường đường trong im lặng tuyệt đối.",
"Linh mỉm cười vẫy tay chào cụ già, nụ cười không cần lời nói vẫn đủ ấm áp để người khác cảm nhận được tình cảm chân thành.",
"Khi gần đến bờ, điện thoại của Nam bất ngờ đổ chuông lớn, cả cây cầu rung lắc mạnh khiến mọi người hoảng hốt bám chặt dây cầu.",
"Mẹ nhanh tay tắt điện thoại giúp Nam, cây cầu dần ổn định lại, cả nhà tiếp tục bước đi trong im lặng đầy căng thẳng lo âu.",
"Ông Tư đi đầu dẫn đường, từng bước chắc chắn, Linh và Mẹ bám theo sau, Nam đi cuối cùng bảo vệ cả nhà mình an toàn.",
"Chỉ còn vài bước nữa là đến bờ, một cơn gió mạnh thổi qua làm cầu lắc lư, Linh suýt ngã xuống dòng sông phía dưới sâu.",
"Nam lao tới giữ chặt tay Linh trong im lặng, Mẹ và Ông Tư cùng kéo hai anh em lên bờ an toàn trong gang tấc nguy hiểm.",
"Cả nhà ngã xuống bãi cỏ bờ sông, lúc này mới dám thở mạnh và cười vang vì đã qua cầu thành công một cách kỳ diệu.",
"Cây cầu im lặng biến mất sau làn sương mỏng, như chưa từng tồn tại, chỉ còn dòng sông chảy êm đềm dưới ánh nắng chiều vàng.",
"Bạn có thể im lặng tuyệt đối khi qua cây cầu kỳ lạ này không? Bình luận thử thách im lặng lâu nhất của bạn nhé!"]),
E(275,"Chiếc Ghế Dài Tử Tế","LUẬT: Ai ngồi lên ghế dài và nói điều tử tế sẽ nhận lại điều mình cần nhất",[
"Ông Tư ngồi xuống chiếc ghế dài trong công viên, nói lời cảm ơn cuộc đời, lập tức một tách trà nóng xuất hiện bên cạnh ông.",
"Trong công viên thị trấn xuất hiện một chiếc ghế dài gỗ mới, trên lưng ghế khắc dòng chữ hãy nói điều tử tế tại đây.",
"Ông Tư giải thích luật Roloc: ai ngồi lên ghế dài và nói điều tử tế sẽ nhận lại điều mình cần nhất lúc ấy.",
"Linh ngồi xuống ghế, khen một bà cụ đi ngang qua có nụ cười đẹp, bà cụ tặng cô một chiếc khăn tay thêu hoa xinh xắn.",
"Mẹ ngồi lên ghế, nói lời cảm ơn người lao công đang quét lá, người lao công tặng bà bó hoa dại vừa hái ven đường.",
"Nam thử ngồi lên ghế nói điều tử tế giả tạo để xin đồ chơi, nhưng ghế im lặng không có gì xảy ra với cậu cả.",
"Ông Tư bảo ghế dài chỉ đáp lại lòng tử tế thật lòng, không phải lời nói để đổi lấy lợi ích cho riêng bản thân mình.",
"Nam suy nghĩ thật lâu, rồi thật lòng khen Linh học giỏi và chăm chỉ, một quyển sách hay bỗng xuất hiện trên ghế bên cạnh cậu.",
"Cả nhà nhận ra, điều mình cần nhất không phải lúc nào cũng là thứ mình muốn nhất, ghế dài hiểu lòng người hơn chính họ.",
"Hàng xóm trong phố kéo đến ghế dài nói điều tử tế với nhau, công viên bỗng tràn ngập tiếng cười và những món quà nhỏ bất ngờ.",
"Một cậu bé nghèo ngồi lên ghế, nói lời cảm ơn mẹ đã nuôi mình khôn lớn, một đôi giày mới xuất hiện vừa chân cậu bé.",
"Một cô gái trẻ khen người bạn thân luôn ở bên mình, chiếc ghế tặng cô một bức thư cảm ơn từ chính người bạn ấy viết.",
"Linh ngồi lên ghế, nói điều tử tế với chính bản thân mình lần đầu tiên, cô nhận lại một chiếc gương nhỏ khắc chữ cố lên.",
"Mẹ ngồi lên ghế, cảm ơn những năm tháng khó khăn đã dạy bà mạnh mẽ, một chùm chìa khóa nhà mới xuất hiện trong tay bà.",
"Nam ngồi lên ghế lần nữa, lần này cậu nói lời xin lỗi thật lòng với người bạn từng bị cậu trêu chọc ở trường học cũ.",
"Người bạn ấy bất ngờ xuất hiện trong công viên, hai cậu bé bắt tay làm hòa, chiếc ghế dài rung lên như đang mỉm cười vui vẻ.",
"Hoàng hôn buông xuống công viên, cả gia đình ngồi trên ghế dài ngắm trời, nói với nhau những điều tử tế nhất trong lòng mình.",
"Chiếc ghế dài vẫn ở đó mỗi ngày, nhắc mọi người trong thị trấn rằng lòng tử tế luôn được đáp lại theo cách bất ngờ nhất.",
"Nam và Linh hứa mỗi tuần sẽ đến ghế dài một lần, nói điều tử tế với một người lạ để lan tỏa niềm vui khắp phố phường.",
"Hôm nay bạn sẽ nói điều tử tế nào nếu ngồi lên chiếc ghế kỳ lạ này? Bình luận câu nói của bạn cho mọi người nhé!"]),
E(276,"Món Quà Không Trọng Lượng","LUẬT: Quà tặng bằng cả tấm lòng sẽ nhẹ như lông, tặng vì nghĩa vụ sẽ nặng như đá",[
"Linh ôm hộp quà sinh nhật tặng Mẹ, hộp quà nhẹ bẫng bay lên khỏi tay cô như một quả bóng bay đầy màu sắc rực rỡ.",
"Sắp đến sinh nhật Mẹ, Nam và Linh bí mật chuẩn bị quà, nhưng hộp quà của Nam bỗng nặng trĩu không sao nhấc lên được nữa.",
"Ông Tư giải thích luật Roloc: quà tặng bằng cả tấm lòng sẽ nhẹ như lông, tặng vì nghĩa vụ sẽ nặng như đá tảng lớn.",
"Nam thừa nhận cậu mua quà cho Mẹ chỉ vì sợ bị trách, không hề nghĩ xem Mẹ thật sự thích điều gì nhất trong đời mình.",
"Linh tự tay làm thiệp và đan khăn cho Mẹ suốt một tuần, hộp quà của cô nhẹ đến mức gió thổi cũng bay lên cao được.",
"Mẹ không biết chuyện gì đang xảy ra, bà chỉ mong các con khỏe mạnh, đó là món quà lớn nhất đối với bà rồi đấy thôi.",
"Nam quyết định làm lại món quà từ đầu, cậu nhớ Mẹ thích hoa nhài và những buổi chiều cả nhà quây quần bên nhau ấm cúng.",
"Cậu tự tay trồng một chậu hoa nhài nhỏ, viết thiệp bằng những lời thật lòng nhất mà cậu chưa từng nói với Mẹ trước đây.",
"Hộp quà mới của Nam nhẹ dần lên, cuối cùng bay lơ lửng trên tay cậu như một đám mây nhỏ trắng muốt mềm mại đáng yêu.",
"Ông Tư cười bảo, món quà nặng hay nhẹ không nằm ở giá tiền, mà nằm ở tấm lòng người tặng gửi gắm vào trong đó.",
"Ngày sinh nhật Mẹ, cả nhà trang trí phòng khách bằng hoa và bóng bay, Mẹ bất ngờ đến rơi nước mắt hạnh phúc vô cùng.",
"Linh tặng khăn đan tay, Mẹ quàng lên cổ ấm áp, hộp quà bay vòng quanh phòng như đang nhảy múa chúc mừng sinh nhật bà vậy.",
"Nam tặng chậu hoa nhài và tấm thiệp, Mẹ đọc thiệp khóc cười lẫn lộn, ôm chặt hai con vào lòng đầy yêu thương trìu mến.",
"Cả nhà ăn bánh sinh nhật, hát vang bài chúc mừng, những hộp quà nhẹ bẫng bay lơ lửng trên trần nhà như những vì sao nhỏ xinh.",
"Hàng xóm sang chúc mừng sinh nhật Mẹ, ai cũng ngạc nhiên khi thấy quà tặng bay được, nhưng không ai hỏi lý do kỳ lạ ấy.",
"Ông Tư tặng Mẹ một quyển album ảnh gia đình, hộp quà nhẹ như lông vũ vì chứa đầy kỷ niệm yêu thương của bao năm tháng.",
"Buổi tối, Mẹ đặt chậu hoa nhài bên cửa sổ, hương hoa thơm ngát khắp phòng, bà mỉm cười hạnh phúc nhìn các con đang ngủ say.",
"Nam học được bài học quý giá, từ nay cậu sẽ tặng quà bằng cả tấm lòng, không bao giờ tặng chỉ vì nghĩa vụ nữa đâu.",
"Những hộp quà nhẹ bẫng cuối cùng đáp xuống nhẹ nhàng, như đã hoàn thành sứ mệnh mang yêu thương đến cho người nhận quà hôm nay.",
"Món quà ý nghĩa nhất bạn từng tặng ai là gì? Bình luận câu chuyện món quà của bạn cho mọi người cùng chia sẻ nhé!"]),
E(277,"Đài Phun Nước Ẩn","LUẬT: Đài phun nước chỉ hiện khi ai đó thật lòng ước điều tốt cho người khác",[
"Linh đứng giữa quảng trường khô cằn, một đài phun nước khổng lồ bỗng hiện ra phun nước mát rượi giữa trời nắng nóng gay gắt.",
"Thị trấn Mười Ba đang trải qua đợt nắng nóng kéo dài, mọi người mệt mỏi vì thiếu nước mát và bóng cây xanh che mát đường phố.",
"Ông Tư kể luật Roloc: đài phun nước ẩn chỉ hiện khi ai đó thật lòng ước điều tốt cho người khác, không phải cho mình.",
"Nam thử ước cho mình có thật nhiều kem mát lạnh, nhưng quảng trường vẫn khô cằn không có gì xảy ra với cậu bé cả.",
"Linh nhắm mắt ước cho bà cụ hàng xóm hết bệnh, lập tức một tia nước nhỏ phun lên từ mặt đất khô cằn giữa quảng trường nắng.",
"Mẹ ước cho những người lao công ngoài đường có nước mát để uống, đài phun nước lớn dần lên phun cao hơn trước rất nhiều lần.",
"Ông Tư ước cho cả thị trấn được mát mẻ và bình yên, đài phun nước khổng lồ hiện ra hoàn chỉnh giữa quảng trường rực nắng vàng.",
"Mọi người trong thị trấn kéo đến đài phun nước tắm mát, trẻ con cười đùa tung tóe nước khắp nơi trong niềm vui sướng vô bờ bến.",
"Nam nhận ra ước điều tốt cho người khác cũng mang lại niềm vui cho chính mình, cậu bắt đầu ước cho bạn bè được khỏe mạnh hạnh phúc.",
"Đài phun nước phun cao hơn nữa, cầu vồng hiện ra trên làn nước mát, cả quảng trường trở thành nơi vui chơi đẹp nhất thị trấn này.",
"Một người đàn ông ích kỷ ước cho mình giàu có, đài phun nước lập tức yếu đi, mọi người nhìn ông với ánh mắt trách móc buồn bã.",
"Người đàn ông xấu hổ, đổi lời ước thành mong con gái mình học giỏi, đài phun nước lại phun mạnh trở lại như chưa từng yếu đi.",
"Linh dạy các em nhỏ trong phố cách ước điều tốt cho người khác, mỗi lời ước làm đài phun nước thêm rực rỡ sắc màu cầu vồng.",
"Mẹ mang nước mát từ đài phun về cho những cụ già không đi được xa, bà đi khắp phố chia nước cho mọi nhà cần giúp đỡ.",
"Ông Tư ngồi bên đài phun nước kể chuyện cho trẻ con nghe, tiếng cười của chúng hòa cùng tiếng nước chảy róc rách êm đềm dễ chịu.",
"Khi hoàng hôn buông xuống, đài phun nước mờ dần rồi biến mất, để lại quảng trường mát mẻ và những nụ cười hạnh phúc trên mọi khuôn mặt.",
"Cả gia đình đi bộ về nhà trong gió mát buổi tối, lòng nhẹ nhõm vì đã làm được điều tốt đẹp cho cả thị trấn thân yêu này.",
"Nam hứa từ nay sẽ ước điều tốt cho người khác mỗi ngày, vì niềm vui chia sẻ luôn nhân lên gấp nhiều lần niềm vui riêng.",
"Thị trấn Mười Ba mát mẻ trở lại sau đợt nắng nóng, mọi người vẫn kể nhau nghe về đài phun nước kỳ lạ xuất hiện giữa quảng trường.",
"Nếu đài phun nước ẩn hiện ra, bạn sẽ ước điều tốt nào cho người khác? Bình luận lời ước của bạn cho mọi người nhé!"]),
E(278,"Thành Phố Giấy Tam Giác","LUẬT: Thành phố giấy chỉ đứng vững khi mọi người nhẹ nhàng, giận dữ sẽ làm giấy rách nát",[
"Nam bước vào thành phố làm hoàn toàn bằng giấy, những tòa nhà tam giác cao vút rung rinh theo từng bước chân của cậu bé.",
"Một buổi sáng, sau nhà xuất hiện một thành phố thu nhỏ làm bằng giấy màu, với những tòa nhà hình tam giác đủ màu sắc rực rỡ.",
"Ông Tư cảnh báo luật Roloc: thành phố giấy chỉ đứng vững khi mọi người nhẹ nhàng, giận dữ sẽ làm giấy rách nát thành từng mảnh.",
"Linh bước đi thật khẽ khàng giữa những con phố giấy, những tòa nhà tam giác phát sáng nhẹ nhàng chào đón cô bé đến thăm chơi.",
"Mẹ chạm tay nhẹ vào một tòa nhà giấy, nó mở ra thành một ngôi nhà nhỏ xinh với cửa sổ hình trái tim đáng yêu vô cùng.",
"Nam tò mò chạy nhanh qua phố giấy, gió từ bước chân cậu làm mấy tòa nhà nghiêng ngả suýt đổ sập xuống mặt đất giấy mỏng manh.",
"Ông Tư nhắc Nam phải nhẹ nhàng, thành phố giấy mong manh như cảm xúc con người, mạnh tay một chút là tổn thương ngay lập tức đấy.",
"Những cư dân giấy nhỏ bé xuất hiện, họ cao chỉ bằng ngón tay, vẫy tay chào cả gia đình với nụ cười vẽ bằng mực đen xinh xắn.",
"Linh cúi xuống nói chuyện với cư dân giấy, họ kể thành phố này được gấp từ những lá thư chưa gửi của mọi người trong thị trấn.",
"Mẹ nhận ra một tòa nhà giấy làm từ lá thư bà viết cho mẹ mình ngày xưa, bà xúc động đến rơi nước mắt lặng lẽ một mình.",
"Nam tìm thấy một tòa tháp giấy làm từ bài kiểm tra điểm kém cậu từng giấu, cậu xấu hổ cúi đầu không dám nhìn ai cả.",
"Ông Tư bảo thành phố giấy giữ những điều con người chưa dám nói ra, gấp chúng thành nhà cửa để chúng có nơi nương tựa bình yên.",
"Cả nhà quyết định viết những lá thư thật lòng gửi cho người thân, gấp thành những tòa nhà mới cho thành phố giấy thêm xinh đẹp hơn.",
"Linh viết thư cảm ơn Mẹ, Nam viết thư xin lỗi bạn, Mẹ viết thư cho bà ngoại, Ông Tư viết thư cho người bạn cũ đã mất.",
"Những lá thư tự gấp thành tòa nhà tam giác rực rỡ, thành phố giấy sáng bừng lên như một lễ hội đèn lồng thu nhỏ tuyệt đẹp vô cùng.",
"Cư dân giấy nhảy múa ăn mừng trên những con phố giấy, tiếng nhạc nhỏ xíu vang lên như tiếng chuông gió trong buổi chiều yên bình ấy.",
"Một cơn gió nhẹ thổi qua, thành phố giấy bay lên trời thành hàng nghìn chiếc máy bay giấy, mang theo những lá thư đến người nhận xa xôi.",
"Cả gia đình ngước nhìn bầu trời đầy máy bay giấy màu sắc, lòng nhẹ nhõm vì những điều chưa nói cuối cùng cũng được gửi đi thật xa.",
"Nam và Linh hứa từ nay sẽ nói ra những điều thật lòng, không để chúng gấp lại thành thành phố giấy cô đơn nữa đâu nhé.",
"Nếu viết một lá thư chưa từng gửi, bạn sẽ viết cho ai? Bình luận người bạn muốn gửi thư nhất cho mọi người nhé!"]),
E(279,"Con Đường Vô Hình","LUẬT: Đường vô hình chỉ hiện dưới chân người dám bước đi vì người khác, do dự sẽ biến mất",[
"Linh bước ra khoảng không trên vực sâu, một con đường vô hình hiện ra dưới chân cô sáng lấp lánh như những vì sao nhỏ.",
"Con đường qua đồi bị sạt lở sau cơn mưa lớn, cả thị trấn bị chia cắt, không ai qua lại được phía bên kia đồi nữa.",
"Ông Tư kể luật Roloc: con đường vô hình chỉ hiện dưới chân người dám bước đi vì người khác, do dự sẽ biến mất ngay lập tức.",
"Nam thử bước ra mép vực vì tò mò, nhưng không có con đường nào hiện ra, cậu suýt ngã xuống vực sâu phía dưới đáng sợ.",
"Linh nhớ phía bên kia đồi có bà cụ đang bệnh cần thuốc gấp, cô hít sâu bước ra khoảng không với trái tim đầy quyết tâm mạnh mẽ.",
"Con đường vô hình hiện ra dưới chân Linh, từng viên đá phát sáng dẫn lối cô qua vực sâu trong ánh nắng ban mai rực rỡ đẹp.",
"Mẹ lo lắng gọi Linh quay lại, nhưng Ông Tư giữ bà lại, bảo con đường chỉ dành cho người bước đi vì người khác mà thôi.",
"Nam chạy theo Linh mang theo hộp thuốc, con đường cũng hiện ra dưới chân cậu vì cậu đi vì bà cụ bệnh phía bên kia đồi.",
"Hai anh em bước đi trên con đường vô hình giữa trời, mây bay dưới chân, thị trấn Mười Ba hiện ra nhỏ bé phía dưới xa xôi.",
"Giữa đường, Linh bỗng do dự khi nhìn xuống vực sâu, con đường dưới chân cô mờ dần khiến cô hoảng hốt bám chặt tay Nam ngay.",
"Nam nhắc Linh nghĩ về bà cụ đang chờ thuốc, lòng dũng cảm trở lại, con đường sáng rực lên vững chắc hơn trước rất nhiều lần.",
"Hai anh em đến được phía bên kia đồi, mang thuốc cho bà cụ kịp thời, bà cụ cảm ơn rối rít với đôi mắt rưng rưng xúc động.",
"Dân làng phía bên kia đồi reo hò vui mừng, họ cũng bước lên con đường vô hình mang quà sang cảm ơn thị trấn Mười Ba thân yêu.",
"Con đường vô hình trở thành cây cầu nối hai phía đồi, chỉ những người đi vì người khác mới nhìn thấy và bước qua được nó.",
"Mẹ và Ông Tư chờ hai con ở đầu đường, ôm chầm lấy Nam và Linh khi hai anh em trở về an toàn trong ánh hoàng hôn vàng.",
"Cả gia đình ăn cơm tối ấm cúng, kể nhau nghe chuyến đi trên con đường vô hình kỳ lạ nhất mà họ từng trải qua trong đời mình.",
"Nam học được rằng lòng dũng cảm thật sự là bước đi vì người khác, dù phía trước trông có vẻ không có con đường nào cả.",
"Linh vẽ lại con đường vô hình vào sổ tay, ghi chú rằng nó luôn ở đó, chỉ chờ trái tim dũng cảm bước lên mà thôi đấy.",
"Thị trấn và ngôi làng bên kia đồi từ đó qua lại giúp đỡ nhau thường xuyên, con đường vô hình luôn sáng khi ai đó cần giúp đỡ.",
"Bạn có dám bước lên con đường vô hình vì người khác không? Bình luận người bạn sẵn sàng bước đi vì họ nhất nhé!"]),
E(280,"Thác Nước Vỡ Tan","LUẬT: Thác nước vỡ thành nghìn giọt, mỗi giọt chứa một kỷ niệm, hứng được sẽ nhớ lại điều đã quên",[
"Nam đứng dưới thác nước khổng lồ, thác bỗng vỡ tan thành hàng nghìn giọt nước lấp lánh bay khắp khu rừng xanh mát rượi yên bình.",
"Cả nhà đi dã ngoại đến thác nước sau rừng, nơi dòng nước đổ xuống trắng xóa tạo thành cầu vồng tuyệt đẹp dưới ánh nắng ban mai.",
"Ông Tư kể luật Roloc: thác nước này vỡ thành nghìn giọt, mỗi giọt chứa một kỷ niệm, hứng được sẽ nhớ lại điều đã quên.",
"Linh hứng một giọt nước bằng hai tay, lập tức nhớ lại ngày đầu tiên đi học, Mẹ dắt tay cô qua cổng trường đầy bỡ ngỡ lo âu.",
"Mẹ hứng một giọt nước lớn, nhớ lại tiếng cười của bà ngoại trong căn bếp cũ, bà mỉm cười nước mắt rơi lặng lẽ trên má mình.",
"Nam chạy khắp nơi hứng giọt nước, mỗi giọt cho cậu nhớ một kỷ niệm vui cùng bạn bè, gia đình trong những năm tháng đã qua xa.",
"Ông Tư hứng một giọt nước trong veo, nhớ lại người bạn thân thời trẻ, ông lặng người ngắm thác nước một lúc lâu không nói gì cả.",
"Những giọt nước kỷ niệm bay khắp khu rừng, chạm vào cây lá làm chúng phát sáng nhẹ nhàng như những ngọn đèn nhỏ trong buổi sáng sớm.",
"Linh phát hiện một giọt nước đen buồn bã bay lạc lõng, cô hứng lấy và nhớ lại lần cãi nhau với Nam khiến cả hai buồn rất lâu.",
"Cô chạy đến xin lỗi Nam về chuyện cũ, hai anh em ôm nhau cười, giọt nước đen biến thành trong veo rồi bay lên trời cao xanh thẳm.",
"Mẹ dạy hai con, kỷ niệm buồn cũng đáng trân trọng, vì chúng dạy ta biết yêu thương và tha thứ cho nhau nhiều hơn nữa đấy.",
"Cả nhà cùng nhau hứng những giọt nước kỷ niệm đẹp nhất, kể cho nhau nghe từng câu chuyện trong tiếng thác đổ ầm ầm vang vọng khắp rừng sâu.",
"Nam hứng được giọt nước chứa kỷ niệm ngày cậu học đi xe đạp, Ông Tư chạy theo giữ yên xe suốt buổi chiều nắng vàng ấm áp ấy.",
"Linh hứng giọt nước ngày cả nhà đi biển lần đầu, sóng vỗ bờ cát trắng, tiếng cười vang khắp bãi biển xanh trong của mùa hè năm ấy.",
"Thác nước dần hợp lại thành dòng chảy bình thường, những giọt kỷ niệm cuối cùng bay lên trời thành một đám mây hình trái tim khổng lồ xinh đẹp.",
"Cả gia đình ngồi bên thác ăn trưa, lòng đầy ắp kỷ niệm ấm áp, cảm thấy gắn bó với nhau hơn bao giờ hết trong cuộc đời này nữa.",
"Ông Tư bảo kỷ niệm là kho báu duy nhất không ai lấy mất được, hãy tạo thật nhiều kỷ niệm đẹp cùng người mình yêu thương mỗi ngày.",
"Trên đường về nhà, Nam và Linh hứa sẽ chụp ảnh và viết nhật ký nhiều hơn, để giữ lại mọi kỷ niệm đẹp của gia đình mình mãi mãi.",
"Hoàng hôn buông xuống khu rừng, thác nước lấp lánh ánh vàng, cả nhà ngoái lại nhìn lần cuối trước khi trở về thị trấn Mười Ba yên bình.",
"Kỷ niệm nào bạn muốn hứng lại từ thác nước kỳ lạ này nhất? Bình luận kỷ niệm đẹp nhất của bạn cho mọi người nhé!"]),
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
