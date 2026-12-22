#!/usr/bin/env python3
# Convert 191-200 Roloc (ChatGPT scripts, titles/rules from parent handoff)
import json, os, re, unicodedata
ROOT=os.path.dirname(os.path.abspath(__file__))
POS=[(-1.5,-1.7,0.3),(0.0,-2.0,0.0),(1.5,-1.9,-0.3),(0.0,-3.8,0.0)]
WHO={'N':'nam','L':'linh','M':'me','O':'ongTu'}
ALL=['nam','linh','me','ongTu']
FILL=[
"Cả nhà nhìn nhau, không ai dám thở mạnh trong giây phút ấy.",
"Ở Mười Ba, không có gì miễn phí, và cái giá luôn đến sau.",
"Không khí trong phòng nặng trĩu, như thể căn nhà đang lắng nghe.",
"Nam và Linh liếc nhau, vừa sợ hãi vừa không thể rời mắt.",
"Tiếng tích tắc vang lên đều đều, nghe rõ đến rợn người luôn.",
]
def slugify(s):
 s=unicodedata.normalize('NFD',s.lower().replace('đ','d'))
 s=''.join(c for c in s if unicodedata.category(c)!='Mn')
 return re.sub(r'[^a-z0-9]+','-',s).strip('-')
def exprs(idx,n):
 if idx==1: base=['shock','scared','shock','scared']
 elif idx==3: base=['scared','shock','neutral','smug']
 elif idx in (17,): base=['shock','grin','scared','smug']
 elif idx==18: base=['grin','laugh','smile','smile']
 elif idx>=19: base=['smile','grin','smile','smug']
 elif idx%3==0: base=['scared','neutral','neutral','smug']
 else: base=['neutral','scared','smile','neutral']
 return base[:n]

