#!/usr/bin/env python3
# Convert 321-330 Roloc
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
E(321,"Con Đường Không Cho Phép Quay Đầu","LUẬT: Con đường sau nhà chỉ cho đi thẳng, ai quay đầu sẽ trở lại điểm xuất phát, muốn về phải đi hết vòng và giúp một người lạ",[
"Nam quay đầu chạy về lấy cuốn vở bỏ quên, nhưng chớp mắt cậu lại đứng đúng chỗ xuất phát, Linh và Mẹ sững sờ nhìn con đường sau nhà kỳ lạ.",
"Sáng nay hai anh em đi học qua con đường tắt sau nhà như mọi ngày, nhưng cứ quay đầu lại là cả hai trở về trước cổng nhà mình ngay lập tức.",
"Ông Tư giải thích luật Roloc: con đường này chỉ cho đi thẳng, ai quay đầu sẽ về điểm xuất phát, muốn về nhà phải đi hết vòng và giúp một người lạ.",
"Linh thử đi thẳng không ngoái lại, con đường mở ra hàng cây xanh mát chưa từng thấy, cô bé gọi anh trai đi theo mình thật nhanh lên nào anh ơi.",
"Mẹ đứng trước cổng lo lắng gọi hai con, nhưng tiếng gọi vọng lại từ phía trước, bà quyết định đi thẳng theo con đường để tìm Nam và Linh ngay.",
"Nam ngoái đầu nhìn Mẹ một cái, lập tức cậu trở lại trước cổng, cuốn vở vẫn nằm trên bậc thềm, cậu hiểu luật này không đùa được chút nào nữa rồi.",
"Ông Tư nhắc luật lần hai: con đường dạy người ta đừng sống mãi với tiếc nuối, cứ quay đầu nhìn quá khứ thì không bao giờ đến được nơi mình muốn đến.",
"Hai anh em nắm tay nhau đi thẳng, không ai dám ngoái lại, con đường dần hiện ra những ngôi nhà nhỏ xinh và mùi bánh thơm từ tiệm cuối phố nhỏ.",
"Giữa đường một bà cụ đánh rơi giỏ cam lăn khắp mặt đường, Nam và Linh dừng lại nhặt giúp bà, bà cụ cười hiền cảm ơn hai cháu ngoan ngoãn lễ phép.",
"Bà cụ chỉ cho hai anh em lối rẽ tắt về trường, hóa ra giúp người lạ chính là chìa khóa mở đoạn đường cuối cùng của con đường kỳ lạ này hôm nay.",
"Mẹ đi thẳng một mạch gặp Ông Tư ở ngã ba, hai người cùng giúp một chú giao hàng đẩy xe qua dốc, rồi con đường mở thẳng về phía trường học luôn.",
"Nam nhận ra trước đây cậu hay tiếc nuối chuyện cũ, cứ nghĩ mãi về bài kiểm tra hỏng, hôm nay cậu học cách đi thẳng và cố gắng cho ngày mai tốt hơn.",
"Linh nhặt được chiếc lá hình trái tim trên đường, cô bé ép vào vở làm kỷ niệm chuyến đi không quay đầu đầu tiên trong đời mình thật đáng nhớ luôn.",
"Chiều tan học cả nhà đi con đường ấy về, không ai ngoái lại, họ giúp một em bé tìm lại quả bóng, con đường đưa cả nhà về cổng nhanh lạ thường.",
"Mẹ nấu bữa tối kể chuyện con đường, bà bảo đi thẳng không có nghĩa là quên quá khứ, mà là mang bài học theo rồi bước tiếp thật vững vàng con nhé.",
"Ông Tư vẽ bản đồ con đường không quay đầu treo ở phòng khách, ông dặn mỗi lần muốn bỏ cuộc hãy nhìn bản đồ mà bước tiếp một bước nữa thôi cháu nhé.",
"Hàng xóm nghe chuyện cũng đi thử con đường, ai giúp người lạ đều về nhà nhanh, ai chỉ lo cho mình đều vòng vòng mãi không thoát ra được chút nào.",
"Từ đó thị trấn Mười Ba có con đường tốt bụng nổi tiếng, người đi đường ai cũng sẵn sàng giúp nhau, con phố nhỏ ấm áp tình người hơn trước rất nhiều.",
"Ông Tư ghi luật con đường vào sổ, dặn hai cháu đừng quay đầu vì tiếc nuối, hãy đi thẳng và giúp người khác, đường về sẽ tự mở ra trước mắt các cháu.",
"Điều gì trong quá khứ khiến bạn cứ muốn quay đầu lại vậy? Bình luận chia sẻ, biết đâu đi thẳng tiếp sẽ mở ra con đường đẹp hơn cho bạn đó nhé!"]),
E(322,"Những Giọt Nước Không Thể Chạm Đất","LUẬT: Mưa ở Roloc không chạm đất được, giọt nước chỉ rơi xuống khi có người nói lời cảm ơn, càng biết ơn mưa càng mát lành",[
"Cơn mưa rào bất ngờ ập đến, nhưng hàng nghìn giọt nước lơ lửng giữa không trung không chạm đất, Nam và Linh ngước nhìn sững sờ trước sân nhà mình luôn.",
"Chiều nay thị trấn Mười Ba nóng oi ả, mây đen kéo đến mà mưa không rơi xuống được, giọt nước treo lơ lửng như những viên pha lê trong suốt đẹp lạ thường.",
"Ông Tư giải thích luật Roloc: giọt mưa chỉ chạm đất khi có người nói lời cảm ơn, càng nhiều người biết ơn mưa càng rơi mát lành xuống thị trấn nhỏ này.",
"Linh chắp tay cảm ơn cơn mưa sắp đến tưới cây, mấy giọt nước trên đầu cô bé rơi xuống mát lạnh, cô reo lên vui mừng gọi anh trai thử ngay đi.",
"Nam cảm ơn Mẹ nấu bữa trưa ngon, mưa quanh cậu rơi rào rào xuống sân, cậu cười lớn chạy vòng quanh đón những giọt mưa mát lành đầu tiên hôm nay luôn.",
"Mẹ cảm ơn Ông Tư chăm vườn mỗi sáng, mưa rơi xuống luống rau xanh tốt, bà mỉm cười nhìn khu vườn được tưới mát sau bao ngày nắng nóng oi bức này.",
"Ông Tư nhắc luật lần hai: lòng biết ơn làm mưa rơi xuống đất, người vô ơn đứng dưới mây đen cũng khô cong, trời đất luôn nghe thấy lời cảm ơn chân thành nhất.",
"Hàng xóm nghe chuyện chạy ra sân nói lời cảm ơn, người cảm ơn cha mẹ, người cảm ơn bạn bè, mưa rơi khắp xóm nhỏ mát lành rộn ràng tiếng cười vui vẻ.",
"Một cậu bé cảm ơn cô giáo dạy mình đọc chữ, mưa rơi xuống mái trường, cô giáo đứng dưới hiên rưng rưng nghe học trò nói lời biết ơn thật lòng mình.",
"Một bà cụ cảm ơn người hàng xóm hay đỡ bà qua đường, mưa rơi xuống con phố nhỏ, hai bà cháu ôm nhau cười dưới cơn mưa mát lành bất ngờ hôm nay.",
"Nam cảm ơn Linh hay nhường đồ chơi cho mình, mưa rơi dày hơn quanh hai anh em, Linh cảm động ôm anh trai thật chặt dưới màn mưa trong veo mát lạnh.",
"Khu vườn nhà Nam Linh được tưới đẫm, hoa nở rực rỡ sau mưa, Mẹ hái rau nấu canh, bữa cơm chiều thơm mùi đất mới và lòng biết ơn của cả nhà.",
"Linh viết những lời cảm ơn vào cuốn sổ nhỏ, mỗi ngày một lời, cô bé bảo sổ cảm ơn làm lòng mình nhẹ và mưa cũng thương mình hơn nữa đó anh.",
"Chiều muộn mưa tạnh, cầu vồng hiện trên thị trấn Mười Ba, trẻ con chạy ra sân chơi, ai cũng nói cảm ơn cầu vồng đẹp như trong truyện cổ tích vậy luôn.",
"Mẹ nói từ nay nhà mình mỗi bữa cơm đều nói một lời cảm ơn, cảm ơn người nấu, cảm ơn hạt gạo, cảm ơn ngày bình yên bên nhau như thế này nhé các con.",
"Ông Tư kể ngày xưa thị trấn hạn hán, người dân học cách biết ơn từng giọt nước, từ đó mưa thuận gió hòa, mùa màng tốt tươi nuôi sống bao thế hệ nơi đây.",
"Từ đó mỗi khi mây đen kéo đến, người dân thị trấn Mười Ba lại nói lời cảm ơn, mưa rơi mát lành, không còn ai than phiền về thời tiết nữa cả luôn rồi.",
"Ông Tư ghi luật giọt nước vào sổ, dặn hai cháu lòng biết ơn làm điều kỳ diệu, hãy cảm ơn mỗi ngày đừng đợi đến khi mất đi mới tiếc nuối nhé các cháu.",
"Linh đặt chậu cây nhỏ bên cửa sổ hứng mưa cảm ơn, cây xanh tốt nở hoa hồng xinh xắn, cô bé khoe cả nhà thành quả của lòng biết ơn mỗi ngày qua.",
"Hôm nay bạn muốn cảm ơn ai nhất trong cuộc đời mình vậy? Bình luận lời cảm ơn của bạn, biết đâu mưa Roloc sẽ rơi mát lành xuống chỗ bạn đó nhé!"]),
E(323,"Chiếc Bàn Chỉ Chấp Nhận Bốn Người","LUẬT: Bàn ăn chỉ chứa đúng bốn người, người thứ năm ngồi xuống bàn sẽ tự thu nhỏ lại, muốn ăn chung phải mời thêm một bàn nữa",[
"Bữa tối nhà Nam Linh có khách, người thứ năm vừa ngồi xuống chiếc bàn ăn bỗng thu nhỏ lại, bát đĩa chen chúc, cả nhà sững sờ nhìn nhau không hiểu chuyện gì.",
"Tối nay chú hàng xóm sang ăn cơm cùng gia đình, chiếc bàn gỗ quen thuộc bỗng kỳ lạ, cứ đủ bốn người thì rộng rãi, thêm người nữa là co lại chật chội vô cùng.",
"Ông Tư giải thích luật Roloc: bàn ăn chỉ chấp nhận đúng bốn người, người thứ năm ngồi xuống bàn sẽ thu nhỏ, muốn ăn chung phải kê thêm một bàn nữa bên cạnh.",
"Linh nhanh trí kê thêm chiếc bàn nhỏ bên cạnh, mời chú hàng xóm và Nam ngồi sang, hai bàn ăn bỗng rộng rãi thoải mái, bữa cơm rộn ràng tiếng cười vui vẻ.",
"Mẹ mang thêm món ăn chia đều hai bàn, ai cũng có phần ngon, bà bảo ăn chung vui là ở lòng hiếu khách chứ không phải ở chiếc bàn to hay nhỏ đâu.",
"Nam ngồi bàn nhỏ kể chuyện trường lớp cho chú hàng xóm nghe, chú cười lớn khen Nam kể chuyện hay, bữa cơm hai bàn mà ấm áp như một bàn lớn vậy luôn.",
"Ông Tư nhắc luật lần hai: chiếc bàn dạy ta đừng chen chúc giành chỗ, biết san sẻ không gian thì ai cũng có chỗ ngồi thoải mái bên nhau trong bữa cơm gia đình.",
"Hàng xóm nghe chuyện chiếc bàn bốn người, nhà nào đông khách cũng kê thêm bàn, xóm nhỏ thành thói quen ăn chung sân, bữa cơm tập thể vui như ngày hội vậy luôn.",
"Một gia đình đông con kê ba chiếc bàn nối nhau ngoài sân, trẻ con ngồi bàn nhỏ ăn uống ngoan ngoãn, người lớn ngồi bàn lớn trò chuyện rôm rả cả buổi tối hôm ấy.",
"Linh trang trí hai chiếc bàn bằng hoa tươi và khăn trải đẹp, bữa cơm nhà Nam Linh thành bữa tiệc nhỏ xinh xắn ai đi qua cũng dừng lại ngắm nhìn luôn rồi.",
"Nam nhận ra trước đây cậu hay giành chỗ ngồi đẹp nhất, hôm nay nhường chỗ cho khách cậu thấy vui hơn nhiều, bữa cơm ngon hơn khi ai cũng thoải mái bên nhau.",
"Chú hàng xóm cảm ơn gia đình hiếu khách, chú hứa tuần sau mời cả nhà sang ăn cơm, hai nhà thân thiết hơn từ bữa cơm hai chiếc bàn kỳ lạ hôm nay luôn.",
"Mẹ nói nhà chật mà lòng rộng thì khách quý vẫn vui, chiếc bàn nhỏ dạy bà bài học san sẻ không gian và yêu thương mọi người xung quanh mình mỗi ngày qua.",
"Ông Tư kể ngày xưa nhà nghèo chỉ có một chiếc bàn nhỏ, cả xóm thay phiên nhau ăn chung, tình làng nghĩa xóm bền chặt nhờ những bữa cơm san sẻ ấy mà thành.",
"Từ đó thị trấn Mười Ba có tục lệ bữa cơm sân chung cuối tuần, mỗi nhà kê một bàn góp món, cả xóm ăn chung vui vẻ như một gia đình lớn vậy luôn.",
"Linh vẽ bức tranh hai chiếc bàn đầy ắp món ăn và tiếng cười, bức tranh treo ở phòng ăn nhắc cả nhà bài học san sẻ chỗ ngồi quý giá mỗi ngày qua đi.",
"Ông Tư ghi luật chiếc bàn vào sổ, dặn hai cháu đừng chen chúc giành phần hơn, biết kê thêm bàn cho người khác thì bữa cơm nào cũng đủ đầy ấm áp hết nhé.",
"Mẹ mua thêm chiếc bàn gấp nhỏ để sẵn góc bếp, khách đến bất ngờ cũng có chỗ ngồi thoải mái, nhà Nam Linh thành nơi hiếu khách nhất xóm nhỏ này luôn rồi.",
"Nam hứa từ nay luôn nhường chỗ đẹp cho khách và người lớn tuổi, cậu thấy nhường nhịn làm bữa cơm ngon hơn và lòng mình cũng nhẹ nhõm vui vẻ hơn nhiều.",
"Bữa cơm đông người nhất nhà bạn có bao nhiêu người vậy? Bình luận kể lại, biết đâu kê thêm bàn là niềm vui cũng nhân lên gấp bội đó bạn ơi nhé!"]),
E(324,"Những Hạt Giống Không Chịu Nằm Yên","LUẬT: Hạt giống chỉ nằm yên trong đất khi người gieo nói một điều ước tốt cho người khác, gieo vì ích kỷ hạt sẽ nhảy ra khỏi đất",[
"Linh gieo hạt hoa xuống luống đất, hạt giống nhảy tung ra khỏi đất lăn khắp sân, Nam nhặt mãi không xuể, Mẹ đứng nhìn sững sờ trước cảnh tượng kỳ lạ ấy.",
"Sáng nay hai anh em phụ Mẹ gieo hạt rau trong vườn, nhưng hạt nào gieo xuống cũng tự nhảy ra, đất vườn như không chịu nhận bất cứ hạt giống nào nữa cả.",
"Ông Tư giải thích luật Roloc: hạt giống chỉ nằm yên khi người gieo nói điều ước tốt cho người khác, gieo vì ích kỷ hạt sẽ nhảy ra khỏi đất ngay lập tức.",
"Linh gieo hạt hoa và ước Mẹ luôn khỏe mạnh, hạt nằm yên trong đất ẩm, cô bé reo lên gọi anh trai làm theo cách của mình thật nhanh lên nào anh ơi.",
"Nam gieo hạt rau ước Ông Tư sống lâu trăm tuổi, hạt nằm yên ngoan ngoãn, cậu mỉm cười gieo tiếp từng hạt kèm điều ước tốt cho mọi người trong nhà mình.",
"Mẹ gieo hạt đậu ước hai con học hành giỏi giang, hạt nằm yên thành hàng thẳng đẹp, bà phủ đất tưới nước, khu vườn rộn ràng những điều ước tốt lành hôm nay.",
"Ông Tư nhắc luật lần hai: gieo hạt cũng như gieo lòng tốt, ước điều tốt cho người khác thì hạt mới nảy mầm, ích kỷ chỉ gieo xuống sự khô cằn mà thôi các cháu.",
"Hàng xóm nghe chuyện hạt giống điều ước, ai gieo hạt cũng nói lời chúc tốt cho người khác, khu vườn cả xóm xanh tốt lạ thường sau mấy ngày mưa mát lành luôn.",
"Một cậu bé gieo hạt hướng dương ước bà ngoại hết đau lưng, hạt nằm yên rồi nảy mầm nhanh chóng, bà cụ cảm động ôm cháu vào lòng thật chặt luôn rồi đấy.",
"Một cô bé gieo hạt cà chua ước bạn thân thi đậu, cây cà chua lớn nhanh sai quả, hai bạn chia nhau những quả cà chua đỏ mọng ngọt lành đầu mùa luôn.",
"Nam gieo hạt cây bóng mát ước người qua đường có chỗ nghỉ chân, hạt nằm yên, cậu tưới nước mỗi ngày mong cây lớn che mát cho mọi người trong xóm nhỏ này.",
"Linh lập sổ điều ước gieo hạt, mỗi hạt một điều ước tốt, cô bé bảo vườn nhà mình giờ là vườn điều ước đẹp nhất thị trấn Mười Ba này luôn rồi đó.",
"Mấy tuần sau vườn nhà Nam Linh xanh tốt rực rỡ, hoa nở rau tốt, Mẹ hái rau chia cho hàng xóm, điều ước tốt lành lan tỏa khắp xóm nhỏ yên bình này.",
"Mẹ nói gieo điều tốt cho người khác cũng là gieo hạnh phúc cho chính mình, khu vườn điều ước dạy cả nhà bài học sống vì mọi người xung quanh mỗi ngày qua.",
"Ông Tư kể ngày xưa người dân thị trấn gieo hạt kèm lời chúc, mùa màng bội thu, ai cũng no đủ, tục lệ đẹp ấy nay được hai cháu làm sống lại rồi đấy.",
"Từ đó thị trấn Mười Ba ai gieo hạt cũng nói điều ước tốt, những khu vườn điều ước xanh khắp thị trấn, trẻ con học sống tốt bụng từ những hạt giống nhỏ bé.",
"Ông Tư ghi luật hạt giống vào sổ, dặn hai cháu gieo lòng tốt mỗi ngày, điều ước cho người khác sẽ nảy mầm thành hạnh phúc cho chính các cháu sau này nhé.",
"Linh tặng hạt giống điều ước cho bạn bè ở trường, các bạn gieo hạt ước điều tốt cho nhau, sân trường thành vườn hoa rực rỡ sắc màu đẹp đẽ vô cùng luôn rồi.",
"Nam chăm cây bóng mát lớn dần bên đường, người qua đường dừng nghỉ dưới tán cây nhỏ, cậu vui vì điều ước tốt của mình thành hiện thực từng ngày một rồi.",
"Bạn muốn gieo hạt giống kèm điều ước tốt nào cho ai vậy? Bình luận điều ước của bạn, biết đâu hạt giống Roloc sẽ nảy mầm thật nhanh đó nhé bạn ơi!"]),
E(325,"Chiếc Túi Không Chứa Được Bí Mật","LUẬT: Túi xách tự mở tung khi chủ nhân giấu bí mật xấu, chỉ khi nói thật với người thân túi mới đóng lại yên ổn như cũ",[
"Túi xách của Nam tự mở tung giữa sân trường, đồ đạc rơi tung tóe, Linh chạy đến nhặt giúp anh trai, hai anh em sững sờ nhìn chiếc túi kỳ lạ này luôn.",
"Chiều nay túi của Nam cứ tự mở khóa dù cậu đóng chặt thế nào, sách vở bút thước rơi khắp nơi, cậu xấu hổ nhặt mãi trước ánh mắt bạn bè xung quanh mình.",
"Ông Tư giải thích luật Roloc: túi tự mở tung khi chủ nhân giấu bí mật xấu, chỉ khi nói thật với người thân túi mới đóng lại yên ổn như cũ được thôi cháu.",
"Nam giật mình nhớ mình giấu chuyện làm mất tiền quỹ lớp trong túi, cậu run run thú nhận với Linh, chiếc túi bỗng đóng khóa lại yên ổn lạ thường ngay lập tức luôn.",
"Linh nắm tay anh trai bảo nói thật với Mẹ và cô giáo sẽ nhẹ lòng hơn, hai anh em cùng về nhà kể hết mọi chuyện cho Mẹ nghe thật lòng mình luôn rồi.",
"Mẹ không mắng Nam, bà cùng con đến trường xin lỗi cô giáo và bù lại tiền quỹ, cô giáo tha thứ vì Nam dám nói thật và sửa sai kịp thời hôm nay.",
"Ông Tư nhắc luật lần hai: bí mật xấu nặng như đá trong túi, càng giấu càng nặng, nói thật ra lòng nhẹ tênh, túi cũng nhẹ mà đường đi cũng sáng rõ hơn nhiều.",
"Hàng xóm nghe chuyện chiếc túi bí mật, ai túi tự mở đều thú nhận điều mình giấu, xóm nhỏ hôm ấy đầy những lời nói thật và sự tha thứ ấm áp tình người.",
"Một cô bé thú nhận giấu điểm kém với mẹ, túi của cô đóng lại yên ổn, mẹ ôm con bảo điểm kém còn cố được, giấu giếm mới làm mẹ buồn lòng nhất con nhé.",
"Một cậu bé thú nhận làm vỡ cửa kính nhà hàng xóm, túi đeo của cậu hết tự mở, bác hàng xóm tha thứ và khen cậu bé dám nhận lỗi thật thà ngoan ngoãn.",
"Nam hứa từ nay có chuyện gì cũng nói thật với gia đình, cậu thấy lòng nhẹ nhõm, chiếc túi trên vai cũng nhẹ tênh như chưa từng chứa bí mật nào nữa cả.",
"Linh làm chiếc túi vải nhỏ thêu chữ nói thật tặng anh trai, Nam đeo túi mới đi học, ai hỏi cậu cũng kể câu chuyện chiếc túi bí mật kỳ lạ hôm ấy luôn.",
"Mẹ nói nhà mình không có bí mật xấu giấu nhau, chuyện gì cũng kể nhau nghe, gia đình là nơi an toàn nhất để nói thật mọi điều trong lòng mình con nhé các con.",
"Ông Tư kể ngày xưa có người giấu bí mật cả đời, túi của ông ta không bao giờ đóng được, đến khi nói thật ở tuổi già mới nhẹ lòng ra đi thanh thản được.",
"Từ đó thị trấn Mười Ba ai cũng tập nói thật với người thân, những chiếc túi yên ổn khắp thị trấn, trẻ con học trung thực từ câu chuyện chiếc túi kỳ lạ này luôn.",
"Ông Tư ghi luật chiếc túi vào sổ, dặn hai cháu đừng giấu bí mật xấu trong lòng, nói thật sớm lòng nhẹ, người thương cũng dễ tha thứ cho các cháu hơn nhiều nhé.",
"Nam học cách ghi nhật ký những điều muốn nói thật, mỗi tối cậu kể Mẹ nghe chuyện trong ngày, tình cảm gia đình gắn bó hơn trước rất nhiều lần luôn rồi đấy nhé.",
"Linh kể chuyện chiếc túi cho bạn bè ở trường, các bạn học bài học trung thực, lớp học của Linh đoàn kết và tin tưởng nhau hơn trước rất nhiều lần luôn rồi.",
"Hàng xóm mang túi đến nhà Nam Linh thử, ai nói thật túi đều đóng yên, tiếng cười và lời thú nhận vang khắp xóm nhỏ yên bình của thị trấn Mười Ba này.",
"Bí mật nào bạn muốn nói thật với người thân hôm nay vậy? Bình luận chia sẻ, biết đâu nói ra lòng sẽ nhẹ như chiếc túi Roloc đóng yên đó nhé bạn!"]),
E(326,"Những Tấm Bản Đồ Không Chỉ Đường","LUẬT: Bản đồ chỉ hiện đường đi khi người cầm bản đồ biết mình muốn đến đâu và vì điều tốt, lạc hướng trong lòng bản đồ sẽ trắng xóa",[
"Nam mở tấm bản đồ đi tìm kho báu trong rừng, bản đồ trắng xóa không một nét vẽ, Linh lật qua lật lại cũng vậy, hai anh em sững sờ giữa bìa rừng chiều.",
"Chiều nay hai anh em mang bản đồ cũ của Ông Tư vào rừng chơi, nhưng bản đồ không chỉ đường chút nào, mọi con đường đều biến mất khỏi mặt giấy vàng úa cũ kỹ.",
"Ông Tư giải thích luật Roloc: bản đồ chỉ hiện đường khi người cầm biết mình muốn đến đâu và vì điều tốt, lạc hướng trong lòng bản đồ sẽ trắng xóa ngay lập tức.",
"Linh nói rõ mình muốn đến thác nước để vẽ tranh tặng Mẹ, bản đồ hiện con đường mòn xanh mát, cô bé reo lên gọi anh trai đi theo mình nhanh lên nào.",
"Nam nói mình muốn đến cây cổ thụ để nhặt hạt giống trồng cây bóng mát, bản đồ hiện thêm lối rẽ, hai anh em vững tin bước vào rừng chiều mát lành hôm nay.",
"Mẹ ở nhà lo lắng nhưng Ông Tư trấn an, hai cháu biết rõ mình muốn đi đâu vì điều tốt, bản đồ Roloc sẽ dẫn các cháu đi và về an toàn thôi mà.",
"Ông Tư nhắc luật lần hai: người không biết mình muốn gì thì bản đồ tốt mấy cũng vô ích, rõ mục đích và lòng tốt thì đường nào cũng mở ra trước mắt mình hết.",
"Hai anh em đến thác nước đẹp như tranh, Linh vẽ bức tranh tặng Mẹ, Nam nhặt hạt giống cây cổ thụ, cả hai hoàn thành mục đích tốt đẹp của chuyến đi hôm nay luôn.",
"Trên đường về bản đồ hiện lối tắt về nhà, hai anh em về đến cổng khi trời vừa tối, Mẹ ôm hai con mừng rỡ, bức tranh thác nước đẹp rực rỡ vô cùng luôn.",
"Hàng xóm nghe chuyện bản đồ kỳ lạ, ai cầm bản đồ cũng phải nói rõ mục đích tốt, người đi rừng không còn lạc đường nữa, thị trấn an toàn hơn trước nhiều lắm rồi.",
"Một cậu bé cầm bản đồ tìm nhà bạn học nhóm, nói rõ mục đích, bản đồ hiện đường ngắn nhất, cậu đến đúng giờ học bài cùng bạn vui vẻ cả buổi chiều hôm ấy.",
"Một cô bé cầm bản đồ tìm hiệu thuốc mua thuốc cho bà, bản đồ hiện đường rõ ràng, cô bé mua thuốc về kịp lúc, bà uống thuốc khỏe lại cảm ơn cháu ngoan.",
"Nam nhận ra trước đây cậu học mà không biết mình muốn gì, từ nay cậu đặt mục tiêu rõ ràng, việc học có hướng đi nên tiến bộ nhanh hơn trước rất nhiều lần.",
"Linh vẽ bản đồ ước mơ của mình treo trên tường, mỗi con đường là một mục tiêu tốt đẹp, cô bé nhìn bản đồ mỗi sáng để nhớ hướng đi của mình luôn rồi.",
"Mẹ nói sống có mục đích tốt đẹp như cầm bản đồ rõ đường, đi chậm cũng đến nơi, đi nhanh mà lạc hướng chỉ tốn sức vô ích mà thôi các con yêu nhé.",
"Ông Tư kể tấm bản đồ này theo ông đi khắp nơi thời trẻ, nó chỉ hiện đường khi ông đi vì điều tốt, nhờ vậy ông giúp được bao người trong đời mình rồi.",
"Từ đó trẻ con thị trấn Mười Ba ai cũng vẽ bản đồ ước mơ, những tấm bản đồ đầy màu sắc treo khắp phòng học, nhắc các em sống có mục đích tốt đẹp mỗi ngày.",
"Ông Tư ghi luật bản đồ vào sổ, dặn hai cháu biết mình muốn đến đâu và vì điều tốt, con đường sẽ tự hiện ra dưới chân các cháu từng bước một nhé.",
"Nam đặt mục tiêu học giỏi toán để dạy lại cho bạn yếu hơn, bản đồ học tập của cậu rõ ràng từng chặng, cậu tiến bộ làm cả nhà tự hào vô cùng luôn rồi.",
"Mục đích tốt đẹp nào bạn đang hướng đến trong năm nay vậy? Bình luận chia sẻ, biết đâu bản đồ Roloc sẽ hiện đường cho bạn đi thật rõ ràng đó nhé bạn!"]),
E(327,"Những Bông Hoa Không Thể Đứng Một Mình","LUẬT: Hoa chỉ đứng thẳng khi có hoa khác bên cạnh, trồng một mình hoa sẽ gục xuống, trồng thành cụm hoa nở rực rỡ bền lâu",[
"Linh trồng một bông hoa hồng duy nhất giữa chậu, hoa gục xuống héo rũ dù tưới đủ nước, Nam và Mẹ sững sờ nhìn bông hoa kỳ lạ trong sân nhà mình luôn.",
"Sáng nay Linh chăm chậu hoa hồng quý một mình một chậu, hoa cứ gục xuống không đứng thẳng được, lá xanh mà thân mềm oặt như thiếu sức sống trầm trọng vậy luôn rồi.",
"Ông Tư giải thích luật Roloc: hoa chỉ đứng thẳng khi có hoa khác bên cạnh, trồng một mình hoa sẽ gục xuống, trồng thành cụm hoa nở rực rỡ bền lâu hơn nhiều cháu nhé.",
"Linh trồng thêm mấy bông hoa nhỏ quanh bông hồng, hoa hồng từ từ đứng thẳng lại, nở rực rỡ giữa cụm hoa đủ màu sắc đẹp đẽ trong nắng sớm mai trong lành này.",
"Nam trồng thêm hoa cúc hoa mười giờ quanh chậu, cả cụm hoa đua nhau nở, khu sân nhỏ bừng sáng sắc màu, Mẹ khen hai con khéo tay chăm hoa giỏi giang quá.",
"Mẹ nói hoa cũng như người, đứng một mình thì yếu, có bạn bè bên cạnh thì mạnh mẽ, bài học nhỏ mà sâu sắc từ chậu hoa của Linh hôm nay đấy các con.",
"Ông Tư nhắc luật lần hai: con người không ai sống một mình mà vui được, có gia đình bạn bè bên cạnh, cuộc đời mới nở rực rỡ như cụm hoa đẹp này vậy cháu.",
"Hàng xóm nghe chuyện bông hoa không đứng một mình, ai cũng trồng hoa thành cụm, những chậu hoa rực rỡ khắp xóm nhỏ, ong bướm bay về rộn ràng cả buổi sáng hôm ấy.",
"Một bà cụ sống một mình được hàng xóm rủ sang ăn cơm mỗi ngày, bà vui vẻ khỏe mạnh hơn, như bông hoa có bạn bên cạnh đứng thẳng rực rỡ trở lại vậy luôn.",
"Một cậu bé hay chơi một mình được bạn bè rủ vào đội bóng, cậu cười nhiều hơn học tốt hơn, cả đội đoàn kết thắng trận giao hữu đầu tiên của xóm nhỏ này.",
"Nam nhận ra trước đây cậu hay tự làm mọi việc một mình, từ nay cậu rủ Linh và bạn bè cùng làm, việc gì cũng vui và thành công hơn trước rất nhiều lần.",
"Linh tặng chậu hoa cụm cho cô giáo, cô đặt ở cửa lớp, học sinh ai cũng ngắm hoa và học bài học đoàn kết từ những bông hoa đứng cạnh nhau đẹp đẽ này.",
"Chiều xuống cả nhà ngồi sân ngắm cụm hoa nở, Ông Tư kể chuyện xưa, tiếng cười vang khắp sân nhỏ, bông hoa hồng đứng thẳng kiêu hãnh giữa bạn bè của nó luôn.",
"Mẹ nấu chè đãi hàng xóm ngắm hoa, mọi người quây quần như cụm hoa đẹp, tình làng nghĩa xóm gắn bó hơn từ câu chuyện bông hoa không đứng một mình hôm nay luôn rồi.",
"Từ đó thị trấn Mười Ba ai cũng trồng hoa thành cụm và sống gắn bó với nhau, những vườn hoa rực rỡ khắp thị trấn nhắc mọi người bài học đoàn kết quý giá này.",
"Ông Tư ghi luật bông hoa vào sổ, dặn hai cháu đừng sống cô độc một mình, có gia đình bạn bè bên cạnh các cháu mới nở rực rỡ như hoa đẹp được nhé.",
"Linh vẽ bức tranh cụm hoa đủ màu tặng Mẹ, bức tranh treo phòng khách, ai đến nhà cũng hỏi chuyện bông hoa không thể đứng một mình kỳ lạ của gia đình này luôn.",
"Nam lập đội học nhóm với bạn bè, cả đội cùng tiến bộ, cậu hiểu sức mạnh của cụm hoa là ở chỗ đứng cạnh nhau nâng đỡ nhau mỗi ngày trong cuộc sống này.",
"Hàng xóm mang hoa đến trồng chung vườn nhà Nam Linh, khu vườn thành vườn hoa chung của cả xóm, mọi người chăm hoa quây quần vui vẻ mỗi cuối tuần luôn rồi đấy.",
"Ai là người luôn đứng bên cạnh nâng đỡ bạn trong cuộc sống vậy? Bình luận cảm ơn người ấy, biết đâu hoa Roloc sẽ nở rực rỡ quanh bạn đó nhé bạn ơi!"]),
E(328,"Căn Phòng Không Chứa Được Bụi","LUẬT: Phòng chỉ sạch bụi khi chủ nhân dọn dẹp bằng niềm vui, dọn vì bị ép bụi sẽ bay trở lại gấp đôi, vui vẻ dọn phòng sạch thơm lâu",[
"Nam bị Mẹ ép dọn phòng, cậu quét qua loa cho xong, bụi bay mù mịt rồi lắng xuống dày hơn trước, Linh đứng cửa ho sặc sụa nhìn anh trai dọn phòng kỳ lạ.",
"Sáng chủ nhật nhà Nam Linh tổng vệ sinh, phòng của Nam càng quét càng bụi, quét xong một lúc bụi lại phủ kín bàn học như chưa từng dọn dẹp chút nào cả luôn.",
"Ông Tư giải thích luật Roloc: phòng chỉ sạch bụi khi chủ nhân dọn bằng niềm vui, dọn vì bị ép bụi bay trở lại gấp đôi, vui vẻ dọn phòng sạch thơm lâu hơn nhiều.",
"Linh bật nhạc vui vẻ dọn phòng mình, vừa dọn vừa hát, phòng cô bé sạch bóng thơm mát, bụi biến mất hẳn không quay trở lại nữa làm cả nhà ngạc nhiên vô cùng.",
"Nam thử bật nhạc yêu thích, vừa dọn vừa nhảy theo điệu nhạc, phòng cậu sạch dần, bàn học gọn gàng, cậu ngạc nhiên thấy dọn phòng cũng vui như chơi vậy luôn rồi.",
"Mẹ dọn bếp bằng niềm vui nấu ăn cho gia đình, căn bếp sạch bóng thơm mùi chanh, bà cười bảo dọn dẹp vui vẻ thì nhà cửa cũng vui theo mình đấy các con.",
"Ông Tư nhắc luật lần hai: việc gì làm bằng niềm vui cũng nhẹ nhàng thành công, làm vì bị ép thì nặng nề gấp đôi, thái độ quyết định kết quả mọi việc trong đời.",
"Hàng xóm nghe chuyện căn phòng bụi, nhà nào cũng bật nhạc dọn nhà cuối tuần, xóm nhỏ rộn ràng tiếng nhạc và tiếng cười, nhà cửa sạch đẹp thơm mát khắp nơi luôn rồi.",
"Một cậu bé ghét rửa bát, bật nhạc vừa rửa vừa hát, bát đĩa sạch bóng, mẹ cậu khen con trai chăm chỉ, cậu từ đó thích phụ mẹ việc nhà mỗi ngày luôn rồi.",
"Một cô bé dọn góc học tập vui vẻ trang trí đẹp đẽ, từ đó cô bé thích ngồi học hơn, điểm số tiến bộ rõ rệt làm cả nhà vui mừng tự hào vô cùng.",
"Nam trang trí phòng mình sau khi dọn sạch, treo tranh Linh vẽ và lịch học tập, căn phòng thành nơi cậu yêu thích nhất nhà, học bài tập trung hơn trước nhiều lắm.",
"Linh làm bảng phân công việc nhà vui vẻ cho cả nhà, ai cũng có việc vừa sức, nhà cửa sạch đẹp mà không ai cảm thấy bị ép buộc chút nào nữa cả luôn rồi.",
"Chiều xuống cả nhà ngồi phòng khách sạch thơm uống trà, Mẹ khen hai con dọn nhà giỏi, Ông Tư kể chuyện xưa, không khí gia đình ấm áp dễ chịu vô cùng luôn rồi.",
"Mẹ nói nhà sạch thì lòng cũng sáng, dọn nhà bằng niềm vui là dọn cả những mệt mỏi trong lòng, gia đình mình từ nay cuối tuần cùng dọn nhà vui vẻ nhé các con.",
"Ông Tư kể ngày xưa bà ngoại dọn nhà luôn hát nhỏ, nhà cửa sạch thơm, con cháu về nhà ai cũng thấy ấm áp, bí quyết là niềm vui trong từng việc nhỏ mỗi ngày.",
"Từ đó thị trấn Mười Ba có ngày hội dọn nhà vui vẻ cuối tháng, cả xóm bật nhạc dọn dẹp, đường phố sạch đẹp, trẻ con thi nhau dọn phòng mình gọn gàng nhất xóm.",
"Ông Tư ghi luật căn phòng vào sổ, dặn hai cháu làm việc gì cũng bằng niềm vui, bị ép thì tìm cách biến nó thành trò vui, kết quả sẽ khác hẳn đấy nhé các cháu.",
"Nam hứa từ nay tự giác dọn phòng mỗi cuối tuần không đợi Mẹ nhắc, cậu bật nhạc dọn dẹp vui vẻ, phòng sạch thơm làm cậu tự hào về chính mình rất nhiều luôn.",
"Linh tặng anh trai chiếc khăn lau thêu chữ vui vẻ, Nam dùng khăn lau bàn học mỗi ngày, góc học tập sạch đẹp nhắc cậu bài học niềm vui trong việc nhỏ này luôn.",
"Việc nhà nào bạn ghét nhất mà muốn biến thành niềm vui vậy? Bình luận chia sẻ, biết đâu bật nhạc lên là bụi Roloc bay đi hết đó nhé bạn thân mến ơi!"]),
E(329,"Những Chiếc Cốc Không Thể Đứng Cạnh Nhau","LUẬT: Cốc chỉ đứng cạnh nhau khi người xếp cốc nói lời hòa nhã, người còn cáu gắt cốc sẽ tự trượt ra xa vỡ tan tành",[
"Mẹ đang cáu vì Nam làm đổ nước, bà xếp cốc lên kệ, cốc trượt ra xa rơi vỡ tan tành, Linh và Nam sững sờ nhìn mảnh vỡ trên sàn bếp nhà mình.",
"Sáng nay căn bếp nhà Nam Linh kỳ lạ, cốc xếp cạnh nhau cứ tự trượt ra xa, mấy chiếc cốc vỡ liên tiếp, không ai dám chạm vào kệ cốc nữa cả luôn rồi.",
"Ông Tư giải thích luật Roloc: cốc chỉ đứng cạnh nhau khi người xếp nói lời hòa nhã, người còn cáu gắt cốc sẽ trượt ra xa vỡ tan, hãy bình tĩnh lại trước đã.",
"Mẹ hít thở sâu mỉm cười nói lời hòa nhã với hai con, bà xếp cốc lại, cốc đứng yên cạnh nhau ngay ngắn đẹp đẽ trên kệ bếp sạch bóng thơm mát luôn rồi đấy.",
"Nam xin lỗi Mẹ vì làm đổ nước, cậu phụ Mẹ xếp cốc bằng lời nói nhẹ nhàng, cốc đứng yên không trượt nữa, căn bếp yên bình trở lại như mọi ngày thường vậy.",
"Linh xếp cốc của mình nói lời cảm ơn chiếc cốc đựng nước mát, cốc đứng vững cạnh nhau, cô bé cười bảo nói hòa nhã thì đồ vật cũng ngoan ngoãn nghe lời mình luôn.",
"Ông Tư nhắc luật lần hai: lời nói cáu gắt làm mọi thứ đổ vỡ, lời hòa nhã giữ mọi thứ yên ổn cạnh nhau, miệng nói nhẹ nhàng thì nhà cửa cũng yên ấm theo mình.",
"Hàng xóm nghe chuyện chiếc cốc hòa nhã, ai cũng tập nói nhẹ nhàng trong nhà, xóm nhỏ bớt tiếng cãi vã, bữa cơm nhà nào cũng ấm áp tiếng cười vui vẻ hơn trước.",
"Một ông bố hay cáu gắt học nói lời hòa nhã với con, cốc nhà ông đứng yên, con cái gần gũi bố hơn, gia đình hạnh phúc hơn trước rất nhiều lần luôn rồi đấy.",
"Một cô bé hay cãi bạn học nói lời nhẹ nhàng, bạn bè yêu quý cô hơn, lớp học đoàn kết, cô giáo khen cô bé thay đổi tốt đẹp nhất lớp mình luôn rồi nhé.",
"Nam nhận ra lời cáu gắt của mình làm Linh buồn nhiều lần, cậu học nói nhẹ nhàng với em gái, hai anh em thân thiết hơn, nhà cửa yên ấm tiếng cười mỗi ngày qua.",
"Linh viết những câu nói hòa nhã dán trong bếp, cả nhà đọc mỗi sáng, căn bếp thành nơi ấm áp nhất nhà, cốc chén đứng yên ngay ngắn đẹp đẽ vô cùng luôn rồi.",
"Chiều xuống cả nhà uống trà bằng những chiếc cốc đứng cạnh nhau yên ổn, Ông Tư kể chuyện xưa, lời nói hòa nhã vang khắp căn nhà nhỏ ấm áp của gia đình này.",
"Mẹ nói miệng nói lời hòa nhã thì lòng cũng dịu lại, gia đình yên ấm bắt đầu từ cách nói chuyện với nhau mỗi ngày, đừng để cáu gắt làm vỡ tình thân nhé các con.",
"Ông Tư kể ngày xưa bà ngoại nói chuyện luôn nhẹ nhàng, nhà cửa yên ấm, con cháu quây quần, bí quyết giữ gia đình hạnh phúc nằm ở lời nói hòa nhã mỗi ngày đấy cháu.",
"Từ đó thị trấn Mười Ba ai cũng tập nói lời hòa nhã, những kệ cốc ngay ngắn khắp thị trấn nhắc mọi người bài học nói nhẹ nhàng giữ yên ấm gia đình mình mỗi ngày.",
"Ông Tư ghi luật chiếc cốc vào sổ, dặn hai cháu cáu gắt thì im lặng hít thở trước, nói lời hòa nhã sau, đừng để lời nóng giận làm vỡ những điều quý giá nhé.",
"Nam hứa từ nay nói chuyện nhẹ nhàng với Linh và Mẹ, cậu thấy nhà mình vui hơn hẳn, chiếc cốc trên kệ cũng đứng yên như mỉm cười với cậu vậy luôn rồi đấy.",
"Linh tặng Mẹ chiếc cốc mới vẽ hoa, Mẹ đặt cốc cạnh những chiếc khác nói lời cảm ơn con gái, cốc đứng yên đẹp đẽ giữa kệ bếp ấm áp của gia đình mình.",
"Lời hòa nhã nào bạn muốn nói với người thân hôm nay vậy? Bình luận lời nói ấy, biết đâu cốc Roloc sẽ đứng yên cạnh nhau thật đẹp đó nhé bạn thân mến ơi!"]),
E(330,"Chiếc Cổng Chỉ Mở Cho Người Biết Nhường Đường","LUẬT: Cổng trường chỉ mở cho người biết nhường đường cho người khác trước, chen lấn xô đẩy cổng sẽ khóa chặt không ai qua được",[
"Sáng nay cổng trường đông nghịt học sinh chen lấn, chiếc cổng bỗng khóa chặt không ai qua được, Nam và Linh đứng giữa đám đông sững sờ nhìn cổng trường kỳ lạ này.",
"Giờ vào học học sinh ùa đến cổng trường, ai cũng chen lên trước, cổng sắt từ từ khép lại khóa chặt, tiếng chuông vào lớp vang lên làm mọi người hoảng hốt vô cùng.",
"Ông Tư đứng gần cổng giải thích luật Roloc: cổng chỉ mở cho người biết nhường đường cho người khác trước, chen lấn xô đẩy cổng sẽ khóa chặt không ai qua được đâu các cháu.",
"Linh nhường đường cho em bé lớp một đi trước, cổng mở ra một khe nhỏ, em bé qua cổng an toàn, mọi người ngạc nhiên nhìn Linh rồi bắt đầu nhường nhau lần lượt.",
"Nam nhường đường cho bạn chống nạng đi trước, cổng mở rộng thêm, bạn cảm ơn Nam rối rít, dòng học sinh bắt đầu xếp hàng ngay ngắn nhường nhau qua cổng trường vui vẻ luôn.",
"Mẹ đưa hai con đi học thấy cảnh nhường đường đẹp đẽ, bà mỉm cười khen học sinh thị trấn Mười Ba ngoan ngoãn, cổng trường mở toang đón mọi người vào lớp học mới.",
"Ông Tư nhắc luật lần hai: nhường đường không làm mình chậm lại, chen lấn mới làm tất cả cùng chậm, biết nhường nhau thì ai cũng đến nơi nhanh chóng an toàn hơn nhiều.",
"Hàng xóm nghe chuyện chiếc cổng nhường đường, người đi chợ cũng nhường nhau ở ngõ hẹp, xóm nhỏ văn minh lịch sự, không còn cảnh chen lấn cãi vã như trước nữa cả luôn.",
"Một cậu bé hay chen lấn học nhường đường cho bà cụ qua cổng chợ, bà cụ cảm ơn khen cháu ngoan, cậu bé vui cả ngày vì làm được việc tốt đẹp hôm nay luôn.",
"Một cô bé nhường chỗ xếp hàng cho bạn đến muộn sắp trễ học, bạn cảm động cảm ơn, hai bạn thân thiết hơn, lớp học đoàn kết yêu thương nhau hơn trước rất nhiều.",
"Nam nhận ra nhường nhịn không thiệt thòi gì, cậu đến lớp đúng giờ như mọi người mà lòng vui hơn, bạn bè quý mến cậu hơn từ ngày biết nhường đường cho người khác.",
"Linh vẽ bức tranh học sinh nhường nhau qua cổng trường tặng thầy hiệu trưởng, bức tranh treo ở sảnh trường nhắc mọi người bài học nhường nhịn quý giá mỗi ngày đến trường luôn rồi.",
"Chiều tan học cổng trường mở toang, học sinh xếp hàng nhường nhau ra về ngay ngắn, phụ huynh đứng ngoài khen ngợi, thị trấn Mười Ba tự hào về thế hệ trẻ ngoan ngoãn này.",
"Mẹ nói nhường đường là nhường niềm vui cho người khác, mình cũng vui lây, gia đình mình từ nay đi đâu cũng nhường nhịn lịch sự với mọi người xung quanh nhé các con yêu.",
"Ông Tư kể ngày xưa cổng làng cũng chỉ mở cho người biết nhường, nhờ vậy làng xóm hòa thuận bao đời, tục lệ đẹp ấy nay sống lại ở cổng trường của các cháu rồi.",
"Từ đó thị trấn Mười Ba nổi tiếng văn minh nhường nhịn, khách phương xa đến đều khen người dân lịch sự, trẻ con học bài học nhường đường từ chiếc cổng kỳ lạ hôm ấy luôn.",
"Ông Tư ghi luật chiếc cổng vào sổ, dặn hai cháu nhường một bước lòng rộng thêm một bước, chen lấn chỉ làm đường hẹp lại và tình người cũng hẹp theo mà thôi nhé.",
"Nam và Linh hứa từ nay luôn nhường đường cho người già trẻ nhỏ và người cần giúp đỡ, hai anh em ngoắc tay nhau trước cổng trường trong nắng sớm mai trong lành này.",
"Hàng xóm dựng tấm biển trước cổng trường ghi nhường đường là văn minh, học sinh đọc biển mỗi sáng, bài học nhường nhịn thấm vào lòng từng em nhỏ của thị trấn này luôn.",
"Bạn có sẵn sàng nhường đường cho người khác hôm nay không vậy? Bình luận chia sẻ lần nhường nhịn đáng nhớ nhất, biết đâu cổng Roloc sẽ mở toang cho bạn đó nhé!"]),
]
PADFIX={i:0.2 for i in range(321,331)}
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
