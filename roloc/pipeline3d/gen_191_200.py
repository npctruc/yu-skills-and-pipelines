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
(191,"Bóng Không Rời Phòng","LUẬT: Nhìn gương sau nửa đêm, bóng ở lại trong phòng và có thể thay thế chủ nhân",[
("living_room","NLM","Gương vừa thôi phản chiếu, cả nhà phát hiện bóng của Nam vẫn đứng giữa phòng khách, dù Nam đã chạy ra sân từ lúc nào."),
("hallway","NL","Một vệt chân ướt kéo dài từ gương tới cửa bếp, nhưng Linh khẳng định không ai vừa đi qua, Nam vội khóa chặt cửa bếp."),
("living_room","NLO","Ông Tư nói luật mới của Roloc: ai nhìn gương sau nửa đêm sẽ để lại bóng, và cái bóng ấy có thể thay thế chủ nhân."),
("living_room","NM","Mẹ phủ khăn lên gương, nhưng bóng Nam trên sàn vẫn quay đầu nhìn bà, dù Nam đang đứng yên ngoài hiên nhà."),
("living_room","NL","Linh nhận ra bóng ấy không có mắt, nhưng mỗi lần cô bước tới gần, nó lại lùi về phía chiếc gương một đoạn."),
("living_room","NL","Nam chiếu đèn pin thẳng vào bóng, bóng biến mất ngay, nhưng tiếng bước chân vẫn vang quanh phòng khách không dứt."),
("living_room","LMO","Ông Tư bảo mọi người tránh vùng phản chiếu, nhưng Mẹ phát hiện bóng của Linh cũng bắt đầu tách khỏi chân cô."),
("living_room","LM","Mẹ kéo Linh ra xa gương, bóng của Linh vẫn bám trên sàn, giơ tay về phía Nam như đang cầu cứu."),
("living_room","LNO","Linh thấy mình trong gương giơ tay cảnh báo, nhưng bóng ấy không còn khớp chuyển động, Ông Tư vội kéo Linh lùi lại."),
("living_room","NL","Nam đập mạnh vào khung gương, mặt gương rung lên, còn bóng của cậu lập tức đứng dậy bước về phía cửa."),
("living_room","NMO","Nam phát hiện che gương bằng vải thì bóng của Mẹ hiện trên tường, Ông Tư nghe tiếng bước chân đi quanh phòng."),
("living_room","NLO","Ông Tư buộc dây quanh khung gương để cố định, nhưng dây tự tuột xuống, bóng Nam tiến sát sau lưng Linh."),
("living_room","NLM","Mẹ gọi tên Nam, cái bóng quay lại trước cả Nam, Linh nhận ra nó đang học cách phản ứng như người thật."),
("living_room","NLO","Linh viết lên mặt gương bằng hơi nước dòng chữ đừng quay lưng, Nam đứng im, Ông Tư giữ Mẹ khỏi vùng phản chiếu."),
("living_room","NL","Nam phát hiện bóng chỉ biến mất khi cậu nhắm mắt, nhưng mỗi lần mở mắt, nó lại đứng gần hơn một chút."),
("living_room","LMO","Ông Tư đề nghị phá gương, Linh cảnh báo nếu gương vỡ, những cái bóng bên trong có thể thoát ra cùng lúc."),
("living_room","NLO","Linh phải chọn: nhìn thẳng vào bóng của Nam trong gương để cứu cậu, hay phá gương và mất lối về duy nhất."),
("living_room","NLMO","Nam lao tới giữ Linh lại, Mẹ phủ kín gương bằng vải, Ông Tư chiếu đèn thẳng vào bóng đang vươn tay."),
("living_room","NLM","Gương nứt một đường dài, bóng Nam tan biến, nhưng bóng của Linh vẫn đứng trong góc phòng, không chịu rời đi."),
("living_room","NLMO","Ông Tư nhìn bóng Linh mỉm cười dù Linh không cười, rồi hỏi bạn: phá gương ngay, hay chờ đến sáng? Comment nhé!"),
]),
(192,"Chiếc Ghế Tự Di Chuyển","LUẬT: Chiếc ghế tự tìm người từng ngồi lên nó, mỗi lần di chuyển lấy đi một ký ức",[
("living_room","NL","Sáng hôm sau, chiếc ghế gỗ tự xuất hiện giữa phòng khách, dù tối qua Nam đã khóa nó trong nhà kho, giữ chìa khóa."),
("hallway","LM","Linh thấy vệt xước mới dưới chân ghế kéo dài tới cửa phòng Mẹ, nhưng Mẹ khẳng định bà không nghe tiếng động nào."),
("living_room","NLO","Ông Tư nói luật mới: chiếc ghế sẽ tự tìm người từng ngồi lên nó, mỗi lần di chuyển, nó lấy đi một ký ức."),
("living_room","NL","Nam ngồi thử lên ghế để kiểm tra, lập tức quên mất lý do mình vào phòng khách, Linh hoảng hốt kéo cậu dậy."),
("living_room","MO","Mẹ nhớ chiếc ghế từng thuộc về Ông Tư, nhưng ông không nhớ đã mua nó, dù lưng ghế khắc rõ tên ông."),
("living_room","NLO","Ông Tư buộc chỉ đỏ quanh chân ghế, nhưng ghế tự kéo sợi chỉ về phía Nam, Linh phải cắt đứt nó ngay."),
("living_room","NL","Linh đánh dấu vị trí ghế bằng phấn, vài phút sau ghế đã quay mặt về phía cửa sổ, không ai chạm vào."),
("living_room","NM","Nam khóa ghế trong phòng trống, nhưng tiếng gỗ cọ sàn vẫn vang, Mẹ phát hiện chiếc ghế đang ở sau lưng bà."),
("living_room","NL","Linh phát hiện ghế chỉ di chuyển khi mọi người quay lưng, Nam nhận ra vết xước trên sàn đang nối thành vòng tròn."),
("bedroom","NLO","Ông Tư đề nghị đốt ghế, Nam vừa châm lửa thì ghế biến mất, một chiếc ghế khác xuất hiện trong phòng Linh."),
("living_room","NLM","Mẹ ngồi xuống ghế để dụ nó lộ diện, lập tức quên mất tên Linh, Nam nhắc lại nhiều lần bà mới nhớ ra."),
("living_room","NLM","Linh viết tên mọi người lên giấy dán quanh phòng, nhưng giấy lần lượt rơi xuống mỗi khi chiếc ghế đổi vị trí."),
("living_room","NM","Nam nhận ra ghế luôn hướng về người sắp mất ký ức, cậu cố tình đứng chắn trước Mẹ để bảo vệ bà."),
("bedroom","LMO","Ông Tư dùng xích khóa ghế vào cột nhà, nhưng xích tự mở, chiếc ghế xuất hiện ngay cạnh giường của Linh."),
("living_room","NL","Linh nhận ra vòng xước trên sàn là vòng tròn khép kín, chiếc ghế đang cố đưa ai đó vào trung tâm vòng."),
("living_room","NLM","Mẹ bước vào vòng tròn để cứu Linh, lập tức quên mất đường ra, Nam phải lao vào kéo bà trở lại."),
("living_room","NLMO","Nam phải chọn: ngồi lên ghế đổi ký ức của mình lấy ký ức của Mẹ, hay phá vòng để ghế tự chọn nạn nhân."),
("living_room","NLMO","Linh phá vòng phấn, Ông Tư giữ chặt chiếc ghế, Nam ngồi xuống và nhớ lại một căn phòng chưa từng tồn tại."),
("living_room","NLM","Chiếc ghế dừng di chuyển, Mẹ nhớ lại tên Linh, nhưng Nam không còn nhớ vì sao cả nhà sợ chiếc ghế ấy."),
("living_room","NLMO","Linh nhìn chiếc ghế đang quay về phía mình và hỏi bạn: đốt ghế ngay, hay khóa nó trong phòng trống? Comment nhé!"),
]),
(193,"Bóng Vật Nuốt Sàn","LUẬT: Đứng trong bóng của bất kỳ vật nào quá mười giây sẽ bị bóng nuốt xuống sàn",[
("living_room","NL","Sau khi chiếc ghế biến mất, Nam thấy bóng của bàn ăn đang lõm xuống sàn, dù mặt bàn vẫn nguyên vẹn, không rung chuyển."),
("living_room","NL","Linh đặt tay lên vùng bóng tối, mặt sàn mềm như bùn, cô rút tay lại ngay trước khi bị kéo xuống."),
("living_room","NLO","Ông Tư nói luật mới: bóng của bất kỳ vật nào cũng có thể nuốt người, nếu đứng trong bóng quá mười giây."),
("living_room","NM","Mẹ chiếu đèn pin vào chiếc bàn, bóng bàn tan biến, Nam vội kéo bà ra khi mặt sàn bắt đầu lõm xuống."),
("living_room","LMO","Linh phát hiện ánh sáng từ hai nguồn khác nhau không làm bóng biến mất, Ông Tư cảnh báo đừng thử nghiệm quá lâu."),
("living_room","NL","Nam đặt chiếc cốc vào bóng của tủ, chiếc cốc chìm xuống sàn, chỉ còn miệng cốc nhô lên như bị đóng băng."),
("living_room","LMO","Ông Tư bảo mọi người đứng nơi sáng nhất, nhưng bóng của Mẹ bắt đầu kéo dài về phía Linh, dù bà không di chuyển."),
("living_room","NM","Mẹ nhận ra bóng của mình đang nuốt dần đôi dép, bà nhảy sang vùng sáng, Nam giữ chặt tay bà khỏi ngã."),
("living_room","LMO","Ông Tư khoanh phấn quanh bóng chiếc bàn, nhưng đường phấn biến mất từng đoạn, sàn nhà đang tự sửa lại dấu vết."),
("living_room","NL","Linh ném chiếc khăn vào bóng của cửa, khăn chìm xuống, rồi xuất hiện trên trần nhà như bị đảo ngược hoàn toàn."),
("living_room","MO","Mẹ muốn phá chiếc bàn để ngăn bóng của nó, Ông Tư cảnh báo hậu quả có thể chuyển sang vật khác trong phòng."),
("living_room","NL","Nam phát hiện bóng vật chỉ mạnh lên khi phòng im lặng, cậu liên tục gõ vào tường để giữ mọi người tỉnh táo."),
("living_room","LNO","Linh nhận ra bóng của Ông Tư đang tách khỏi chân ông, cô chiếu đèn vào đó, nhưng bóng vẫn tiếp tục bò đi."),
("living_room","NO","Ông Tư đứng yên dụ bóng lộ diện, bóng của chiếc tủ trườn tới, Nam phải kéo ông ra khỏi vùng tối ngay."),
("living_room","LM","Mẹ đề nghị tắt hết đèn để không còn bóng, Linh phát hiện trong bóng tối, toàn bộ sàn nhà bắt đầu mềm xuống."),
("living_room","NL","Nam bật mọi bóng đèn, các vùng bóng co lại, nhưng bóng của Linh vẫn bám chặt dưới chân cô, không biến mất."),
("living_room","NLM","Linh phải chọn: bước khỏi bóng của chính mình trước khi bị nuốt, hay ở lại cứu Mẹ đang bị bóng bàn kéo xuống."),
("living_room","NLMO","Nam lao tới giữ Linh, Mẹ kéo bàn ra xa, bóng Linh tách khỏi chân cô, Ông Tư chiếu đèn thẳng vào đó."),
("living_room","NLM","Mặt sàn trở lại bình thường, chiếc bàn không còn bóng, nhưng dưới chân Linh vẫn còn vệt tối nhỏ không thể xóa."),
("living_room","NLMO","Ông Tư nhìn vệt tối dưới chân Linh, hỏi bạn: rời khỏi nhà ngay, hay phá chiếc bàn trước khi trời tối?"),
]),
(194,"Khung Cửa Ăn Người","LUẬT: Bước qua khung cửa này sẽ bị giữ ở phía bên kia, bóng trở về thay thế",[
("door_interior","NL","Đêm đó, Linh bước qua khung cửa phòng khách và biến mất, dù Nam thấy cô vẫn đứng ngay phía bên kia ngưỡng cửa."),
("door_interior","NM","Mẹ gọi tên Linh, giọng bà vang lên từ sau lưng Nam, cả nhà nhận ra âm thanh cũng bị khung cửa đảo ngược."),
("door_interior","NLO","Ông Tư nói luật mới: ai bước qua khung cửa này sẽ bị giữ ở phía bên kia, bóng của họ trở về thay thế."),
("door_interior","NO","Ông Tư đặt ghế trước khung cửa để thử giới hạn, chiếc ghế biến mất ngay khi chạm ngưỡng, Nam vội kéo ông lại."),
("door_interior","NL","Linh xuất hiện phía bên kia khung cửa nhưng không bước trở lại được, bóng của cô đứng trong phòng khách mỉm cười."),
("door_interior","NLM","Nam đưa tay qua ngưỡng cửa kéo Linh, bàn tay tê cứng, Mẹ giữ chặt vai Nam để cậu không bị hút vào."),
("door_interior","NL","Linh đánh dấu ngưỡng cửa bằng phấn, dấu phấn xuất hiện ở phía bên kia, cánh cửa đang sao chép mọi vật chạm vào."),
("door_interior","NLO","Ông Tư phát hiện khung cửa chỉ giữ người khi họ nhìn thẳng phía bên kia, ông bảo mọi người nhắm mắt di chuyển."),
("door_interior","LM","Mẹ nhắm mắt bước qua, bà trở lại phòng khách an toàn, nhưng Linh vẫn kẹt phía bên kia, không nghe thấy gì."),
("door_interior","NL","Nam ném tờ giấy qua khung cửa, giấy trở lại với dòng chữ khác, cảnh báo đừng để bóng của Linh bước ra."),
("door_interior","NL","Nam đề nghị chặn khung cửa bằng tủ, chiếc tủ biến mất ngay khi chạm ngưỡng, vật lớn cũng không ngăn được luật."),
("door_interior","LMO","Ông Tư nhận ra bóng của Linh đang học cách nói, nó bắt chước giọng cô, Mẹ suýt mở cửa cho nó vào."),
("door_interior","NL","Linh ra hiệu bóng của cô đang mạnh dần, Nam lập tức dùng đèn chiếu vào bóng để làm nó yếu đi."),
("door_interior","LMO","Mẹ muốn bước qua thay Linh, Ông Tư ngăn lại, vì nếu bà bị giữ, cả nhà sẽ mất thêm một người nữa."),
("door_interior","LM","Mẹ bước một chân qua ngưỡng, lập tức biến mất khỏi phòng, Linh giữ chặt tay bà, kéo bà trở lại trước khi cửa khép."),
("door_interior","NL","Khung cửa rung mạnh, bóng của Linh tiến sát ngưỡng, Nam nhận ra nó sắp bước ra ngoài như người thật rồi."),
("door_interior","NLO","Nam phải chọn: phá khung cửa để cứu Linh, hay giữ nguyên khung cửa để ngăn bóng của Linh thoát ra ngoài."),
("door_interior","NLMO","Linh lao qua ngưỡng khi Nam phá một bên khung, Mẹ kéo cô trở lại, Ông Tư chiếu đèn vào bóng đang gào thét."),
("living_room","NLM","Khung cửa sụp xuống, Linh trở về phòng khách, nhưng bóng của cô vẫn đứng phía bên kia, nhìn cả nhà qua khoảng trống."),
("living_room","NLMO","Ông Tư nhìn bóng Linh vẫy tay và hỏi bạn: mở cửa cứu Linh, hay phá khung cửa ngay lập tức? Comment nhé!"),
]),
(195,"Linh Trong Tấm Kính","LUẬT: Người trong kính già đi mỗi phút, người bên ngoài quên dần khuôn mặt họ",[
("living_room","NLMO","Linh trở về phòng khách nhưng không bước khỏi tấm kính được, Nam thấy hình Mẹ và Ông Tư bên trong già đi bất thường."),
("living_room","NLM","Nam gõ nhẹ vào kính gọi Linh, cô không nghe thấy, Mẹ thấy bàn tay Linh đang cố viết gì đó từ phía bên kia."),
("living_room","NLO","Ông Tư nói luật mới: người bị giữ trong kính sẽ già đi mỗi phút, người bên ngoài quên dần khuôn mặt họ."),
("living_room","NLM","Mẹ gọi tên Linh liên tục để giữ ký ức, nhưng bà bắt đầu quên Linh là ai, Nam nhắc lại từng chi tiết."),
("living_room","NL","Linh viết lên kính rằng cô thấy căn phòng cũ, mọi đồ vật phủ bụi, như thể đã bị bỏ hoang nhiều năm."),
("living_room","NLO","Nam dùng búa gõ góc kính, kính nứt nhẹ, nhưng hình Linh lập tức già thêm, Ông Tư ngăn cậu lại ngay."),
("living_room","LMO","Ông Tư đề nghị che kính bằng vải để làm chậm thời gian, tiếng gõ từ bên trong vẫn vang đều, không dừng lại."),
("living_room","NLM","Mẹ nhận ra Linh trong kính mặc bộ đồ khác, bà hoảng hốt hỏi Nam, Nam cũng không nhớ Linh đã mặc gì."),
("living_room","NLO","Ông Tư che kính bằng vải, hình Linh vẫn hiện trên vải, Nam nghe tiếng gõ đều đều từ phía sau tấm vải."),
("living_room","NL","Linh viết rằng thời gian bên trong trôi nhanh hơn, cô đã ở đó nhiều ngày, bên ngoài chỉ vài phút trôi qua."),
("living_room","NLMO","Linh viết cô thấy căn phòng cũ, không thấy ai ngoài Mẹ và Ông Tư đứng xa, Nam càng thêm lo lắng."),
("living_room","NL","Nam phát hiện mỗi lần Linh viết một chữ, mặt cô trong kính lại già thêm, cậu ra hiệu bảo cô dừng lại."),
("living_room","LMO","Ông Tư nhận ra tấm kính lấy ký ức người bên ngoài nuôi thời gian bên trong, Mẹ càng quên Linh nhanh hơn."),
("living_room","NLM","Mẹ muốn đập vỡ kính cứu Linh, Nam cảnh báo nếu kính vỡ khi Linh còn bên trong, cô có thể biến mất mãi mãi."),
("living_room","NLMO","Linh viết dòng cuối: đừng nhìn vào mắt tôi, Nam lập tức quay đi, Ông Tư kéo Mẹ ra xa tấm kính."),
("living_room","NLM","Tấm kính rung mạnh, hình Linh trẻ lại từng chút, nhưng khuôn mặt Mẹ trong kính lại già đi nhanh chóng."),
("living_room","NLM","Nam phải chọn: đập vỡ kính đưa Linh ra ngoài, hay giữ nguyên kính để Mẹ không bị kéo vào bên trong."),
("living_room","NLMO","Linh lao về phía mặt kính, Nam đập vỡ góc kính, Mẹ kéo tay cô ra, Ông Tư giữ chặt khung kính rung."),
("living_room","NLM","Linh trở về phòng khách, khuôn mặt trẻ lại, nhưng Mẹ vẫn không nhớ rõ Linh là ai, nhìn cô xa lạ."),
("living_room","NLMO","Ông Tư nhìn tấm kính đã nứt, hỏi bạn: phá bỏ tấm kính ngay, hay giữ lại tìm cách cứu ký ức của Mẹ?"),
]),
]
EPS += [
(196,"Đồng Hồ Lấy Ký Ức","LUẬT: Kim đồng hồ chạm số mười hai, người gần nhất mất một ngày ký ức tương lai",[
("living_room","NLM","Sáng hôm sau, đồng hồ treo tường tự chạy ngược, Nam phát hiện mình không nhớ chuyện tối qua với Linh và Mẹ."),
("living_room","LNO","Linh thấy kim giờ quay ngược, kim phút vẫn chạy xuôi, Ông Tư lập tức tháo pin đồng hồ ra ngay lập tức."),
("living_room","NLO","Ông Tư nói luật mới: mỗi lần kim chạm số mười hai, người đứng gần nhất mất một ngày ký ức tương lai."),
("living_room","NLM","Mẹ đứng gần đồng hồ nhất, bà bỗng quên kế hoạch ngày mai, dù vừa nhắc lại nó vài phút trước với hai đứa."),
("living_room","NL","Nam che mặt đồng hồ bằng khăn, tiếng tích tắc vẫn vang, Linh phát hiện kim giờ vẫn quay sau lớp vải."),
("living_room","LMO","Linh đề nghị phá đồng hồ, Ông Tư cảnh báo phá khi kim quay ngược, ký ức đã mất có thể không trở lại."),
("living_room","NMO","Ông Tư đặt đồng hồ vào hộp sắt, tiếng tích tắc vẫn vang khắp nhà, Mẹ bắt đầu quên mất tên của Nam."),
("living_room","NL","Nam viết ký ức quan trọng lên giấy, chữ trên giấy tự biến mất mỗi khi kim đồng hồ chạm số mười hai."),
("living_room","NLM","Nam thấy ký ức chưa xảy ra: Mẹ mở cửa sau bếp và biến mất, Linh vội giữ chặt tay bà lại ngay."),
("living_room","NL","Linh nhận ra đồng hồ không lấy ký ức quá khứ, nó lấy ký ức tương lai, không ai biết điều gì sắp xảy ra."),
("living_room","LMO","Mẹ muốn tháo đồng hồ xuống, kim giây dừng lại ngay khi bà chạm khung, Ông Tư kéo bà ra xa lập tức."),
("living_room","LMO","Ông Tư phát hiện nếu mọi người đứng xa, đồng hồ chọn người có ký ức mạnh nhất, người đó chính là Linh."),
("living_room","NLM","Linh bắt đầu quên khuôn mặt của Nam, dù cậu đứng ngay trước mặt, Mẹ hoảng hốt gọi tên cậu liên tục."),
("living_room","NL","Nam đề nghị đưa đồng hồ ra khỏi nhà, vừa chạm hộp sắt, cậu lập tức quên mất lý do mình cầm nó."),
("living_room","NLO","Ông Tư buộc hộp sắt vào cột nhà, tiếng tích tắc vẫn vang lên, kim giờ tiến sát số mười hai rồi."),
("living_room","NLM","Mẹ nhận ra đồng hồ chỉ dừng khi có người tự nguyện đổi một ngày ký ức tương lai, cả nhà im lặng."),
("living_room","NLM","Nam phải chọn: tự nguyện mất một ngày ký ức tương lai để cứu Linh, hay để đồng hồ lấy ký ức mọi người."),
("living_room","NLMO","Linh giữ chặt tay Nam, Mẹ gọi tên cậu, Ông Tư mở hộp sắt, kim đồng hồ dừng ngay trước số mười hai."),
("living_room","NLM","Đồng hồ ngừng chạy, Linh nhớ lại khuôn mặt Nam, nhưng Nam không nhớ ngày mai mình định làm gì cùng cả nhà."),
("living_room","NLMO","Ông Tư nhìn đồng hồ đã dừng, hỏi bạn: phá đồng hồ ngay, hay giữ lại tìm cách lấy lại ký ức đã mất?"),
]),
(197,"Căn Nhà Đổi Phòng","LUẬT: Mỗi lần bước qua ngưỡng cửa, hai căn phòng đổi vị trí cho nhau",[
("door_interior","NLM","Nam mở cửa phòng khách nhưng bước thẳng vào nhà bếp, Linh phát hiện mọi cánh cửa đều dẫn đến căn phòng vừa rời."),
("hallway","NLO","Ông Tư đánh dấu bức tường bằng phấn, dấu vết xuất hiện sau lưng Nam, cả nhà nhận ra không gian đang thay đổi."),
("hallway","NLMO","Linh phát hiện luật mới: mỗi người bước qua ngưỡng cửa, hai căn phòng đổi vị trí, đến khi không còn lối thoát."),
("bedroom","NM","Mẹ bước vào phòng ngủ kiểm tra, lập tức xuất hiện trong nhà kho, Nam vội chạy theo tìm bà khắp nơi."),
("living_room","LMO","Ông Tư bảo mọi người đứng nguyên một phòng, nền nhà bắt đầu nghiêng, Linh phát hiện căn nhà đang tự sắp xếp lại."),
("hallway","NLM","Nam buộc dây vào tay nắm cửa, nhờ Mẹ giữ đầu dây, kiểm tra hành lang còn nối với phòng khách hay không."),
("hallway","LNO","Linh kéo sợi dây, đầu bên kia xuất hiện từ trần nhà, Ông Tư phát hiện nút thắt đã biến thành chiếc khóa."),
("living_room","NLM","Mẹ nhận ra căn nhà đổi cả phương hướng, trần nhà thành sàn, chiếc bàn bắt đầu trượt về phía Nam thật nhanh."),
("hallway","NL","Nam vẽ mũi tên phấn trên nền, mỗi lần quay lưng, mũi tên lại chỉ về một cánh cửa khác, Linh bất an."),
("living_room","NLMO","Ông Tư phát hiện phòng duy nhất không đổi là nơi cả bốn đang đứng, nhưng tường xung quanh bắt đầu thu hẹp."),
("living_room","NLM","Mẹ đề nghị phá tường thoát ra, Nam phát hiện sau lớp vữa chỉ có căn phòng giống hệt, mọi người tuyệt vọng."),
("hallway","NL","Linh phát hiện các phòng đổi vị trí theo số lần mở cửa, cô bảo mọi người đừng chạm bất kỳ tay nắm nào."),
("door_interior","NLO","Ông Tư dùng ghế chặn cửa, cánh cửa tự mở về phía trong, chiếc ghế bị kéo vào bóng tối mất hút."),
("living_room","NLM","Nam thấy căn bếp xuất hiện sau bức tường trước mặt, Mẹ nhìn phòng ngủ biến mất ngay khi Linh quay đầu."),
("hallway","LMO","Linh đề nghị cả nhà bước qua cùng một ngưỡng cửa, tạo lần đổi vị trí cuối cùng, Ông Tư cảnh báo hậu quả khó đoán."),
("living_room","NLMO","Bốn bức tường đồng loạt dịch chuyển, ép cả nhà đứng sát nhau, cánh cửa duy nhất xuất hiện phía sau họ."),
("door_interior","NLMO","Nam phải chọn: mở cánh cửa cuối cùng đưa mọi người ra ngoài, hay giữ nguyên vị trí, chấp nhận phòng thu hẹp."),
("hallway","NLMO","Linh kéo Mẹ qua ngưỡng cửa, Nam đỡ Ông Tư bước theo, cả bốn thoát ra hành lang, cánh cửa phía sau biến mất."),
("hallway","NLM","Mẹ tưởng mọi chuyện kết thúc, Nam phát hiện hành lang bên ngoài cũng đầy cánh cửa giống hệt căn nhà vừa nuốt họ."),
("hallway","NLMO","Ông Tư nhìn cánh cửa mới dưới chân cầu thang, hỏi bạn: mở nó ra, hay tìm đường chạy khỏi căn nhà?"),
]),
(198,"Chiếc Hộp Tráo Khuôn Mặt","LUẬT: Mở chiếc hộp đen sẽ bị đánh cắp khuôn mặt trong ảnh, hiện lên người khác",[
("living_room","NLMO","Mẹ soi gương, phát hiện khuôn mặt mình hoàn toàn biến mất, Nam, Linh và Ông Tư vẫn thấy bà đứng trước mặt."),
("living_room","NM","Nam đưa điện thoại cho Mẹ kiểm tra, màn hình chỉ hiện khoảng trắng nơi khuôn mặt bà đáng lẽ xuất hiện."),
("living_room","NLO","Ông Tư nói luật mới: ai mở chiếc hộp đen sẽ bị đánh cắp khuôn mặt trong ảnh, hiện lên người khác."),
("living_room","NL","Linh tìm thấy chiếc hộp dưới gầm bàn, bên trong có bốn tấm ảnh chân dung, khuôn mặt mỗi người đều bị tráo đổi."),
("living_room","NLMO","Nam nhận ra ảnh của Mẹ mang khuôn mặt Linh, khuôn mặt Nam xuất hiện trên ảnh Ông Tư, cả nhà sửng sốt."),
("living_room","NLM","Mẹ chạm vào tấm ảnh của mình, khuôn mặt Linh trên ảnh lập tức biến dạng, Nam phải kéo tay bà ra."),
("living_room","LMO","Linh đề nghị đóng hộp lại, Ông Tư phát hiện nắp hộp đã biến mất, bốn tấm ảnh bắt đầu tự thay đổi."),
("living_room","NL","Nam phủ khăn lên chiếc hộp, hình khuôn mặt Mẹ xuất hiện trên tường, che giấu không ngăn được luật này."),
("living_room","NLO","Ông Tư phát hiện mỗi tấm ảnh chỉ giữ một khuôn mặt thời gian ngắn, sau đó chuyển sang người gần nhất."),
("living_room","NLM","Mẹ thấy khuôn mặt mình xuất hiện trên Nam, Linh phát hiện mặt cô đang dần biến mất khỏi ảnh gia đình."),
("living_room","NLO","Nam muốn xé những tấm ảnh giải thoát mọi người, Ông Tư cảnh báo khuôn mặt có thể bị chia thành nhiều mảnh."),
("living_room","NL","Linh phát hiện hộp nhận diện khuôn mặt qua ảnh chụp, cô đề nghị dùng bức ảnh hoàn toàn không có người."),
("living_room","LMO","Mẹ đặt tờ giấy trắng cạnh hộp, trên giấy bất ngờ xuất hiện khuôn mặt Ông Tư, ông vội lùi lại phía sau."),
("living_room","NLMO","Nam nhận ra hộp lấy khuôn mặt từ ký ức người nhìn vào nó, cậu bảo mọi người nhắm mắt lại ngay."),
("living_room","NLM","Linh nhớ mặt Mẹ từng ở tấm ảnh đầu tiên, mở mắt ra, cô không còn nhận ra người đứng cạnh mình."),
("living_room","LMO","Ông Tư phát hiện khuôn mặt thật của Mẹ nằm trong tấm ảnh cuối cùng, nhưng chiếc hộp bắt đầu tự đóng lại."),
("living_room","NLM","Nam phải chọn: lấy tấm ảnh cuối cùng trả mặt cho Mẹ, hay giữ nguyên hộp trước khi nó trộm thêm danh tính."),
("living_room","NLMO","Linh giữ hộp mở, Nam giật tấm ảnh cuối cùng, mặt Mẹ trở lại, nhưng mặt Nam lập tức biến mất trước cả nhà."),
("living_room","NLMO","Ông Tư đốt chiếc hộp, ảnh hóa thành tro, Mẹ nhận ra Nam vẫn đứng cạnh, nhưng không nhớ khuôn mặt cậu."),
("living_room","NLMO","Linh tìm thấy ảnh mới mang khuôn mặt Nam trong túi áo, hỏi bạn: giữ ảnh lại, hay tiêu hủy ngay lập tức?"),
]),
(199,"Dấu Chân Điều Khiển","LUẬT: Dấu chân trên nền ướt điều khiển chủ nhân lặp lại hành động cuối cùng",[
("house_front","NL","Nam vừa đặt chân xuống sân sau đã bị kéo lùi vào bếp, Linh thấy dấu chân ướt của cậu tự in ngược về cửa."),
("living_room","NLO","Ông Tư đặt bức ảnh cháy dở lên bàn, tro bụi tự xếp thành hình bàn tay chỉ về sân sau tối om."),
("living_room","NLMO","Linh phát hiện luật mới: dấu chân trên nền ướt điều khiển chủ nhân lặp lại hành động cuối, đến khi dấu chân khô."),
("living_room","NLM","Mẹ lau dấu chân của Nam bằng khăn khô, vệt nước lập tức hiện lại, kéo cậu bước lùi thêm một bước nữa."),
("living_room","NL","Nam cố đứng yên giữa bếp, đôi chân tự nhấc lên theo từng dấu in, Linh giữ chặt vai cậu ngăn lại."),
("living_room","LMO","Ông Tư rải tro quanh dấu chân hút ẩm, tro chuyển đen, bốc mùi khét, Mẹ vội kéo ông ra xa ngay."),
("living_room","NLM","Linh nhận ra dấu chân của Mẹ cũng xuất hiện dù bà mang dép khô, Nam nghe tiếng bước chân lặp lại sau lưng."),
("living_room","LM","Mẹ bị buộc quay lại đúng vị trí vừa đứng, bà gọi Linh, mỗi lời nói đều lặp lại hai lần trong bếp."),
("living_room","NLMO","Ông Tư bảo mọi người đừng bước lên nền ướt, nước từ dưới cửa tự lan ra, phủ kín lối đi duy nhất."),
("living_room","NL","Nam dùng ghế gỗ làm cầu tạm, dấu chân ướt xuất hiện trên mặt ghế, cậu suýt trượt ngã xuống nền bếp."),
("living_room","NLMO","Linh phát hiện dấu chân chỉ điều khiển được khi họ nhìn xuống, cô bảo cả nhà ngẩng đầu, nắm tay nhau."),
("living_room","LM","Mẹ nhắm mắt bước theo tiếng Linh gọi, dấu chân vẫn kéo bà quay về phía tủ lạnh đang rung mạnh."),
("living_room","NL","Nam phát hiện có thể đổi hành động bị lặp, bằng cách làm cử động khác trước khi dấu chân khép kín."),
("living_room","LMO","Ông Tư cố tình gõ mạnh xuống bàn, lập tức bị buộc gõ liên tục, Linh giữ tay ông trước khi bàn nứt."),
("living_room","NL","Linh nhận ra mọi dấu chân đều hướng về vệt nước lớn dưới gầm tủ, nơi tiếng bước chân vang rõ nhất."),
("living_room","NLM","Mẹ kéo chiếc tủ ra, phía sau là hàng chục dấu chân chồng chéo, Nam thấy một dấu chân mang hình bàn tay."),
("living_room","NLM","Nam phải chọn: bước lên dấu chân lớn nhất phá vòng lặp, hay để Mẹ tiếp tục bị kéo về gầm tủ tối."),
("living_room","NLMO","Linh giữ chặt Nam, Ông Tư rải tro khô, Mẹ kéo mạnh chiếc tủ, vệt nước lớn vỡ thành nhiều dòng nhỏ."),
("living_room","NLM","Dấu chân dần khô lại, Nam lấy lại quyền điều khiển đôi chân, nhưng dấu chân mới vẫn hiện trên trần bếp."),
("living_room","NLMO","Ông Tư nhìn dấu chân trên trần, hỏi bạn: phá nền bếp tìm nguồn nước, hay rời khỏi nhà ngay trong đêm?"),
]),
(200,"Chiếc Chum Nuốt Ký Ức","LUẬT: Mỗi giọt nước tưởng tượng rơi vào chum lấy đi một ký ức của người nghe đầu tiên",[
("house_front","NLM","Linh nghe tiếng nước chảy trong chiếc chum cạn ngoài sân, Nam thấy bóng của Mẹ đứng cạnh chum, dù bà ở trong bếp."),
("house_front","LNO","Ông Tư lần theo tiếng nước đến chiếc chum cũ, bên trong hoàn toàn khô ráo, âm thanh róc rách ngày càng lớn."),
("house_front","NLMO","Linh phát hiện luật mới: mỗi giọt nước tưởng tượng rơi vào chum, lấy một ký ức của người nghe tiếng nước đầu tiên."),
("house_front","NLM","Mẹ bước ra sân gọi Nam, lập tức quên mất lý do mình ra ngoài, Linh vội kéo bà trở vào trong bếp."),
("house_front","LMO","Mẹ thử giữ chiếc chum, nhưng quên mất mình đang cầm gì, Ông Tư kéo bà ra xa trước giọt nước tiếp theo."),
("house_front","NL","Nam bịt tai tránh tiếng nước, âm thanh vẫn vang trong đầu, Linh phát hiện mặt nước vô hình đang gợn sóng."),
("house_front","LMO","Ông Tư đậy nắp gỗ lên chum, tiếng nước thành tiếng gõ đều đều, Mẹ bắt đầu quên mất tên của Linh."),
("house_front","NL","Linh viết tên mọi người dán quanh chum, chữ trên giấy mờ dần mỗi khi tiếng giọt nước vang lên trong sân."),
("house_front","NL","Nam nhận ra chum chỉ lấy ký ức gắn với người thân, cậu cố nhớ những chuyện không liên quan đến gia đình."),
("house_front","NM","Mẹ nhìn vào chum, thấy khuôn mặt mình trẻ lại dưới mặt nước, bà hoảng hốt lùi ra, suýt ngã xuống sân."),
("house_front","LMO","Ông Tư đề nghị đập vỡ chum, Linh cảnh báo ký ức bị nuốt có thể tràn ra, nhập vào người gần nhất."),
("house_front","NLM","Nam đổ cát khô vào chum, cát biến thành bùn ướt, tiếng nước chuyển sang giọng nói của Mẹ vang lên."),
("house_front","NLM","Linh nghe giọng Mẹ gọi từ trong chum, dù Mẹ đang đứng cạnh cô, Nam lập tức kéo cả hai ra xa."),
("house_front","LMO","Ông Tư phát hiện chiếc chum dùng ký ức của Mẹ, tạo ra một phiên bản khác của bà dưới mặt nước."),
("house_front","NLM","Mẹ muốn nhìn lại vào chum để nhớ ra Linh, Nam ngăn bà lại, mỗi lần nhìn, ký ức lại mất thêm."),
("house_front","NLM","Mặt nước vô hình dâng cao tràn khỏi miệng chum, bóng của Linh xuất hiện trên sân, dù cô đứng trong bếp."),
("house_front","NLM","Nam phải chọn: đập vỡ chum giải phóng ký ức của Mẹ, hay giữ nguyên chum ngăn phiên bản dưới nước bước ra."),
("house_front","NLMO","Linh giữ chặt Mẹ, Ông Tư dùng búa đập vỡ chum, nước vô hình tràn ra sân, hàng trăm ký ức vang lên."),
("house_front","NLM","Chiếc chum vỡ thành nhiều mảnh, Mẹ nhớ lại tên Linh, Nam không còn nhớ vì sao cả nhà sợ tiếng nước."),
("house_front","NLMO","Ông Tư nhìn mảnh chum cuối cùng tự rung, hỏi bạn: chôn các mảnh chum, hay đốt chúng trước khi trời sáng?"),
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