EPS=[
(201,"Cửa Chỉ Mở Khi Nói Thật","LUẬT: Mọi cánh cửa chỉ mở khi người đứng trước nói một sự thật đau lòng về chính mình",[
("house_front","NLMO","Nam đứng ngoài cửa, đôi chân hóa thành hai chiếc chìa khóa lạnh ngắt, Linh mắc kẹt bên trong, Mẹ và Ông Tư không nhận ra cậu."),
("house_front","NLMO","Nam gõ cửa liên tục nhưng tay xuyên qua cánh cửa, Linh hoảng sợ lùi lại, Mẹ che miệng, Ông Tư thấy ổ khóa tự xoay."),
("house_front","NLMO","Ông Tư nói luật mới của Roloc: mọi cánh cửa chỉ mở khi người đứng trước nói đúng một sự thật đau lòng về chính mình."),
("house_front","NL","Nam nói mình không sợ, ổ khóa lập tức mọc thêm một vòng sắt, Linh nhận ra câu nói vừa rồi hoàn toàn không phải sự thật."),
("living_room","LMO","Bên trong nhà, Linh thử mở cửa sổ nhưng mọi lối ra đều thành cửa gỗ, Mẹ ôm chặt áo Nam, Ông Tư bảo mọi người bình tĩnh."),
("house_front","NO","Ông Tư nói mình từng sợ mất gia đình hơn sợ chết, cánh cửa hé mở một khe nhỏ, nhưng Nam vẫn chưa bước qua được."),
("house_front","NLM","Mẹ thú nhận bà luôn giấu Nam chuyện căn nhà từng thuộc về người lạ, ổ khóa rung mạnh, Linh thấy ánh sáng lọt qua khe cửa."),
("living_room","LM","Linh nói cô từng ước được sống một mình, cửa phòng ngủ bật mở, phía sau chỉ có hành lang dài tối đen không thấy điểm cuối."),
("house_front","NLMO","Nam cố bước qua khe cửa nhưng đôi chân chìa khóa bị hút chặt xuống đất, Linh kéo tay cậu, Mẹ và Ông Tư giữ vai Linh."),
("house_front","NO","Ông Tư nhận ra mỗi người chỉ mở được cánh cửa của riêng mình, Nam phải tự nói sự thật cậu đã trốn tránh nhiều năm."),
("house_front","NL","Nam nói cậu sợ Linh giỏi hơn mình nên luôn giả vờ không quan tâm, ổ khóa nứt ra, một chiếc xích quấn quanh cổ chân cậu."),
("living_room","LMO","Linh nghe tiếng xích, đập mạnh vào cửa, Mẹ muốn nói thay Nam, Ông Tư ngăn lại vì luật không nhận sự thật của người khác."),
("house_front","N","Nam nhìn đôi chân chìa khóa, thừa nhận cậu sợ một ngày gia đình không còn cần mình nữa, chiếc xích lỏng ra nhưng cửa vẫn đóng."),
("house_front","NL","Linh nói qua khe cửa rằng cô cũng sợ mất anh trai, cánh cửa rung lên, ánh sáng vàng tràn ra làm tan một phần ổ khóa."),
("living_room","LMO","Mẹ và Ông Tư cùng nói họ sợ tuổi già khiến mình thành gánh nặng, mọi cánh cửa hé mở, chỉ còn cửa chính vẫn khóa chặt."),
("house_front","NLMO","Mặt đất nứt dưới chân Nam, kéo cậu xa khỏi nhà, Linh thò tay qua khe cửa, Mẹ và Ông Tư giữ cô bằng cả sức lực."),
("house_front","NLMO","Nam hét lên cậu từng muốn bỏ nhà đi mãi mãi, cánh cửa nổ tung thành trăm chiếc chìa khóa, đôi chân cậu dần trở lại bình thường."),
("house_front","NLMO","Linh lao ra ôm chặt Nam trước khi mặt đất khép lại, Mẹ bật khóc, Ông Tư kéo cả hai vào nhà, chìa khóa bay lên trời."),
("living_room","NLMO","Cửa chính xuất hiện trở lại nhưng không còn ổ khóa, Nam bước vào bằng đôi chân thật, cả gia đình nhìn nhau thở phào nhẹ nhõm."),
("living_room","NLMO","Đêm đó, cánh cửa mới xuất hiện trên tường hỏi sự thật tiếp theo, bạn muốn Nam mở nó hay khóa lại mãi mãi? Comment nhé!"),
]),
(202,"Gương Bắt Người Đứng Sau","LUẬT: Nhìn vào gương quá ba giây sẽ bị người đứng sau lưng trong gương thay thế",[
("living_room","NLMO","Linh biến mất khỏi phòng khách, chỉ còn hình phản chiếu của cô trong gương gõ mạnh, Nam, Mẹ và Ông Tư chết lặng nhìn theo."),
("living_room","NLMO","Linh kéo Nam khỏi chiếc gương lớn, Mẹ che mắt, Ông Tư phát hiện hình phản chiếu đang cử động chậm hơn người thật một nhịp."),
("living_room","NLMO","Ông Tư nói luật mới: bất kỳ ai nhìn vào gương quá ba giây sẽ bị người đứng sau lưng mình trong gương thay thế."),
("living_room","NL","Nam quay lại nhưng sau lưng không có ai, trong gương một Linh khác mỉm cười, Linh thật đang bị kéo dần về phía mặt kính lạnh."),
("living_room","LMO","Mẹ lấy khăn che gương nhưng khăn lập tức hóa thành kính, Ông Tư bảo mọi người nhắm mắt, Linh thật tiếp tục gõ từ bên trong."),
("living_room","NL","Linh giả bước ra khỏi gương với nụ cười giống hệt Linh thật, Nam lùi lại, cô ta biết biệt danh chỉ hai anh em từng gọi nhau."),
("supermarket","NLM","Linh giả vào bếp nấu món Linh thật ghét nhất, Mẹ nhận ra điều bất thường, Nam lặng lẽ giấu mọi chiếc muỗng kim loại phản chiếu hình ảnh."),
("living_room","NO","Ông Tư nói người trong gương chỉ sao chép ký ức nhìn thấy được, Nam phải hỏi điều chưa từng xuất hiện trước bất kỳ tấm gương nào."),
("living_room","NLM","Nam hỏi Linh thật đã giấu vòng tay ở đâu, hình trong gương chỉ vào ngăn kéo, Linh giả cũng trả lời giống hệt khiến Mẹ hoang mang."),
("living_room","NL","Linh thật viết lên mặt kính rằng cô sợ bị thay thế, Nam đặt tay lên gương, Linh giả nắm lấy cổ tay cậu từ phía sau."),
("living_room","NLO","Ông Tư đập vỡ một góc gương, hàng chục Linh giả xuất hiện trong từng mảnh kính, Linh thật bị đẩy sâu hơn vào bóng tối."),
("hallway","NLM","Mẹ dẫn Nam chạy qua hành lang nhưng mọi bức tranh đều thành gương, Linh giả bước ra từ từng khung hình, đồng loạt gọi tên Nam."),
("bedroom","NO","Nam giấu mình trong tủ quần áo tối đen, Ông Tư nói chỉ khi người thật được gọi đúng tên bằng tình cảm, gương mới mất quyền thay thế."),
("living_room","LM","Mẹ đứng trước gương, nhắm mắt gọi Linh bằng cái tên lúc nhỏ, mặt kính rung mạnh, Linh thật hiện gần hơn, Linh giả bắt đầu méo mó."),
("living_room","NLMO","Nam và Ông Tư cùng nhắm mắt gọi Linh, Linh thật thò được một bàn tay ra ngoài, Mẹ nắm chặt, Linh giả giữ chân cô từ bên trong."),
("living_room","NLMO","Chiếc gương nứt thành vòng xoáy hút mọi đồ vật, Nam giữ tay Linh, Mẹ ôm eo Nam, Ông Tư bám chặt khung cửa khỏi bị cuốn đi."),
("living_room","NLMO","Linh giả hét lên Linh thật từng muốn biến mất, Linh thật bật khóc thừa nhận, mặt gương vỡ tung, sức hút lập tức đảo ngược hoàn toàn."),
("living_room","NLMO","Linh thật ngã ra khỏi gương vào vòng tay Mẹ, Nam ôm chặt em gái, Ông Tư che chắn cả nhà, Linh giả bị hút vào mảnh kính vỡ."),
("living_room","NLMO","Mọi mảnh gương biến thành cát trắng rồi tan biến, Linh nhìn vào cửa sổ tối chỉ thấy chính mình, cả gia đình thở phào nhẹ nhõm."),
("bedroom","NLMO","Đêm đó, Linh nghe tiếng gõ từ chiếc gương nhỏ chưa từng có trong phòng, bạn muốn Linh gọi Nam hay tự mở khăn che? Comment nhé!"),
]),
(203,"Không Bóng Sẽ Bị Quên","LUẬT: Chỉ người đứng dưới ánh sáng trùng màu cảm xúc thật mới có bóng",[
("house_front","NLMO","Nam đứng giữa sân nắng nhưng không có bóng, Mẹ nhìn thẳng vào cậu hỏi Linh người lạ này là ai, Ông Tư chết lặng."),
("house_front","NLMO","Linh nắm chặt tay Nam chứng minh anh trai vẫn ở đây, nhưng Mẹ không nhớ tên cậu, Ông Tư cũng quên mất khuôn mặt quen thuộc."),
("house_front","NLMO","Ông Tư nói luật mới: mỗi người chỉ tạo bóng khi đứng dưới ánh sáng có màu sắc trùng với cảm xúc thật của mình."),
("living_room","NL","Nam đứng dưới đèn vàng nhưng bóng vẫn không xuất hiện, Linh nhận ra cậu giả vờ bình tĩnh trong khi lòng đầy sợ hãi, hoang mang."),
("living_room","NLM","Mẹ nhìn ảnh gia đình, khuôn mặt Nam biến mất khỏi mọi bức hình, Linh ôm chặt khung ảnh, Nam lặng lẽ quay mặt đi chỗ khác."),
("living_room","NLMO","Ông Tư thắp nhiều ngọn đèn màu quanh Nam, không màu nào tạo được bóng vì cậu vẫn chưa dám nói cảm xúc thật của mình."),
("living_room","NL","Linh đưa Nam đứng dưới ánh đèn xanh của nỗi buồn, vệt bóng mờ xuất hiện dưới chân rồi tan biến khi Nam cố mỉm cười."),
("bedroom","LM","Mẹ bắt đầu quên cả giọng nói của Nam, Linh ghi tên anh trai lên tường nhưng từng chữ cái cũng phai màu rồi biến mất hoàn toàn."),
("hallway","NO","Nam chạy qua hành lang đầy ánh sáng trắng, cơ thể trở nên trong suốt, Ông Tư gọi lớn tên cậu giữ ký ức không bị xóa sạch."),
("living_room","LMO","Linh kể lại kỷ niệm với Nam, Mẹ bật khóc dù không nhớ mặt con trai, Ông Tư nhận ra tình cảm vẫn còn dù ký ức mất."),
("house_front","NL","Nam thừa nhận cậu luôn cảm thấy mình vô hình trong gia đình, ánh đèn xanh quanh sân sáng lên, chiếc bóng hiện rõ hơn trước."),
("house_front","NLM","Mẹ nghe thấy giọng Nam từ chiếc bóng dưới đất, bà quỳ xuống chạm vào vệt đen lạnh ngắt, Linh giữ tay mẹ để không ngã."),
("living_room","NLMO","Ông Tư nói bóng chỉ trở lại hoàn toàn khi Nam chấp nhận mọi cảm xúc, không chỉ nỗi buồn mà cả giận dữ, sợ hãi, yêu thương."),
("living_room","NLM","Nam nói cậu giận vì luôn phải mạnh mẽ thay mọi người, ánh sáng đỏ bùng lên, chiếc bóng đứng dậy nhìn thẳng vào cậu."),
("living_room","NLMO","Linh, Mẹ và Ông Tư lần lượt nói cảm xúc thật, những chiếc bóng nhiều màu xuất hiện, nối thành vòng tròn quanh Nam ở giữa."),
("house_front","NLMO","Bầu trời Roloc tối sầm, mọi ánh sáng trong nhà tắt dần, chiếc bóng của Nam tách khỏi chân, bước về phía cánh cổng."),
("house_front","NLMO","Nam hét lên cậu sợ bị gia đình quên mất hơn cả cái chết, ánh sáng trắng nổ tung, chiếc bóng quay lại ôm chặt cơ thể cậu."),
("house_front","NLMO","Mẹ lập tức nhận ra Nam, lao tới ôm cậu, Linh bật khóc, Ông Tư giữ cả nhà đứng dưới ánh sáng đang trở lại bình thường."),
("living_room","NLMO","Khuôn mặt Nam xuất hiện trở lại trong mọi bức ảnh, chiếc bóng dưới chân ổn định, cả gia đình ngồi gần nhau, không ai giả vờ ổn nữa."),
("bedroom","NLMO","Đêm đó, bóng của Nam tự viết lên tường câu hỏi về cảm xúc cậu vẫn giấu, bạn muốn Nam đọc to hay xóa đi? Comment nhé!"),
]),
(204,"Đồng Hồ Đếm Ngược Lời Nói Dối","LUẬT: Mỗi lời nói dối khiến đồng hồ cá nhân chạy nhanh, đánh cắp tuổi thọ người nói",[
("living_room","NLMO","Nam vừa nói mình ổn, mái tóc lập tức bạc trắng, Linh hét lên, Mẹ đánh rơi cốc nước, Ông Tư nhìn đồng hồ trên cổ tay Nam."),
("living_room","NLMO","Kim đồng hồ của Nam quay nhanh đến chóng mặt, da tay nhăn lại, Linh giữ chặt anh trai, Mẹ vội tìm cách tháo chiếc đồng hồ."),
("living_room","NLMO","Ông Tư nói luật mới: mỗi lời nói dối khiến đồng hồ cá nhân chạy nhanh hơn, đánh cắp chính tuổi thọ của người vừa nói dối."),
("living_room","NLM","Linh nói mình không sợ, đồng hồ của cô lập tức tăng tốc, một sợi tóc bạc xuất hiện, Mẹ nhận ra lời nói dối nhỏ cũng nguy hiểm."),
("living_room","NLMO","Mẹ định nói mọi chuyện sẽ ổn nhưng kịp dừng lại, Ông Tư bảo cả nhà chỉ nói điều chắc chắn đúng, Nam và Linh gật đầu im lặng."),
("living_room","NO","Ông Tư thừa nhận mình đang rất sợ, kim đồng hồ của ông chậm lại, Nam nhận ra nói thật có thể giành lại thời gian đã mất."),
("living_room","NL","Nam thú nhận cậu không hề ổn, đang sợ già đi, mái tóc bạc đen lại một phần, Linh nắm tay anh trai thật chặt."),
("hallway","NLM","Linh nghe tiếng tích tắc phát ra từ mọi bức tường, Mẹ kéo cô tránh chiếc đồng hồ treo tường quay ngược, Nam chạy theo phía sau."),
("bedroom","LM","Mẹ thừa nhận bà từng nói dối rằng mình không mệt để các con yên tâm, đồng hồ chậm lại nhưng đôi mắt vẫn đầy nước."),
("living_room","NLMO","Mọi chiếc đồng hồ trong nhà hiện số năm còn lại của từng người, Nam chỉ còn rất ít thời gian, cả gia đình chết lặng."),
("living_room","NLO","Linh muốn nói thay Nam để cứu anh trai, Ông Tư ngăn lại vì lời nói dối của người khác không trả lại thời gian cho Nam."),
("house_front","NO","Nam bước ra sân, tiếng tích tắc vang khắp Roloc, Ông Tư đi bên cạnh nhắc cậu chỉ cần nói thật từng điều một."),
("house_front","NLM","Nam thừa nhận từng nói dối về điểm số, nỗi sợ, việc không cần ai giúp, mái tóc bạc dần biến mất sau mỗi lời thú nhận."),
("living_room","LMO","Linh, Mẹ và Ông Tư lần lượt nói những sự thật khó nghe nhất, kim đồng hồ cả nhà chậm dần, trở về nhịp bình thường."),
("living_room","NL","Đồng hồ của Nam vẫn chạy nhanh hơn mọi người, Linh nhận ra cậu còn giấu một lời nói dối lớn nhất liên quan đến gia đình này."),
("living_room","NLMO","Cơ thể Nam tiếp tục già đi, cậu chống tay lên bàn để không ngã, Mẹ và Linh đỡ lấy, Ông Tư yêu cầu nói sự thật cuối cùng."),
("living_room","NLMO","Nam hét lên cậu từng muốn rời khỏi nhà vì cảm thấy không thuộc về nơi này, đồng hồ nổ tung thành hàng nghìn bánh răng vàng."),
("living_room","NLMO","Thời gian bị đánh cắp quay trở lại cơ thể Nam, mái tóc đen hoàn toàn, Linh ôm chặt anh trai, Mẹ bật khóc, Ông Tư thở phào."),
("living_room","NLMO","Mọi chiếc đồng hồ biến mất khỏi cổ tay cả nhà, Nam nhìn mình trong gương mỉm cười, gia đình ăn cùng nhau không ai nói dối nữa."),
("bedroom","NLMO","Đêm đó, đồng hồ mới xuất hiện, kim chỉ vào bí mật của Linh, bạn muốn Linh nói thật ngay hay giấu tiếp? Comment nhé!"),
]),
(205,"Bước Chân Không Được Dừng Lại","LUẬT: Ai dừng bước quá mười giây sẽ bị mặt đất nuốt mất đôi chân",[
("living_room","NLMO","Nam vừa đứng yên nghe điện thoại, mặt đất lập tức nuốt mất hai bàn chân, Linh hét lên, Mẹ kéo tay con trai, Ông Tư đỡ cậu."),
("living_room","NLMO","Linh kéo Nam bước đi nhưng chân vẫn chìm sâu trong sàn nhà, Mẹ hoảng sợ nhìn vết nứt lan rộng, Ông Tư bảo đừng dừng lại."),
("living_room","NLMO","Ông Tư nói luật mới: bất kỳ ai dừng bước quá mười giây sẽ bị mặt đất nuốt mất đôi chân, mắc kẹt tại chỗ."),
("hallway","NLMO","Cả nhà buộc phải đi vòng quanh hành lang không ngừng nghỉ, Linh đỡ Nam nhảy lò cò, Mẹ đếm từng giây, Ông Tư dẫn đường phía trước."),
("living_room","NLM","Mẹ vừa nấu ăn vừa bước đều quanh bếp, Linh mang nước cho Nam uống, đôi chân bị nuốt của cậu vẫn chưa xuất hiện trở lại."),
("house_front","NLO","Ông Tư nhận ra mặt đất chỉ nhả chân khi người mắc kẹt bước đủ một nghìn bước bằng chính ý chí, không ai giúp thay được."),
("house_front","NLM","Nam bắt đầu nhảy quanh sân bằng hai đầu gối đau nhức, Linh đi sát bên cạnh đếm bước, Mẹ lo lắng nhìn mặt đất rung lên."),
("living_room","LMO","Mẹ mỏi đến mức suýt dừng lại, sàn nhà lập tức nứt dưới chân bà, Ông Tư kéo bà bước tiếp, Linh vội chạy tới đỡ mẹ."),
("bedroom","NL","Linh vừa đi vòng quanh giường vừa khóc vì kiệt sức, Nam hứa bước thay phần em gái, mặt đất dưới chân Linh vẫn mềm ra."),
("hallway","NLMO","Mọi chiếc ghế trong nhà biến mất, giường ngủ tan thành cát, cả gia đình nhận ra Roloc không cho bất kỳ ai nghỉ ngơi nữa."),
("house_front","NO","Ông Tư nói bước chân thật sự không nằm ở đôi chân mà ở quyết định tiếp tục, Nam tăng tốc dù cơ thể gần như kiệt sức."),
("house_front","NLM","Sau năm trăm bước, hai bàn chân của Nam dần hiện ra khỏi mặt đất, Linh vui mừng hét lên, Mẹ bật khóc nhưng không dám dừng bước."),
("living_room","LMO","Linh chóng mặt ngã xuống, sàn nhà lập tức kéo lấy chân cô, Mẹ và Ông Tư giữ chặt Linh, buộc cô đứng dậy bước tiếp ngay."),
("hallway","NL","Nam quay lại đỡ Linh dù chân vẫn còn đau, hai anh em bước cùng nhịp, mặt đất dưới chân Linh cứng lại, ngừng nuốt lấy cô."),
("house_front","NLMO","Mặt trời lặn, cả sân nhà biến thành vòng xoáy cát khổng lồ, Mẹ và Ông Tư bám vào nhau, Nam giữ chặt Linh khỏi bị cuốn đi."),
("house_front","NLMO","Chỉ còn mười bước cuối cùng nhưng đôi chân Nam lại chìm xuống, Linh hét lớn đếm từng bước, Mẹ và Ông Tư kéo cậu tiến lên."),
("house_front","NLMO","Nam hét lên cậu sẽ không bỏ cuộc, bước thứ một nghìn chạm đất làm mặt sân nổ tung, đôi chân hoàn toàn thoát khỏi vòng xoáy cát."),
("house_front","NLMO","Linh ngã vào vòng tay Nam, Mẹ ôm chặt hai con, Ông Tư ngồi xuống thở dốc, mặt đất cuối cùng trở lại yên tĩnh như trước."),
("living_room","NLMO","Ghế và giường xuất hiện trở lại trong nhà, cả gia đình ngồi xuống lần đầu sau nhiều giờ, Nam nhìn đôi chân mỉm cười nhẹ nhõm."),
("bedroom","NLMO","Đêm đó, mặt đất dưới giường Nam hiện dấu chân lạ hướng ra cửa, bạn muốn Nam bước theo hay gọi cả nhà dậy? Comment nhé!"),
]),
(206,"Giọng Nói Bị Đánh Cắp","LUẬT: Ai gọi tên người khác sẽ mất giọng, chỉ lấy lại khi được gọi đúng cách",[
("living_room","NLMO","Nam vừa gọi tên Linh, giọng cậu lập tức biến mất, Linh mở miệng trả lời chỉ phát ra tiếng của Nam, Mẹ và Ông Tư chết lặng."),
("living_room","NLMO","Linh hoảng sợ bịt miệng vì giọng Nam cứ vang lên thay cô, Nam viết lên giấy cậu không thể nói, Mẹ kéo cả hai ngồi xuống."),
("living_room","NLMO","Ông Tư nói luật mới: bất kỳ ai gọi tên người khác sẽ mất giọng, chỉ lấy lại được khi người kia gọi đúng tên mình."),
("living_room","LMO","Mẹ lỡ gọi tên Ông Tư, giọng bà lập tức chuyển sang Ông Tư, Linh và Nam nhìn nhau hoảng sợ, không ai dám gọi thêm nữa."),
("living_room","NLMO","Ông Tư cố gọi lại tên Mẹ nhưng giọng bà trong miệng ông khiến câu nói méo mó, Linh viết hướng dẫn lên bảng, Nam gật đầu."),
("living_room","NL","Linh dùng giọng của Nam gọi đúng tên anh trai, giọng thật của Nam quay trở lại, nhưng Linh lập tức mất tiếng, chỉ còn ra hiệu."),
("living_room","NLM","Nam muốn gọi Linh trả giọng cho em gái, Mẹ ngăn lại vì nếu gọi sai cách, cả hai có thể mất giọng vĩnh viễn."),
("hallway","NLMO","Ông Tư viết lên tường: tên phải được gọi bằng tình cảm thật, không phải chỉ đọc đúng chữ, cả nhà nhìn nhau gật đầu."),
("bedroom","NL","Linh viết cô sợ mọi người sẽ quên giọng thật của mình, Nam nắm tay em gái, hứa gọi tên cô bằng tất cả tình cảm."),
("living_room","NLMO","Mọi bức ảnh trong nhà bắt đầu phát ra giọng nói của người trong ảnh, Nam bịt tai, Linh lùi lại, Mẹ và Ông Tư che kín khung hình."),
("living_room","NL","Nam gọi tên Linh bằng biệt danh lúc nhỏ, giọng của Linh quay lại một phần, tiếng cười của cô vẫn bị giữ trong loa cũ."),
("house_front","NLMO","Linh thử cười nhưng không phát ra âm thanh, Mẹ ôm con gái, Ông Tư nhận ra mỗi giọng bị đánh cắp trốn ở nơi khác nhau."),
("hallway","NO","Nam và Ông Tư tìm chiếc loa cũ trong hành lang tối, tiếng cười của Linh vang từ mọi cánh cửa, hai ông cháu không biết chọn hướng."),
("living_room","NLM","Mẹ hát ru bằng giọng của Ông Tư, Linh bật khóc vì nhận ra tình cảm của mẹ, chiếc loa cũ rung lên nứt một khe nhỏ."),
("living_room","NLMO","Ông Tư gọi tên Mẹ bằng cách ông vẫn gọi thời trẻ, giọng thật của Mẹ quay trở lại, bà ôm chặt ông, nhìn hai con."),
("living_room","NLMO","Chiếc loa cũ phát ra hàng trăm giọng nói cùng lúc, căn phòng rung chuyển dữ dội, Nam giữ Linh, Mẹ và Ông Tư bám chặt nhau."),
("living_room","NLMO","Nam hét lớn tên Linh bằng tất cả tình cảm anh trai, chiếc loa nổ tung, tiếng cười của Linh bay trở lại vang khắp căn phòng."),
("living_room","NLMO","Linh cười thành tiếng, ôm chặt Nam, Mẹ bật khóc, Ông Tư mỉm cười khi mọi người cuối cùng nghe lại giọng thật của nhau."),
("living_room","NLMO","Cả nhà ngồi ăn tối, gọi tên nhau bình thường, không ai mất giọng nữa, Linh cười nhiều nhất khiến Nam cũng không nhịn được cười theo."),
("bedroom","NLMO","Đêm đó, Linh nghe giọng lạ gọi đúng tên mình từ ngoài cửa sổ, bạn muốn Linh trả lời hay gọi Nam tới ngay? Comment nhé!"),
]),
(207,"Chuông Cấm Mở Mắt","LUẬT: Khi chuông tháp vang, ai mở mắt sẽ bị mặt đất hút xuống",[
("living_room","NLMO","Tiếng chuông vừa vang, Nam mở mắt nhìn quanh thì hai chân bị mặt đất hút chặt, Linh hét lên, Mẹ kéo tay con trai, Ông Tư giữ cậu."),
("living_room","NLMO","Linh nhắm chặt mắt lần theo tiếng gọi của Nam, Mẹ và Ông Tư cũng nhắm mắt bước chậm, mặt đất dưới chân Nam vẫn lún sâu hơn."),
("clock_tower","NLMO","Ông Tư nói luật mới: khi chuông tháp vang, ai mở mắt sẽ bị mặt đất hút xuống, chỉ nhắm mắt mới giữ được đôi chân."),
("living_room","NL","Nam nhắm mắt lại, mặt đất ngừng kéo, nhưng tiếng chuông vẫn vang đều, Linh nắm tay anh trai dẫn từng bước chậm rãi qua phòng."),
("hallway","NLM","Mẹ nhắm mắt đi dọc hành lang, tay lần theo bức tường, Linh đếm bước thành tiếng giúp cả nhà không va vào đồ đạc."),
("living_room","NLO","Ông Tư buộc một sợi dây quanh cổ tay mọi người, nối cả nhà thành hàng, nhắm mắt bước theo nhau tránh bị tách ra."),
("supermarket","NLMO","Ở siêu thị, chuông vang bất ngờ, mọi người nhắm mắt đứng yên, Nam nghe tiếng xe đẩy lăn qua sát bên chân mình."),
("market","NLMO","Giữa chợ đông, tiếng chuông làm cả nhóm phải nhắm mắt nắm tay nhau, Linh nghe tiếng rao hàng xa dần, sợ bị lạc mất Mẹ."),
("bus_stop","NLMO","Tại bến xe, chuông vang khi xe vừa tới, Nam suýt mở mắt nhìn biển số, Linh giữ chặt tay cậu nhắc nhắm mắt lại."),
("forest","NLMO","Trong rừng, chuông vọng qua tán cây, cả nhà nhắm mắt đi theo tiếng suối, Ông Tư dặn tuyệt đối không hé mắt dù nghe tiếng lạ."),
("forest","NL","Một giọng nói giống hệt Mẹ gọi Nam mở mắt, Linh siết chặt tay anh trai, thì thầm đó không phải Mẹ thật đâu."),
("clock_tower","NLMO","Đến chân tháp đồng hồ, tiếng chuông to đến rung cả mặt đất, cả nhà nhắm mắt ôm chặt sợi dây nối với nhau."),
("clock_tower","LMO","Mẹ đếm nhịp chuông, phát hiện giữa hai hồi chuông có khoảng lặng ba giây, đó là lúc duy nhất được phép mở mắt."),
("clock_tower","NL","Linh thử hé mắt trong khoảng lặng, thấy bậc thang dẫn lên tháp, vội nhắm lại trước khi hồi chuông tiếp theo vang lên."),
("clock_tower","NLMO","Cả nhà leo tháp theo nhịp: nhắm mắt khi chuông vang, mở mắt ba giây lặng để bước tiếp, không ai dám sai nhịp."),
("clock_tower","NL","Nam trượt chân suýt ngã, phản xạ mở mắt, mặt đất dưới chân lập tức mềm ra, Linh kéo cậu lại kịp lúc chuông ngừng."),
("clock_tower","NLMO","Lên tới đỉnh tháp, Nam phải chọn: giật dây chuông trong lúc nhắm mắt, hay mở mắt nhìn mặt chuông để tìm cách dừng nó."),
("clock_tower","NLMO","Nam nhắm mắt giật mạnh dây chuông, tiếng chuông đổi thành tiếng ngân dài rồi tắt hẳn, mặt đất dưới chân mọi người cứng lại."),
("house_front","NLMO","Về đến nhà, cả nhà mở mắt nhìn nhau cười, Mẹ nói từ nay nghe chuông là nhắm mắt, nắm tay nhau thật chặt."),
("living_room","NLMO","Đêm đó, tiếng chuông nhỏ vang lên từ trong tủ, bạn muốn Nam nhắm mắt lại hay mở tủ kiểm tra? Comment lựa chọn nhé!"),
]),
(208,"Cầu Thang Chỉ Đi Xuống","LUẬT: Cầu thang trong thị trấn chỉ cho đi xuống, muốn lên phải đi ngược bằng lưng",[
("hallway","NLMO","Nam bước lên cầu thang về phòng, mỗi bước lại đưa cậu xuống tầng hầm tối, Linh đứng trên nhìn xuống hoảng hốt gọi tên anh trai."),
("hallway","NLMO","Mẹ thử đi lên theo Nam, bà cũng bị cầu thang đưa xuống dưới, Ông Tư đứng dưới chân thang nhìn lên đầy lo lắng."),
("hallway","NLMO","Ông Tư nói luật mới: cầu thang ở Roloc chỉ cho đi xuống, muốn đi lên phải bước ngược bằng lưng, không được quay đầu nhìn."),
("hallway","NL","Nam thử bước ngược bằng lưng lên từng bậc, cầu thang rung nhẹ rồi cho cậu lên thật, Linh reo lên đầy thích thú."),
("bedroom","NLM","Lên tới phòng, Nam quay lại lấy sách, quên mất luật, bước xuôi xuống thang, lập tức bị đưa thẳng xuống tầng hầm tối om."),
("hallway","LMO","Mẹ tập bước ngược lên thang, tay vịn chặt lan can, Linh đi sau lưng đỡ bà, Ông Tư đếm từng bậc thật chậm rãi."),
("classroom","NLMO","Ở trường, cầu thang lớp học cũng chỉ đi xuống, cả lớp phải bước ngược lên tầng hai, Nam và Linh đi đầu làm mẫu."),
("supermarket","NLMO","Trong siêu thị, thang cuốn bỗng chỉ chạy xuống, mọi người xếp hàng bước ngược lên, Mẹ ôm chặt túi đồ sợ ngã ngửa ra sau."),
("clock_tower","NLMO","Tháp đồng hồ cao nhất thị trấn, cầu thang xoắn ốc chỉ đi xuống, muốn lên đỉnh phải bước ngược suốt trăm bậc thang."),
("clock_tower","NL","Nam và Linh bước ngược lên tháp, lưng chạm tường, không dám quay đầu, tiếng chuông trên đỉnh vang xuống từng hồi."),
("clock_tower","LMO","Mẹ mệt, ngồi nghỉ giữa thang, cầu thang lập tức trượt bà xuống vài bậc, Ông Tư vội giữ tay bà lại kịp thời."),
("clock_tower","NLMO","Ông Tư phát hiện dừng lại quá lâu cầu thang sẽ tự trượt xuống, cả nhà phải bước ngược liên tục không nghỉ giữa chừng."),
("forest","NLMO","Giữa rừng, bậc thang đá dẫn lên đồi cũng chỉ đi xuống, cả nhà bước ngược lên đồi tìm đường về thị trấn."),
("market","NLMO","Ở chợ, cầu thang lên gác xép của sạp hàng trượt mọi người xuống, Linh bước ngược lên lấy đồ giúp Mẹ thật khéo."),
("bus_stop","NLMO","Bến xe hai tầng, cầu thang chỉ đi xuống, hành khách bước ngược lên tầng trên, Nam đỡ Ông Tư từng bậc một."),
("hallway","NLM","Về nhà, Nam nghe tiếng Linh gọi từ trên phòng, cậu bước ngược lên thang thật nhanh, suýt ngã ngửa ra sau."),
("hallway","NLMO","Cầu thang bỗng rung mạnh, các bậc tự trượt xuống như thác, Nam phải chọn nhảy xuống hay bước ngược nhanh hơn nữa."),
("hallway","NLMO","Nam bước ngược thật nhanh, Linh kéo tay cậu lên tới nơi, cầu thang ngừng rung, cả nhà thở phào ôm chầm lấy nhau."),
("living_room","NLMO","Mẹ dán biển nhắc ở chân thang: lên thì bước ngược, xuống thì đi xuôi, cả nhà cười vì dáng đi kỳ lạ."),
("hallway","NLMO","Nếu cầu thang nhà bạn chỉ cho đi xuống, bạn sẽ bước ngược lên hay ngủ luôn ở tầng dưới? Comment nhé!"),
]),
(209,"Bức Tường Nghe Lời Thì Thầm","LUẬT: Mọi bức tường đều nghe lời thì thầm và phát lại to gấp mười lần",[
("living_room","NLMO","Nam thì thầm một bí mật vào tường, bức tường lập tức phát lại to gấp mười lần, cả nhà nghe rõ từng chữ một."),
("living_room","NLMO","Linh hoảng hốt bịt miệng Nam, Mẹ đứng sững ở cửa bếp, Ông Tư nhìn bức tường đang rung nhẹ như đang cười."),
("living_room","NLMO","Ông Tư nói luật mới: mọi bức tường ở Roloc đều nghe lời thì thầm, rồi phát lại to gấp mười lần cho cả phố nghe."),
("bedroom","NL","Nam thử thì thầm thật khẽ trong phòng ngủ, tường vẫn phát lại vang khắp nhà, Linh ôm gối cười không nhịn được."),
("living_room","NLM","Mẹ dặn cả nhà từ nay chỉ nói điều tốt đẹp gần tường, vì bất kỳ lời thì thầm nào cũng thành loa phát thanh."),
("classroom","NLMO","Ở lớp học, Nam thì thầm đáp án cho Linh, bức tường phát lại cho cả lớp nghe, thầy giáo quay xuống nhìn hai đứa."),
("supermarket","NLMO","Trong siêu thị, Linh thì thầm giá món đồ hơi đắt, tường phát lại to đến mức nhân viên quay lại nhìn cô."),
("market","NLMO","Giữa chợ, Mẹ thì thầm mặc cả với người bán, bức tường sạp hàng phát lại, cả khu chợ nghe rõ giá bà muốn trả."),
("bus_stop","NLMO","Tại bến xe, Ông Tư thì thầm kể chuyện xưa, tường nhà chờ phát lại vang vọng, hành khách xung quanh đều lắng nghe."),
("forest","NLMO","Trong rừng không có tường, cả nhà mới dám thì thầm thoải mái, Nam kể hết bí mật giấu kín bấy lâu cho Linh nghe."),
("living_room","NL","Về nhà, Linh phát hiện tường chỉ phát lại lời thì thầm có cảm xúc thật, lời nói đùa thì tường im lặng bỏ qua."),
("living_room","LMO","Mẹ thử thì thầm lời cảm ơn vào tường, tường phát lại ấm áp khắp nhà, Ông Tư mỉm cười gật đầu hài lòng."),
("hallway","NLM","Nam giận Linh, định thì thầm lời khó nghe vào tường hành lang, nhưng nhớ luật nên nuốt lại, đi thẳng vào phòng."),
("living_room","NL","Linh thì thầm xin lỗi Nam qua bức tường, tường phát lại rõ ràng, Nam nghe thấy, cơn giận tan biến lúc nào không hay."),
("clock_tower","NLMO","Dưới tháp đồng hồ, cả nhà thì thầm điều ước năm mới vào tường tháp, tiếng phát lại vang khắp quảng trường thị trấn."),
("living_room","NLMO","Đêm khuya, bức tường phòng khách tự phát lại những lời thì thầm cũ, cả nhà thức giấc nghe lại kỷ niệm của chính mình."),
("living_room","NLMO","Nam phải chọn: thì thầm lời xin lỗi thật lòng với Mẹ để tường phát lại, hay giữ im lặng và để hiểu lầm kéo dài."),
("living_room","NLMO","Nam thì thầm xin lỗi Mẹ vào tường, tiếng phát lại vang khắp nhà, Mẹ ôm cậu khóc, Linh và Ông Tư mỉm cười."),
("living_room","NLMO","Cả nhà tập thói quen mới: gần tường chỉ thì thầm lời tử tế, vì tường sẽ nói lại cho mọi người cùng nghe."),
("living_room","NLMO","Nếu bức tường nhà bạn phát lại mọi lời thì thầm, bạn sẽ thì thầm điều gì đầu tiên? Comment chia sẻ nhé!"),
]),
(210,"Chiếc Vé Đổi Một Ngày Mai","LUẬT: Chiếc vé vàng đổi được một ngày mai lấy một ngày hôm nay hoàn hảo",[
("bus_stop","NLMO","Nam nhặt được chiếc vé vàng ở bến xe, vừa cầm lên, hôm nay bỗng hoàn hảo lạ thường, mọi việc đều suôn sẻ không tưởng."),
("bus_stop","NLMO","Linh thấy vé vàng phát sáng trong tay Nam, Mẹ và Ông Tư nhìn nhau lo lắng, cảm giác ngày đẹp này có giá của nó."),
("bus_stop","NLMO","Ông Tư nói luật mới: chiếc vé vàng đổi một ngày mai lấy một ngày hôm nay hoàn hảo, ngày mai sẽ biến mất khỏi lịch."),
("street_day","NL","Nam dùng vé, bài kiểm tra được điểm tuyệt đối, Linh cũng được khen, nhưng tờ lịch trên tường mất đi một ngày."),
("supermarket","NLMO","Mẹ mua được mọi món đồ giảm giá, Ông Tư khỏe khoắn lạ thường, cả nhà vui vẻ nhưng Linh bắt đầu thấy bất an."),
("living_room","NLM","Nam muốn dùng vé thêm lần nữa cho ngày thi đấu, Linh ngăn lại, hỏi cậu định đánh đổi bao nhiêu ngày mai nữa."),
("living_room","LMO","Mẹ phát hiện sinh nhật Linh trên lịch đã biến mất, vì ngày mai bị đổi chính là ngày sinh nhật của cô."),
("living_room","NLMO","Cả nhà hoảng hốt, Nam nhìn chiếc vé vàng, nhận ra ngày hoàn hảo hôm nay đã lấy mất ngày quan trọng của em gái."),
("clock_tower","NLMO","Ông Tư dẫn cả nhà tới tháp đồng hồ, nơi giữ lịch của thị trấn, tìm cách chuộc lại ngày mai đã bị đánh đổi."),
("clock_tower","NLO","Người giữ tháp nói muốn lấy lại ngày mai, phải trả bằng một ngày hôm nay thật tệ, không được dùng vé để sửa."),
("living_room","NL","Nam đồng ý, hôm sau mọi việc đều trục trặc: mưa lớn, xe hỏng, bài kiểm tra khó, nhưng cậu cắn răng chịu đựng."),
("market","NLMO","Giữa chợ mưa, Mẹ và Linh cùng Nam gánh hàng giúp người bán, Ông Tư che ô cho cả nhà, ngày tệ hóa ấm áp."),
("classroom","NL","Nam làm bài kiểm tra không tốt, nhưng cậu không dùng vé, Linh nắm tay anh trai nói sinh nhật quan trọng hơn điểm số."),
("house_front","NLMO","Tối đến, tờ lịch trên tường rung nhẹ, ngày sinh nhật của Linh dần hiện lại từng nét chữ mờ nhạt."),
("living_room","NLM","Mẹ chuẩn bị bánh sinh nhật sớm, Linh cười rạng rỡ, Nam giấu chiếc vé vàng vào ngăn kéo, hứa không dùng nữa."),
("bus_stop","NL","Ở bến xe, một người lạ hỏi mua chiếc vé vàng với giá cao, Nam lắc đầu, Linh đứng cạnh gật đầu ủng hộ anh trai."),
("clock_tower","NLMO","Chuông tháp vang mười hai tiếng, Nam phải chọn: xé chiếc vé vàng mãi mãi, hay giữ lại phòng khi cần ngày hoàn hảo."),
("clock_tower","NLMO","Nam xé chiếc vé vàng thành trăm mảnh, gió cuốn bay lên trời, tờ lịch trở lại đầy đủ, sinh nhật Linh sáng rõ."),
("living_room","NLMO","Cả nhà tổ chức sinh nhật Linh thật giản dị mà ấm áp, Nam hiểu ngày mai bình thường quý hơn hôm nay hoàn hảo."),
("living_room","NLMO","Nếu có vé đổi một ngày mai lấy hôm nay hoàn hảo, bạn sẽ dùng hay xé bỏ như Nam? Comment lựa chọn nhé!"),
]),
]
for eid,title,rule,raw in EPS:
 assert len(raw)==20,(eid,len(raw))
 slug=f"{eid}_{slugify(title)}"
 scenes=[]
 for i,(env,codes,narr) in enumerate(raw,1):
  if len(narr.split())<25:
   need=26-len(narr.split())
   narr=narr+' '+' '.join(FILL[(i+eid)%len(FILL)].split()[:need]).rstrip('.,')+'.'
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
