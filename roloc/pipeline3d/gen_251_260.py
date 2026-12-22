#!/usr/bin/env python3
# Convert 251-260 Roloc (10 new rules, self-created)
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
E(251,"Quyển Sách Viết Tiếp Giấc Mơ","LUẬT: Sách viết tiếp giấc mơ người đọc, đọc quá ba trang sẽ ngủ trong truyện",[
"Nam tỉnh dậy giữa thư viện khổng lồ, Linh, Mẹ và Ông Tư gọi mãi mà cậu không sao mở mắt ra được.",
"Buổi tối, Nam tìm thấy quyển sách bìa xanh trên bàn học, trang đầu viết đúng giấc mơ đêm qua của cậu.",
"Ông Tư cảnh báo luật Roloc: sách này viết tiếp giấc mơ người đọc, đọc quá ba trang sẽ ngủ trong truyện.",
"Linh đọc trang thứ nhất, thấy mình bay trên thị trấn Mười Ba, tay chạm được cả những đám mây hồng mềm.",
"Mẹ đọc thử một đoạn ngắn, lập tức thấy khu vườn thời trẻ hiện ra, thơm mùi hoa nhài trong nắng sớm.",
"Nam tò mò đọc sang trang thứ hai, giấc mơ của cậu bắt đầu có thêm một cánh cửa đen chưa từng thấy.",
"Ông Tư gấp sách lại thật nhanh, dặn mỗi người chỉ được đọc ba trang rồi phải kể lại cho người khác nghe.",
"Linh kể giấc mơ bay của mình, những dòng chữ trên trang sách lập tức mờ đi như đã hoàn thành nhiệm vụ.",
"Mẹ kể về khu vườn xưa, quyển sách tự lật trang, để lại một chiếc lá nhài thật kẹp giữa hai trang giấy.",
"Nam giấu sách dưới gối, định đêm nay đọc tiếp để biết phía sau cánh cửa đen trong mơ có điều gì.",
"Đêm xuống, quyển sách tự mở ra, những dòng chữ phát sáng bò lên tường, vẽ thành hành lang dài vô tận tối đen.",
"Linh nghe tiếng Nam gọi từ trong sách, nhưng cậu đang ngủ say trên giường, môi mấp máy không thành tiếng rõ ràng.",
"Mẹ lay Nam dậy không được, Ông Tư bảo linh hồn cậu đã bước vào trang thứ tư của quyển sách rồi.",
"Trong giấc mơ, Nam đi qua cánh cửa đen, thấy một thư viện nơi mỗi quyển sách là giấc mơ của một người.",
"Linh quyết định đọc tiếp trang của mình để vào mơ tìm anh, dù Mẹ nắm tay cô lo lắng không muốn buông.",
"Trong mơ, Linh bay qua những kệ sách cao ngất, nghe tiếng Nam gọi từ phía cuối hành lang tối nhất kia.",
"Cánh cửa đen bắt đầu khép lại, Nam bị những dòng chữ quấn quanh chân, kéo sâu vào trong trang sách cuối cùng.",
"Linh nắm tay Nam bay lên, Mẹ và Ông Tư ở ngoài đời cùng kể to giấc mơ của cậu để mở lối về.",
"Nam tỉnh dậy trong vòng tay cả nhà, quyển sách khép lại, trên bìa hiện thêm dòng chữ cảm ơn rất nhỏ xinh.",
"Nếu quyển sách viết tiếp giấc mơ của bạn, bạn có dám đọc trang thứ tư không? Bình luận lựa chọn của bạn nhé!"]),
E(252,"Chiếc Cầu Chỉ Hiện Khi Nắm Tay","LUẬT: Cầu chỉ hiện khi hai người thật lòng nắm tay, buông ra cầu sẽ tan biến",[
"Linh đứng chênh vênh giữa không trung trên vực sâu, Nam hét lớn bảo cô tuyệt đối không được buông tay cậu ra.",
"Sáng nay, con đường qua suối sau làng biến mất, thay bằng vực sâu phủ sương trắng không nhìn thấy đáy đâu cả.",
"Ông Tư giải thích luật Roloc: chiếc cầu này chỉ hiện khi hai người thật lòng nắm tay nhau bước qua vực sâu.",
"Nam nắm tay Linh bước tới mép vực, lập tức những tấm ván gỗ hiện ra dưới chân hai anh em thật chắc chắn.",
"Mẹ nắm tay Ông Tư đi phía sau, chiếc cầu mở rộng thêm, hai bên mọc lên lan can bằng dây leo xanh.",
"Linh nhìn xuống vực sâu đầy sương, chân run lên, nhưng bàn tay Nam siết chặt giúp cô bước tiếp từng bước nhỏ.",
"Giữa cầu, một cơn gió mạnh thổi qua, Linh suýt buông tay vì sợ, tấm ván dưới chân cô lập tức trong suốt dần.",
"Ông Tư nhắc lại luật lần nữa: cầu đọc được lòng tin, ai nắm tay mà còn nghi ngờ thì ván sẽ mỏng đi.",
"Mẹ kể chuyện vui để Linh bớt sợ, tiếng cười của cả nhà khiến những tấm ván sáng lên ấm áp dưới chân.",
"Nam phát hiện phía bên kia vực có một ngôi làng nhỏ, nơi mọi người đều nắm tay nhau đi lại khắp nơi.",
"Linh tò mò muốn chạy nhanh sang trước, nhưng vừa định buông tay, cả chiếc cầu rung lên dữ dội đáng sợ vô cùng.",
"Ông Tư bảo tốc độ không quan trọng, điều quan trọng là không ai bị bỏ lại phía sau trên chiếc cầu này.",
"Mẹ đi chậm lại chờ Ông Tư, dù bà rất muốn sang bờ bên kia để mua thuốc cho người hàng xóm bệnh.",
"Chiếc cầu như hiểu được lòng tốt, bỗng mọc thêm những bông hoa nhỏ dọc lan can, tỏa hương thơm dịu nhẹ khắp.",
"Nam thấy một cậu bé bên kia vực đang khóc, vì không ai nắm tay nên cậu không thể qua cầu về nhà.",
"Cả nhà quyết định quay lại đón cậu bé, dù con đường phía sau dài hơn và sương đang dày lên rất nhanh chóng.",
"Sương mù nuốt mất nửa chiếc cầu, Linh hoảng sợ nắm chặt tay Nam, Mẹ và Ông Tư cùng giữ chặt cậu bé.",
"Năm người nắm tay thành một hàng dài, đồng thanh đếm bước, chiếc cầu sáng rực dẫn họ qua vực an toàn tuyệt đối.",
"Cậu bé về được với gia đình mình, chiếc cầu tan thành những cánh hoa bay theo gió chiều vàng ấm áp hiền hòa.",
"Nếu phải nắm tay một người để qua chiếc cầu kỳ lạ, bạn sẽ chọn ai? Bình luận người bạn tin nhất nhé!"]),
E(253,"Tấm Bản Đồ Vẽ Nỗi Sợ","LUẬT: Bản đồ vẽ nơi người cầm sợ nhất, xé bỏ nó nỗi sợ sẽ tìm đến nhà",[
"Nam nhìn tấm bản đồ trên tay, thấy dấu chấm đỏ nhấp nháy ngay trong phòng ngủ của chính mình lúc nửa đêm.",
"Trong kho cũ, Linh tìm thấy tấm bản đồ da thuộc, trên đó không có đường phố mà chỉ có một dấu chấm đỏ.",
"Ông Tư cảnh báo luật Roloc: bản đồ này vẽ nơi người cầm sợ nhất, xé bỏ nó nỗi sợ sẽ tìm đến nhà.",
"Linh cầm bản đồ lên, dấu chấm đỏ lập tức di chuyển đến lớp học, nơi cô sắp thuyết trình trước cả lớp đông.",
"Mẹ chạm tay vào bản đồ, dấu chấm chạy về bệnh viện, nơi bà từng chờ tin người thân suốt một đêm dài.",
"Nam cười nói mình chẳng sợ gì cả, nhưng dấu chấm đỏ vẫn đứng yên trong phòng ngủ của cậu không hề nhúc nhích.",
"Ông Tư bảo bản đồ không nói dối, nó chỉ chỉ ra nơi trái tim người cầm đang run rẩy nhất mà thôi.",
"Linh quyết định mang bản đồ đến trường, tập thuyết trình trước gương cho đến khi dấu chấm đỏ mờ dần đi hẳn.",
"Mẹ đến bệnh viện thăm người quen, mang theo cháo nóng, và dấu chấm của bà biến thành hình trái tim nhỏ xinh.",
"Nam vẫn tránh vào phòng ngủ khi trời tối, cậu ngủ ở phòng khách, nhưng bản đồ vẫn chỉ về căn phòng ấy.",
"Linh hỏi Nam thật lòng sợ điều gì, cậu im lặng rất lâu rồi thừa nhận mình sợ bóng tối từ nhỏ đến giờ.",
"Mẹ lắp đèn ngủ hình ngôi sao trong phòng Nam, Ông Tư kể chuyện cười cho cậu nghe trước giờ đi ngủ mỗi tối.",
"Đêm đầu tiên, Nam vẫn run khi tắt đèn lớn, nhưng ánh sao nhỏ giúp cậu bình tĩnh hơn rất nhiều so với trước.",
"Tấm bản đồ bắt đầu vẽ thêm những con đường mới, dẫn từ nỗi sợ đến những nơi đầy ánh sáng ấm áp hiền hòa.",
"Nam nhận ra bản đồ không muốn dọa cậu, nó muốn cậu đi qua nỗi sợ thay vì chạy trốn mãi mãi nữa.",
"Một đêm mưa gió, điện trong nhà tắt phụt, phòng Nam tối đen, dấu chấm đỏ trên bản đồ sáng rực lên đáng sợ.",
"Nam run rẩy ôm chăn, nhưng cậu nhớ lời Linh, hít thở sâu và tự bước ra mở cửa phòng trong bóng tối.",
"Linh, Mẹ và Ông Tư đang chờ ngoài hành lang với nến sáng, cả nhà ôm nhau cười khi điện sáng trở lại bình thường.",
"Tấm bản đồ gấp lại thành một ngôi sao giấy nhỏ, nằm yên trong ngăn kéo như đã hoàn thành sứ mệnh của mình.",
"Nỗi sợ nào bạn muốn đối mặt nhất trong năm nay? Bình luận điều bạn quyết tâm vượt qua cho mọi người cùng biết nhé!"]),
E(254,"Chiếc La Bàn Chỉ Về Nhà","LUẬT: La bàn không chỉ hướng bắc, nó chỉ về nơi người cầm thấy bình yên nhất",[
"Linh lạc giữa rừng sương mù dày đặc, chiếc la bàn trên tay quay vòng vòng rồi chỉ thẳng vào bóng tối phía trước.",
"Nam nhặt được chiếc la bàn đồng cũ ở bến xe, kim của nó không bao giờ chỉ về hướng bắc như thường lệ.",
"Ông Tư giải thích luật Roloc: la bàn này chỉ về nơi người cầm cảm thấy bình yên nhất trong lòng mình lúc ấy.",
"Linh cầm la bàn nghĩ về nhà, kim lập tức quay về phía con đường nhỏ dẫn ra khỏi khu rừng sương mù dày.",
"Mẹ cầm la bàn, kim chỉ về căn bếp nhỏ, nơi cả gia đình quây quần ăn cơm tối mỗi ngày ấm cúng vui vẻ.",
"Nam thử nghĩ về sân bóng, kim la bàn quay sang hướng khác, khiến cậu bật cười vì bị nó bắt bài mất rồi.",
"Ông Tư cầm la bàn thật lâu, kim chỉ về gốc cây xoài trước sân, nơi ông hay ngồi uống trà buổi chiều mát.",
"Cả nhà quyết định dùng la bàn để tìm đường về khi đi dã ngoại trong rừng vào cuối tuần nắng đẹp sắp tới.",
"Trong rừng, sương mù bất ngờ kéo đến dày đặc, mọi lối mòn quen thuộc đều biến mất sau làn sương trắng xóa lạnh lẽo.",
"Linh cầm la bàn dẫn đường, nhưng kim cứ quay vòng vì trong lòng cô đang hoảng sợ không nghĩ được điều gì rõ.",
"Mẹ nắm tay Linh trấn an, bảo cô nhắm mắt nghĩ về bữa cơm tối và tiếng cười của cả nhà mình yêu thương.",
"Kim la bàn dần ổn định, chỉ về một hướng duy nhất xuyên qua những thân cây cao lớn phủ đầy sương trắng lạnh.",
"Nam đi trước mở đường, Ông Tư đi cuối cùng, cả nhà bám theo nhau từng bước chậm rãi nhưng chắc chắn an toàn.",
"Giữa rừng, họ gặp một cụ già đi lạc, la bàn trên tay cụ chỉ về ngôi làng nhỏ phía bên kia đồi xanh.",
"Cả nhà đưa cụ già về làng trước, dù đường về nhà mình sẽ dài hơn và trời sắp tối đến nơi rồi đấy.",
"Khi quay lại rừng, sương mù dày hơn trước, kim la bàn của Linh lại bắt đầu quay vòng vòng không ngừng nghỉ nữa.",
"Linh nhớ lại cảm giác bình yên khi cả nhà nắm tay nhau, kim la bàn lập tức dừng lại chỉ đúng một hướng duy nhất.",
"Ánh đèn nhà hiện ra sau rặng cây, cả gia đình reo lên vui mừng, chạy nhanh về phía cổng nhà thân thuộc ấm áp.",
"Chiếc la bàn được treo cạnh cửa chính, nhắc mọi người rằng nhà là nơi bình yên nhất để trở về mỗi ngày.",
"Nơi nào khiến bạn cảm thấy bình yên nhất? Bình luận địa điểm đặc biệt của bạn cho mọi người cùng chia sẻ nhé!"]),
E(255,"Cây Đèn Lồng Thắp Bằng Lời Xin Lỗi","LUẬT: Đèn lồng chỉ sáng khi nghe lời xin lỗi thật lòng, nói dối đèn sẽ tắt hẳn",[
"Nam đứng trong bóng tối sân nhà, cây đèn lồng trên tay tắt ngúm dù cậu đã xin lỗi Linh ba lần liên tục.",
"Lễ hội đèn lồng sắp đến, Mẹ mua một cây đèn giấy đỏ rất đẹp, nhưng thắp mãi mà nó không chịu sáng lên.",
"Ông Tư giải thích luật Roloc: đèn này chỉ sáng khi nghe lời xin lỗi thật lòng, nói dối đèn sẽ tắt hẳn ngay.",
"Linh nhớ lại hôm qua Nam làm rách quyển vở của cô, cậu chỉ nói xin lỗi cho qua chuyện mà thôi đấy.",
"Mẹ thử xin lỗi Ông Tư vì nấu canh mặn hôm trước, cây đèn lập tức sáng lên một đốm lửa nhỏ ấm áp.",
"Nam ngượng ngùng nhìn Linh, cậu biết mình sai nhưng vẫn cứng đầu không muốn thừa nhận trước mặt cả nhà mình nữa.",
"Ông Tư kể cây đèn lồng này từng thuộc về một người thợ làm đèn, người luôn tin lời xin lỗi chữa lành mọi thứ.",
"Linh treo đèn lên cành cây trước sân, ánh sáng yếu ớt của nó chỉ đủ soi một góc nhỏ tối tăm lạnh lẽo.",
"Mẹ bảo Nam rằng xin lỗi không làm cậu nhỏ đi, ngược lại nó cho thấy cậu đủ lớn để nhận lỗi của mình.",
"Nam nhớ lại lúc làm rách vở, cậu đã cười trêu Linh thay vì giúp cô dán lại những trang giấy bị rách ấy.",
"Linh lặng lẽ lấy băng keo dán vở một mình, ánh đèn trên cành cây mờ dần như sắp tắt hẳn đến nơi rồi.",
"Ông Tư xin lỗi Mẹ vì hôm qua cáu gắt vô cớ, cây đèn sáng thêm một chút, ấm áp hơn trước rất nhiều.",
"Cả nhà lần lượt nói lời xin lỗi thật lòng với nhau, cây đèn lồng sáng dần lên rực rỡ giữa sân nhà tối.",
"Chỉ còn Nam im lặng cúi đầu, ánh đèn chập chờn như đang chờ đợi một lời nói thật từ chính cậu bé ấy.",
"Nam bước đến trước mặt Linh, hít một hơi sâu, nói rõ mình sai ở đâu và hứa sẽ sửa lại quyển vở cho cô.",
"Linh mỉm cười gật đầu tha thứ, nhưng cây đèn vẫn chưa sáng hẳn, như còn thiếu một điều gì đó nữa chưa đủ.",
"Nam lấy tiền tiết kiệm mua quyển vở mới tặng Linh, tự tay chép lại những trang bài học đã bị rách hôm trước.",
"Cây đèn lồng bừng sáng rực rỡ, chiếu khắp sân nhà, hàng xóm kéo đến xem và cùng nhau thắp đèn lễ hội vui vẻ.",
"Đêm lễ hội, cả gia đình thả đèn lồng lên trời, mang theo những lời xin lỗi và tha thứ bay xa thật xa.",
"Bạn đã từng khó nói lời xin lỗi với ai chưa? Bình luận câu chuyện của bạn, biết đâu hôm nay là lúc thích hợp nhé!"]),
E(256,"Chiếc Khăn Bay Theo Gió Ký Ức","LUẬT: Khăn bay đến nơi chứa kỷ niệm đẹp nhất của chủ nhân, giữ chặt sẽ rách",[
"Linh chạy theo chiếc khăn hồng bay vút lên trời, Nam, Mẹ và Ông Tư hoảng hốt đuổi theo qua khắp con phố dài.",
"Buổi sáng gió lớn, chiếc khăn yêu thích của Linh bất ngờ tuột khỏi cổ, bay lên cao dù không có cơn gió nào mạnh.",
"Ông Tư cảnh báo luật Roloc: khăn này bay đến nơi chứa kỷ niệm đẹp nhất của chủ nhân, giữ chặt nó sẽ bị rách.",
"Linh chạy theo chiếc khăn qua chợ đông đúc, nó lượn vòng trên những sạp hàng rồi bay về phía trường học cũ thân quen.",
"Mẹ nhớ chiếc khăn này do bà ngoại đan tặng Linh, mỗi mũi len đều chứa đầy tình thương của người bà hiền hậu.",
"Nam leo lên bức tường thấp định chụp lấy khăn, nhưng nó nhẹ nhàng né tránh như đang chơi trốn tìm với cậu vậy.",
"Ông Tư bảo cả nhà cứ đi theo chậm rãi, chiếc khăn đang dẫn họ đến một nơi quan trọng nào đó trong ký ức.",
"Chiếc khăn bay qua cây cầu nhỏ, dừng lại lơ lửng trên mặt sông nơi Linh từng thả thuyền giấy hồi còn bé thơ.",
"Linh nhớ lại những buổi chiều bà ngoại dắt cô ra sông, kể chuyện cổ tích dưới bóng cây đa già mát rượi yên bình.",
"Mẹ lặng người khi thấy chiếc khăn bay tiếp về ngôi nhà cũ của bà ngoại, nay đã phủ đầy dây leo xanh um.",
"Nam đẩy cánh cổng gỗ đã cũ, cả nhà bước vào khu vườn quen thuộc nơi đầy ắp kỷ niệm tuổi thơ của Linh bé nhỏ.",
"Chiếc khăn đáp xuống chiếc ghế đá nơi bà ngoại hay ngồi đan len, nhẹ nhàng như một bàn tay vô hình đặt xuống.",
"Linh ngồi xuống ghế đá, nước mắt rơi khi nhớ giọng bà, Mẹ ôm cô vào lòng vỗ về thật dịu dàng ấm áp.",
"Ông Tư kể bà ngoại từng nói, kỷ niệm đẹp không mất đi, chúng chỉ chờ người ta quay lại thăm chúng mà thôi.",
"Nam phát hiện dưới ghế đá có một chiếc hộp thiếc nhỏ, bên trong là những bức thư bà ngoại viết cho Linh yêu quý.",
"Linh mở thư ra đọc, từng dòng chữ run run kể bà tự hào về cháu gái mình đến nhường nào trong cuộc đời này.",
"Cơn gió bất ngờ nổi lên mạnh mẽ, chiếc khăn lại bay vút lên cao, như muốn dẫn cả nhà đi thêm một nơi nữa.",
"Linh không chạy theo nữa, cô mỉm cười vẫy tay, hiểu rằng chiếc khăn đã hoàn thành chuyến đi của nó rồi hôm nay.",
"Chiếc khăn nhẹ nhàng đáp xuống vai Linh, ấm áp như vòng tay bà ngoại ôm cô từ một nơi rất xa xôi nào đó.",
"Kỷ niệm đẹp nhất của bạn gắn với nơi nào? Bình luận địa điểm khiến bạn nhớ mãi không quên cho mọi người nhé!"]),
E(257,"Hồ Nước Giữ Tiếng Cười","LUẬT: Hồ giữ lại tiếng cười của người đến thăm, buồn bã đến hồ sẽ trả lại tiếng cười",[
"Mẹ ngồi bên hồ nước lặng lẽ khóc, bỗng mặt hồ vang lên tiếng cười của chính bà từ nhiều năm về trước xa.",
"Cuối tuần, cả nhà đi dã ngoại bên hồ nước trong xanh, nơi mặt nước phẳng lặng như một tấm gương khổng lồ sáng.",
"Ông Tư kể luật Roloc: hồ này giữ lại tiếng cười của người đến thăm, khi buồn bã hồ sẽ trả lại tiếng cười ấy.",
"Linh cười vang khi Nam trượt chân ngã xuống bãi cỏ, tiếng cười của cô vọng khắp mặt hồ trong xanh yên tĩnh ấy.",
"Mẹ cười khi Ông Tư kể chuyện cười cũ, tiếng cười của bà hòa cùng tiếng chim hót trên những cành cây cao.",
"Nam hét lên thật to bên hồ, nhưng mặt nước chỉ phản chiếu lại tiếng cười, không trả lại tiếng hét của cậu bé.",
"Ông Tư giải thích hồ chỉ giữ những khoảnh khắc vui vẻ thật lòng, không giữ giận dữ hay nỗi buồn của con người đâu.",
"Cả nhà ăn trưa bên hồ, cười nói rộn ràng, mặt nước lấp lánh như đang ghi nhớ từng tiếng cười của họ hôm nay.",
"Vài tuần sau, Mẹ buồn vì công việc không thuận lợi, bà lặng lẽ ra hồ ngồi một mình vào buổi chiều tà muộn.",
"Mặt hồ bỗng vang lên tiếng cười của cả gia đình hôm dã ngoại, rõ ràng như họ đang ở ngay bên cạnh bà vậy.",
"Mẹ bật khóc rồi bật cười, nhớ rằng mình không hề đơn độc, gia đình luôn ở bên bà trong mọi lúc khó khăn nhất.",
"Nam và Linh chạy ra hồ tìm Mẹ, thấy bà đang mỉm cười nhìn mặt nước, lòng nhẹ nhõm hơn rất nhiều rồi đấy.",
"Ông Tư mang theo ấm trà nóng, cả nhà ngồi bên hồ ngắm hoàng hôn, kể nhau nghe những chuyện vui trong tuần qua.",
"Linh đề nghị mỗi tháng cả nhà ra hồ một lần, gửi vào đó thật nhiều tiếng cười để dành cho những ngày buồn.",
"Nam cười to nhất có thể, cố tình gửi tiếng cười của mình vào hồ như gửi tiền tiết kiệm cho tương lai sau này.",
"Mẹ dạy hai con rằng tiếng cười chia sẻ sẽ nhân lên, còn nỗi buồn chia sẻ sẽ nhẹ đi rất nhiều lần đấy.",
"Hoàng hôn buông xuống mặt hồ vàng rực, tiếng cười của cả nhà vang xa, mặt nước gợn sóng như đang mỉm cười đáp lại.",
"Trên đường về nhà, Linh ngoái lại nhìn hồ, thấy mặt nước sáng lấp lánh như đang nháy mắt chào tạm biệt cả gia đình.",
"Từ đó, mỗi khi ai trong nhà buồn, cả nhà lại ra hồ ngồi, nghe lại tiếng cười của chính mình ngày trước.",
"Tiếng cười nào bạn muốn gửi vào hồ nước kỳ lạ này? Bình luận khoảnh khắc vui nhất của bạn cho mọi người nhé!"]),
E(258,"Chiếc Túi Đựng Bóng Tối","LUẬT: Túi đựng bóng tối thật, mở ban ngày đêm sẽ tràn ra, chỉ mở khi cần che chở",[
"Nam mở chiếc túi vải đen giữa sân trưa nắng, bóng tối tràn ra nuốt chửng cả khu vườn trong vài giây ngắn ngủi.",
"Ông Tư mang về một chiếc túi vải đen cũ, dặn cả nhà tuyệt đối không được mở ra khi trời đang sáng rõ.",
"Ông Tư giải thích luật Roloc: túi này đựng bóng tối thật, mở ban ngày đêm sẽ tràn ra khắp nơi xung quanh mình.",
"Linh tò mò nhìn chiếc túi phồng lên xẹp xuống như đang thở, bên trong vang lên tiếng gió đêm rất khẽ xa xăm.",
"Mẹ cất chiếc túi vào tủ khóa kỹ, dặn Nam không được nghịch ngợm với những thứ mình chưa hiểu rõ nguồn gốc của chúng.",
"Nam vẫn lén lấy túi ra sân khi cả nhà đi chợ, cậu muốn xem bóng tối thật trông như thế nào tận mắt mình.",
"Cậu hé miệng túi một chút, bóng tối đặc quánh tràn ra như khói đen, che mất ánh nắng giữa trưa hè oi bức.",
"Chim chóc hoảng hốt bay tán loạn, gà trong sân kêu quang quác, Nam sợ hãi cố buộc miệng túi lại thật nhanh chóng ngay.",
"Nhưng bóng tối đã tràn khắp vườn, Nam không nhìn thấy đường vào nhà, chỉ nghe tiếng Mẹ gọi từ phía cổng xa.",
"Linh và Mẹ về đến cổng, thấy khu vườn tối đen giữa trưa, Ông Tư lập tức hiểu chuyện gì đã xảy ra rồi đây.",
"Ông Tư bảo mọi người đứng yên, bóng tối trong túi không làm hại ai, nó chỉ sợ ánh sáng mạnh chiếu vào mình.",
"Mẹ thắp đèn pin chiếu vào vườn, bóng tối co lại dần, chui trở về chiếc túi như một con vật nhỏ ngoan ngoãn hiền.",
"Nam khóc vì sợ và hối hận, cậu xin lỗi cả nhà vì đã không nghe lời dặn của Ông Tư từ đầu buổi sáng.",
"Ông Tư kể chiếc túi từng cứu cả làng, khi bóng tối che chở mọi người khỏi cơn bão lớn nhiều năm về trước.",
"Linh hỏi vậy bóng tối không phải lúc nào cũng xấu, Ông Tư gật đầu bảo mọi thứ đều có lúc cần thiết riêng.",
"Đêm đó mất điện toàn khu phố, cả nhà dùng bóng tối trong túi làm mát phòng, ngủ ngon hơn hẳn mọi đêm khác.",
"Nam học được bài học lớn, từ đó cậu luôn hỏi kỹ trước khi chạm vào bất kỳ món đồ lạ nào trong nhà mình.",
"Chiếc túi được cất lại vào tủ, lần này Nam tự tay khóa tủ và đưa chìa khóa cho Mẹ giữ hộ mình cẩn thận.",
"Cả nhà ăn cơm tối dưới ánh đèn ấm, Nam kể lại cảm giác đứng trong bóng tối giữa trưa cho mọi người nghe chăm chú.",
"Theo bạn, bóng tối có đáng sợ không hay cũng có lúc hữu ích? Bình luận suy nghĩ của bạn cho mọi người nhé!"]),
E(259,"Cánh Đồng Hoa Nở Khi Nói Lời Tử Tế","LUẬT: Hoa chỉ nở khi nghe lời tử tế thật lòng, lời ác ý sẽ làm hoa héo úa",[
"Linh đứng giữa cánh đồng hoa héo úa, Nam vừa nói một câu vô tình khiến cả cánh đồng cúi đầu buồn bã lặng im.",
"Cả nhà đi thăm cánh đồng hoa sau làng, nơi hàng nghìn bông hoa đủ màu sắc đang chờ nở rộ trong nắng sớm mai.",
"Ông Tư giải thích luật Roloc: hoa ở đây chỉ nở khi nghe lời tử tế thật lòng, lời ác ý làm hoa héo úa ngay.",
"Linh khen một bông hoa vàng xinh đẹp, bông hoa lập tức nở bung rực rỡ, tỏa hương thơm ngọt ngào khắp cánh đồng rộng.",
"Mẹ cảm ơn người nông dân đã chăm sóc cánh đồng, hàng loạt bông hoa quanh bà cùng nở rộ như đang mỉm cười vui vẻ.",
"Nam buột miệng chê hoa này xấu quá, những bông hoa gần cậu lập tức cúi xuống héo úa, cánh hoa rụng lả tả xuống đất.",
"Linh trách Nam nói năng vô ý, nhưng lời trách móc cũng khiến thêm vài bông hoa nữa cúi đầu buồn bã lặng im theo.",
"Ông Tư bảo lời tử tế không chỉ dành cho hoa, con người nghe lời ác ý cũng héo úa như vậy mà thôi đấy.",
"Nam lặng người suy nghĩ, cậu nhớ lại những lần mình nói lời làm Linh buồn mà chưa từng xin lỗi cô thật lòng.",
"Mẹ nắm tay Nam, bảo cậu thử nói điều tử tế với cánh đồng, bắt đầu từ việc thừa nhận lỗi của mình hôm nay.",
"Nam cúi đầu xin lỗi những bông hoa, nói cậu sẽ học cách nói năng cẩn thận hơn với mọi người xung quanh mình nữa.",
"Một bông hoa nhỏ gần chân Nam từ từ ngẩng lên, hé nở một cánh hoa mỏng manh như đang tha thứ cho cậu bé.",
"Linh cũng xin lỗi Nam vì đã trách mắng cậu nặng lời, thêm nhiều bông hoa nữa nở rộ quanh hai anh em vui vẻ.",
"Cả nhà đi khắp cánh đồng nói lời cảm ơn, lời khen thật lòng, hoa nở rộ thành một biển màu sắc rực rỡ tuyệt đẹp.",
"Người nông dân mỉm cười bảo cánh đồng này dạy cả làng bài học về lời nói từ bao nhiêu năm nay rồi đấy nhé.",
"Nam hứa từ nay sẽ nghĩ kỹ trước khi nói, vì một câu vô tình cũng có thể làm người khác buồn rất lâu sau.",
"Hoàng hôn buông xuống cánh đồng hoa rực rỡ, cả gia đình chụp ảnh kỷ niệm giữa biển hoa thơm ngát dịu dàng ấm áp.",
"Trên đường về, Linh tặng Mẹ một bó hoa nhỏ, Mẹ cười hạnh phúc ôm bó hoa vào lòng thật chặt yêu thương.",
"Nam nhìn lại cánh đồng hoa nở rộ phía sau, tự nhắc mình lời tử tế không tốn gì mà làm đẹp cả thế giới này.",
"Hôm nay bạn đã nói lời tử tế với ai chưa? Bình luận một câu khen dành cho người bạn yêu quý nhất nhé!"]),
E(260,"Ngọn Hải Đăng Giữa Phố","LUẬT: Hải đăng chỉ sáng khi có người lạc lối thật sự cần, tò mò sẽ không thấy đèn",[
"Linh đứng giữa phố sương mù dày đặc, một ngọn hải đăng khổng lồ bỗng sáng lên ngay giữa ngã tư quen thuộc của thị trấn.",
"Một buổi tối sương mù bao phủ thị trấn Mười Ba, mọi con đường quen thuộc đều trở nên xa lạ và khó nhận ra.",
"Ông Tư kể luật Roloc: hải đăng giữa phố chỉ sáng khi có người lạc lối thật sự cần, tò mò sẽ không thấy đèn.",
"Nam đi mua thuốc cho Mẹ giữa sương mù, cậu lạc đường dù con phố này cậu đã đi hàng trăm lần trước đó rồi.",
"Linh ở nhà lo lắng chờ anh, cô quyết định cầm đèn pin ra phố tìm Nam dù sương mù dày đặc nguy hiểm vô cùng.",
"Mẹ muốn đi cùng Linh, nhưng Ông Tư bảo bà ở nhà giữ cửa mở, ánh đèn nhà sẽ là dấu hiệu cho hai con.",
"Giữa ngã tư, Linh bỗng thấy một ngọn hải đăng cao lớn hiện ra, ánh đèn quay vòng chiếu xuyên qua màn sương dày đặc.",
"Ánh đèn hải đăng chỉ về một con hẻm nhỏ, nơi Nam đang đứng co ro vì lạnh và không biết đường về nhà mình.",
"Linh chạy đến ôm chầm lấy anh, Nam mừng rỡ vì cuối cùng cũng có người tìm thấy mình giữa màn sương mù lạnh lẽo này.",
"Ông Tư xuất hiện phía sau hai anh em, ông đã lặng lẽ đi theo Linh từ nhà để bảo vệ cô bé an toàn.",
"Ngọn hải đăng chiếu sáng con đường về nhà, từng viên đá lát đường phát sáng dẫn lối cho cả ba người đi an toàn.",
"Mẹ đứng trước cửa nhà vẫy tay, ánh đèn ấm áp từ căn bếp hòa cùng ánh hải đăng tạo thành con đường sáng rực.",
"Khi cả nhà vào đến sân an toàn, ngọn hải đăng mờ dần rồi biến mất, như chưa từng tồn tại giữa ngã tư phố.",
"Ông Tư bảo hải đăng không chỉ dẫn đường trên phố, nó còn xuất hiện khi con người lạc lối trong chính lòng mình nữa.",
"Linh nhớ lại những lúc mình buồn bã không biết chia sẻ cùng ai, cô ước giá như lúc đó cũng có ánh đèn dẫn lối.",
"Mẹ ôm hai con vào lòng, bảo gia đình chính là ngọn hải đăng của nhau, luôn sáng khi ai đó cần nhất trong đời.",
"Nam hứa từ nay đi đâu cũng mang theo đèn pin và nói rõ với Mẹ, để cả nhà không phải lo lắng tìm kiếm nữa.",
"Đêm đó cả nhà ăn cháo nóng bên nhau, ngoài cửa sổ sương mù vẫn dày, nhưng trong nhà ấm áp và sáng đèn rực rỡ.",
"Sáng hôm sau trời trong xanh trở lại, ngã tư phố bình thường như mọi ngày, không còn dấu vết hải đăng nào nữa cả.",
"Ai là ngọn hải đăng trong cuộc đời bạn, luôn dẫn lối khi bạn lạc hướng? Bình luận tên người ấy để cảm ơn nhé!"]),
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
