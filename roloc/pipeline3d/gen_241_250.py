#!/usr/bin/env python3
# Convert 241-250 Roloc (ChatGPT scripts from parent handoff)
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
E(241,"Người Nói Cuối Cùng","LUẬT: Người nói cuối cùng trong cuộc trò chuyện sẽ biến mất khỏi tầm nhìn đúng một phút",[
"Nam đang đứng giữa phòng khách bỗng biến mất hoàn toàn, chỉ còn đôi dép nằm ngay ngắn trên sàn nhà lạnh lẽo trước mặt mọi người.",
"Linh đưa tay chạm vào khoảng trống trước mặt mình, bất ngờ nghe tiếng Nam vang lên ngay bên cạnh tai cô rất rõ ràng.",
"Ông Tư giải thích luật Roloc mới: người nói cuối cùng trong mỗi cuộc trò chuyện sẽ biến mất khỏi tầm nhìn đúng một phút.",
"Mẹ định gọi tên Nam nhưng vội che miệng lại, vì nếu lên tiếng cuối cùng, bà cũng có thể biến mất theo con trai.",
"Nam hiện trở lại sau đúng một phút, mặt tái đi vì trong lúc vô hình, cậu nghe thấy tiếng bước chân lạ quanh mình.",
"Linh thử kết thúc câu chuyện bằng một câu ngắn gọn, rồi lập tức biến mất trước mắt cả nhà trong sự hoảng loạn tột độ.",
"Mẹ quỳ xuống gọi tên Linh liên tục, nhưng Ông Tư ngăn lại vì người nói cuối cùng sẽ thành mục tiêu tiếp theo của nó.",
"Linh hiện ra gần cửa bếp nhà mình, run rẩy kể rằng khi vô hình, cô thấy một bóng đen đứng sau lưng Mẹ mình.",
"Cả nhà quay lại phía sau lưng Mẹ, nhưng không thấy ai cả, chỉ nghe tiếng ghế dịch chuyển dù phòng không hề có gió.",
"Ông Tư nhắc lại luật Roloc lần thứ hai, cảnh báo mỗi lần biến mất, người đó sẽ bị bóng đen tiến lại gần hơn nữa.",
"Nam viết chữ lên giấy thay vì nói thành tiếng, nhưng tờ giấy tự lật sang mặt sau, hiện dòng chữ lạ chưa từng viết.",
"Trên giấy xuất hiện dòng chữ hãy nói câu cuối cùng, khiến cả nhà lạnh sống lưng, không ai dám mở miệng nói thêm nữa.",
"Mẹ vô tình thốt lên vì quá sợ hãi, rồi thân thể bà mờ dần, biến mất ngay trước mặt hai con của mình luôn.",
"Nam và Linh im lặng chờ đợi trong lo lắng, nhưng một phút trôi qua mà Mẹ vẫn chưa hiện trở lại như trước nữa.",
"Ông Tư nhắc luật lần thứ ba, nói nếu người biến mất nghe thấy tên mình, thời gian vô hình sẽ kéo dài gấp đôi lên.",
"Tiếng Mẹ vang lên từ trong tủ quần áo tối, nhưng khi mở cửa ra, bên trong chỉ có chiếc khăn của bà mà thôi.",
"Bóng đen xuất hiện phía sau lưng Linh, thì thầm bằng giọng của Mẹ, cố dụ cô trả lời câu cuối cùng trong cuộc trò chuyện.",
"Linh cắn chặt môi không đáp lại tiếng gọi, còn Nam cố tình nói câu cuối để bóng đen chuyển mục tiêu sang chính mình.",
"Nam biến mất khỏi phòng khách ngay lập tức, nhưng đồng thời Mẹ hiện trở lại bên tủ, bóng đen bị kéo lùi vào góc tối.",
"Một phút sau Nam hiện lại bình thường, nhưng cổ tay xuất hiện dấu tay đen. Ai nên nói câu cuối tiếp theo? Comment nhé!"]),
E(242,"Cánh Cửa Chỉ Mở Khi Im Lặng","LUẬT: Cánh cửa chỉ mở khi tất cả mọi người trong nhà cùng im lặng mười giây",[
"Nam kéo mạnh cửa chính nhà mình, nhưng cánh cửa không nhúc nhích chút nào, tiếng khóa vang như có người giữ chặt bên ngoài kia.",
"Linh áp tai vào cánh cửa gỗ lạnh, nghe thấy tiếng thở rất khẽ, giống hệt nhịp thở của chính cô lúc đang hoảng sợ.",
"Ông Tư nói luật Roloc hôm nay: cánh cửa chỉ mở khi tất cả mọi người trong nhà cùng im lặng đúng mười giây liền.",
"Mẹ ra hiệu cho cả nhà ngồi xuống thật yên, cố giữ bình tĩnh nhưng chiếc đồng hồ trên tường bỗng kêu tích tắc lớn hơn.",
"Nam đếm thầm trong đầu từng giây một, đến giây thứ chín thì điện thoại của Linh rung lên trên mặt bàn gỗ trong phòng.",
"Cánh cửa rung mạnh một lần rồi khóa chặt hơn nữa, trên tay nắm xuất hiện dấu vân tay đen ướt lạnh khiến cả nhà rùng mình.",
"Ông Tư nhắc lại luật lần thứ hai: không chỉ tiếng nói, bất kỳ âm thanh nào do con người tạo ra cũng đều bị tính.",
"Mẹ tháo pin đồng hồ treo tường xuống, đặt điện thoại vào trong chăn, chuẩn bị cho lần im lặng thứ hai trong căn phòng tối.",
"Cả nhà nín thở chờ đợi cánh cửa mở, nhưng từ trong bếp vang lên tiếng giọt nước rơi đều đặn xuống chiếc nồi kim loại lớn.",
"Ông Tư lắc đầu trấn an mọi người, nói luật chỉ tính âm thanh do người trong nhà gây ra, không tính tiếng nước hay gió.",
"Nam ra hiệu đếm bằng ngón tay của mình, mọi người cùng im lặng trong khi tay nắm cửa bắt đầu xoay rất chậm rãi từng chút.",
"Linh suýt reo lên vì vui mừng quá đỗi, nhưng kịp che miệng lại; khe cửa hé ra, để lộ hành lang tối đen không bóng người.",
"Mẹ bước tới gần cánh cửa đang hé mở, nhưng tiếng dép chạm sàn khiến cánh cửa lập tức khép lại một nửa ngay trước mặt bà.",
"Ông Tư nhắc luật lần thứ ba: khi cửa đã hé mở, bất kỳ chuyển động gây tiếng động nào cũng khiến nó đóng sập lại ngay.",
"Cả nhà đứng bất động không dám nhúc nhích, nhìn cánh cửa mở từng chút một trong tiếng bản lề rít dài đầy khó chịu vang lên.",
"Khi cửa mở đủ rộng cho người đi qua, một bàn tay đen từ hành lang thò vào, đặt lên vai Linh từ phía sau lưng.",
"Linh hét lên vì quá sợ hãi bất ngờ, khiến cửa đóng sập lại, bàn tay đen biến mất nhưng để lại vết lạnh trên vai cô.",
"Nam nhận ra bóng đen cố tình tạo tiếng động bằng cách làm mọi người hoảng sợ, nên cậu ra hiệu im lặng tuyệt đối lần này.",
"Cánh cửa mở ra lần nữa rất chậm rãi, bóng đen đứng ngay ngưỡng cửa nhưng không bước vào vì cả nhà vẫn giữ im lặng.",
"Khi cửa mở hoàn toàn ra ngoài hành lang, bóng đen tan biến, nhưng lại xuất hiện thêm một cánh cửa giống hệt. Bạn bước qua không?"]),
E(243,"Bước Chân Trên Cầu Thang","LUẬT: Ai bước lên cầu thang phải đếm đúng số bậc, đếm sai sẽ bị giữ lại",[
"Nam nghe tiếng bước chân đi xuống cầu thang lúc nửa đêm, nhưng khi bật đèn lên, bậc thang hoàn toàn trống không, chẳng có ai cả.",
"Linh đứng ở đầu cầu thang nhà mình, đếm được mười ba tiếng bước chân, trong khi nhà chỉ có đúng mười hai bậc thang mà thôi.",
"Ông Tư giải thích luật Roloc hôm nay: ai bước lên cầu thang phải đếm đúng số bậc, nếu đếm sai sẽ bị giữ lại mãi.",
"Mẹ thử bước lên ba bậc thang rồi quay xuống, nhưng khi nhìn lại phía sau, bà vẫn đang đứng ở bậc thứ ba như cũ.",
"Nam nắm tay Mẹ kéo xuống dưới nhà, nhưng cầu thang như dài thêm ra, phía dưới tối đen, không thấy sàn nhà đâu nữa cả.",
"Linh đếm từng bậc khi đi lên cầu thang, đến bậc mười hai thì thấy một cánh cửa lạ xuất hiện trên bức tường trước mặt mình.",
"Ông Tư nhắc lại luật lần thứ hai: cánh cửa thứ mười ba chỉ xuất hiện khi có người đếm thừa một bậc thang trong nhà mình.",
"Mẹ nghe tiếng trẻ con khóc sau cánh cửa lạ kia, giống hệt tiếng Linh khi còn nhỏ bị sốt cao nằm trong phòng ngủ ngày xưa.",
"Linh vội giữ tay Mẹ lại thật chặt, nói rằng cô đang đứng ngay bên cạnh, tiếng khóc kia chỉ là cái bẫy của bóng đen.",
"Nam bước xuống cầu thang, đếm ngược từng bậc một, nhưng đến số một, cậu lại thấy mình ở đầu cầu thang như lúc ban đầu.",
"Ông Tư nhắc luật lần thứ ba: muốn thoát ra ngoài, cả nhà phải cùng đếm thành tiếng, bước đúng nhịp với nhau từng bậc một.",
"Bốn người nắm tay nhau bước xuống cầu thang, cùng đếm rõ từng bậc trong lúc tiếng bước chân lạ đi theo phía sau lưng họ mãi.",
"Đến bậc thứ sáu của cầu thang nhà, đèn cầu thang tắt phụt tối om, nhưng cả nhà vẫn tiếp tục đếm để không phá vỡ luật.",
"Một bàn tay lạnh nắm lấy cổ chân Nam ở bậc thứ mười, cố kéo cậu ngã xuống phía sau cầu thang tối đen đầy nguy hiểm.",
"Mẹ siết chặt tay Nam trong tay mình, tiếp tục đếm từng bậc, không để nỗi sợ làm cả nhà mất nhịp bước chân đang đi xuống.",
"Khi đếm đến mười hai bậc thang cuối, sàn nhà hiện ra dưới chân họ, nhưng tiếng bước thứ mười ba vẫn vang lên phía trên cao.",
"Cánh cửa lạ trên tường mở ra từ từ, một bóng người giống hệt Nam đứng ở đầu cầu thang, gọi tên Linh rất rõ ràng luôn.",
"Linh suýt bước lên cầu thang theo tiếng gọi, nhưng Nam giữ chặt tay cô, Ông Tư đóng sập cửa cầu thang bằng chiếc ghế gỗ.",
"Tiếng bước chân lạ biến mất hoàn toàn khỏi nhà, cầu thang trở lại bình thường, nhưng bậc mười ba vô hình còn in dấu chân ướt lạnh.",
"Sáng hôm sau, Nam phát hiện dấu chân mới dẫn từ cầu thang đến trước cửa phòng ngủ Linh. Bạn đếm tiếp hay chạy xuống? Comment nhé!"]),
E(244,"Chỉ Được Cầm Một Món","LUẬT: Mỗi người chỉ được cầm đúng một vật, cầm món thứ hai sẽ đánh rơi món đầu",[
"Nam cầm điện thoại và ly nước cùng lúc trên tay, bất ngờ cả hai vật rơi xuống sàn dù tay cậu không hề buông ra chút nào.",
"Linh nhặt điện thoại lên khỏi mặt ghế, nhưng khi chạm vào chìa khóa nhà, điện thoại lập tức trượt khỏi tay cô rơi xuống ghế bên cạnh.",
"Ông Tư nói luật Roloc hôm nay: mỗi người chỉ được cầm đúng một vật; cầm món thứ hai sẽ đánh rơi món đầu tiên trên tay.",
"Mẹ cầm khăn lau trong tay mình, định lấy thêm cây chổi quét nhà, nhưng chiếc khăn tự rơi xuống chân bà như bị ai kéo mạnh.",
"Nam thử đeo ba lô lên vai mình, rồi cầm đèn pin trên tay, nhưng ba lô tuột khỏi vai, rơi mạnh xuống nền nhà lạnh lẽo luôn.",
"Linh chọn cầm đèn pin để soi đường đi phía trước, còn Nam giữ chìa khóa mở cửa kho chứa đồ cứu hộ của cả gia đình mình.",
"Ông Tư nhắc lại luật lần thứ hai: nếu một người chạm vào vật người khác đang cầm, cả hai đều sẽ đánh rơi vật trên tay mình.",
"Mẹ cầm hộp thuốc trong tay, đi sau cùng cả nhà, nhưng tiếng động lạ trong bếp khiến bà giật mình quay đầu lại phía sau lưng mình.",
"Nam mở cửa kho chứa đồ trong nhà, bên trong tối đen, mùi ẩm mốc nồng nặc, chiếc thang bị đổ chắn ngang lối đi vào bên trong.",
"Linh đặt đèn pin xuống sàn nhà tối, để đỡ chiếc thang bị đổ, nhưng bóng tối bao trùm, tiếng bước chân vang lên gần đó rất rõ.",
"Ông Tư cầm đèn pin thay cho Linh, nhắc luật lần thứ ba: vật bị đặt xuống quá lâu sẽ tự di chuyển khỏi vị trí ban đầu.",
"Chiếc chìa khóa Nam vừa đặt trên bàn gỗ biến mất, rồi xuất hiện trong chiếc giày ở góc phòng tối của căn nhà mình đang ở.",
"Mẹ muốn nhặt chìa khóa lên khỏi chiếc giày, nhưng đang cầm hộp thuốc, nên phải đặt hộp xuống, lập tức nghe tiếng nắp hộp mở ra.",
"Viên thuốc lăn ra sàn nhà lạnh lẽo, xếp thành hình mũi tên chỉ về phía tủ lạnh đang rung nhẹ trong góc bếp của gia đình mình.",
"Nam cầm chìa khóa, Linh cầm đèn pin, Mẹ cầm hộp thuốc, Ông Tư giữ tay nắm cửa để cả nhà cùng tiến lên phía trước thật chậm.",
"Tủ lạnh trong bếp mở ra từ từ, bên trong không có thức ăn mà chỉ có một chiếc hộp gỗ nhỏ khóa chặt bằng dây đen bí ẩn.",
"Linh muốn cầm hộp gỗ lên tay mình, nhưng đang cầm đèn pin; nếu buông đèn xuống, bóng đen phía sau sẽ tiến lại gần cả nhà hơn.",
"Nam đặt chìa khóa xuống sàn nhà, nhanh tay cầm hộp gỗ lên, Mẹ dùng hộp thuốc chặn cánh cửa tủ lạnh đang đóng sập lại phía sau.",
"Bên trong hộp là tờ giấy ghi luật đã được giữ, rồi mọi vật trong nhà trở lại bình thường như chưa từng xảy ra chuyện gì cả.",
"Nhưng khi Nam quay lại phía sau lưng mình, chiếc chìa khóa đã biến thành chìa khóa đen chưa từng thấy. Linh giữ đèn hay cầm hộp?"]),
E(245,"Người Đứng Gần Nhất","LUẬT: Người đứng gần nhất sẽ bị dính chặt với nhau đến khi có người khác chen vào giữa",[
"Nam đứng cạnh Linh trong phòng khách nhà mình, bất ngờ cả hai bị kéo sát vào nhau như có lực vô hình giữ chặt không buông ra.",
"Linh cố lùi lại phía sau lưng mình, nhưng khoảng cách giữa hai người không thay đổi, dù chân cô vẫn đang di chuyển trên sàn nhà lạnh.",
"Ông Tư giải thích luật Roloc hôm nay: người đứng gần nhất sẽ bị dính chặt với nhau đến khi có người khác chen vào giữa hai người.",
"Mẹ bước vào giữa Nam và Linh đang dính chặt, lập tức hai anh em tách ra nhưng Mẹ lại bị dính chặt với Nam không rời.",
"Nam đi về phía bếp trong nhà mình, Mẹ bị kéo theo từng bước một dù bà cố đứng yên tại chỗ không muốn di chuyển chút nào.",
"Linh đứng gần Ông Tư để thử tách Mẹ ra khỏi Nam, nhưng Ông Tư lại bị kéo sát vào Linh không rời khỏi cô bé nữa.",
"Ông Tư nhắc lại luật lần thứ hai: nếu hai người bị dính quá lâu với nhau, họ sẽ bắt đầu nghe thấy suy nghĩ của nhau rõ ràng.",
"Mẹ nghe thấy tiếng Nam nghĩ về chiếc chìa khóa đen bí ẩn, dù cậu không hề mở miệng nói lời nào với bất kỳ ai trong nhà.",
"Nam giật mình vì Mẹ biết bí mật của mình, còn từ góc phòng tối vang lên tiếng cười khẽ của bóng đen đang ẩn nấp đâu đó.",
"Linh cố nghĩ về một bài hát vui vẻ để che giấu nỗi sợ trong lòng, nhưng Ông Tư nghe thấy, bắt đầu hát theo cô bé luôn.",
"Ông Tư nhắc luật lần thứ ba: muốn phá liên kết dính chặt này, cả bốn người phải đứng thành vòng tròn, cùng bước lùi ra phía sau.",
"Cả nhà nắm tay thành vòng tròn trong phòng khách, chuẩn bị bước lùi theo tiếng đếm của Ông Tư đang đứng giữa vòng tròn cùng mọi người.",
"Khi đếm đến ba tiếng đếm cuối cùng, đèn tắt phụt tối om, một bàn tay lạnh chen vào giữa Nam và Linh đang nắm tay nhau.",
"Nam cố giữ chặt tay Linh trong tay mình, nhưng bàn tay lạ kéo cô về phía bóng tối ở góc phòng khách nhà mình rất mạnh mẽ.",
"Mẹ bước lên một bước về phía trước, trở thành người gần Linh nhất lúc này, khiến bàn tay đen bị đẩy ra khỏi vòng tròn gia đình.",
"Vòng tròn khép lại hoàn toàn quanh cả nhà, cả bốn người cùng bước lùi, lực dính biến mất trong tiếng rít dài vang khắp phòng khách tối.",
"Bóng đen xuất hiện ngay sau lưng Nam, đứng gần cậu hơn bất kỳ ai khác, bắt đầu dính chặt vào cậu không chịu buông ra nữa luôn.",
"Linh lao tới chen vào giữa Nam và bóng đen đáng sợ, chấp nhận bị dính với Nam để cứu anh trai mình khỏi bóng đen kia.",
"Bóng đen bị tách khỏi Nam hoàn toàn, tan vào bức tường phòng khách, hai anh em ngã xuống sàn trong sự mệt mỏi sau trận chiến dài.",
"Nam nhìn xuống cổ tay của Linh, thấy dấu tay đen đã chuyển sang tay cô. Bóng đen đứng gần bạn, bạn gọi ai chen vào?"]),
E(246,"Chiếc Ghế Bị Chiếm","LUẬT: Chiếc ghế trống quá lâu sẽ bị một vị khách vô hình chiếm chỗ ngồi",[
"Nam kéo ghế ăn ra khỏi bàn ăn nhà mình, nhưng chiếc ghế tự trượt về chỗ cũ, như có người vô hình đang ngồi giữ chặt nó.",
"Linh đặt tay lên lưng ghế ăn gỗ, cảm thấy hơi ấm rõ rệt trên bề mặt, giống như ai đó vừa ngồi dậy khỏi chiếc ghế đó xong.",
"Ông Tư nói luật Roloc hôm nay: chiếc ghế trống quá lâu trong nhà sẽ bị một vị khách vô hình chiếm chỗ ngồi của nó luôn.",
"Mẹ định ngồi xuống ghế của mình bên bàn ăn, nhưng bị đẩy nhẹ ra sau, chiếc đĩa trên bàn cũng tự dịch chuyển sang một bên khác.",
"Nam đếm số ghế quanh bàn ăn gia đình, phát hiện có năm chiếc ghế tất cả, trong khi nhà chỉ có đúng bốn người mà thôi nhé.",
"Linh nhìn thấy dấu lõm trên đệm ghế thứ năm bên bàn, như thể một người nặng đang ngồi bất động ở đó nhìn cả nhà mình ăn.",
"Ông Tư nhắc lại luật lần thứ hai: nếu mọi người cùng nhìn vào ghế bị chiếm chỗ, vị khách vô hình sẽ hiện hình rõ hơn nữa đấy.",
"Mẹ cố dọn bữa ăn bình thường cho cả nhà, nhưng chiếc muỗng ở ghế trống tự nâng lên rồi rơi xuống bàn ăn kêu leng keng rất rõ.",
"Nam đặt một chiếc khăn lên ghế trống bên bàn để đánh dấu vị trí, nhưng khăn bị gấp lại ngay ngắn chỉ trong vài giây ngắn ngủi.",
"Linh nghe tiếng thở phát ra từ ghế thứ năm bên bàn ăn, nhịp thở chậm, nặng như người đang ngủ say ngay cạnh cả nhà mình luôn.",
"Ông Tư nhắc luật lần thứ ba: muốn đuổi vị khách vô hình đi, phải mời nó rời đi trước khi bữa ăn của gia đình kết thúc hẳn.",
"Mẹ đặt thêm một chén cơm trước ghế trống bên bàn, nhẹ nhàng nói lời mời như với một vị khách thật sự đang ngồi ăn cùng nhà.",
"Chén cơm trước ghế trống tự vơi đi một nửa rất nhanh, nhưng không ai nhìn thấy muỗng di chuyển hay nghe tiếng nhai cơm nào cả luôn.",
"Linh run tay làm rơi đũa xuống sàn nhà, cúi xuống nhặt đũa lên thì thấy đôi chân đen đang ngồi dưới gầm bàn ăn gia đình mình.",
"Cả nhà đứng bật dậy khỏi bàn ăn ngay lập tức, chiếc ghế thứ năm kêu kẽo kẹt như vị khách cũng vừa đứng lên theo họ vậy đó.",
"Bóng người mờ hiện ra bên bàn ăn gia đình, cao lớn, cúi đầu nhìn thẳng vào chiếc ghế của Mẹ đang để trống bên cạnh bàn ăn.",
"Bóng người kéo ghế của Mẹ về phía mình rất mạnh, còn Nam vội giữ chặt lưng ghế để ngăn nó chiếm thêm một chỗ ngồi nữa luôn.",
"Linh mở cửa chính nhà mình ra ngoài sân, đặt chiếc ghế thứ năm ra ngoài hiên nhà, mời vị khách rời đi theo đúng luật Roloc hôm nay.",
"Bóng người bước ra cửa chính nhà mình, chiếc ghế thứ năm biến mất hoàn toàn, căn bếp trở lại yên tĩnh như chưa từng có chuyện gì xảy ra.",
"Nhưng sáng hôm sau, trước cửa nhà xuất hiện một chiếc ghế nhỏ hơn, trên ghế có tờ giấy ghi tên Linh. Bạn ngồi thử hay mời đi?"]),
E(247,"Không Được Nhìn Ra Cửa Sổ","LUẬT: Ai nhìn ra cửa sổ sau mười giờ đêm sẽ bị người bên ngoài ghi nhớ khuôn mặt",[
"Nam kéo rèm cửa sổ phòng khách nhà mình, thấy một người đứng ngoài sân tối, mặt áp sát vào kính nhìn vào trong nhà rất đáng sợ.",
"Linh chạy tới cửa sổ xem thử bên ngoài, nhưng người đó biến mất hoàn toàn, chỉ còn dấu tay ướt in rõ trên mặt kính lạnh lẽo thôi.",
"Ông Tư giải thích luật Roloc hôm nay: ai nhìn ra cửa sổ sau mười giờ đêm sẽ bị người bên ngoài ghi nhớ khuôn mặt của mình mãi.",
"Mẹ vội kéo rèm cửa sổ lại thật kín, tắt đèn phòng khách tối om, dặn cả nhà không được đến gần bất kỳ cửa sổ nào trong nhà.",
"Tiếng gõ nhẹ vang lên trên kính cửa sổ phòng khách, ba tiếng đều đặn như ai đó đang gọi Nam từ ngoài sân tối đen phía ngoài.",
"Linh nghe tiếng gõ chuyển sang cửa sổ phòng ngủ của mình, dù bên ngoài không có lối đi hay ban công nào dẫn tới cửa sổ đó cả.",
"Ông Tư nhắc lại luật lần thứ hai: người bên ngoài chỉ di chuyển được khi có ai đó nhìn về phía cửa sổ trong nhà mình mà thôi.",
"Mẹ quay lưng lại với cửa sổ phòng khách, ôm chặt Linh vào lòng mình, cố không để con gái nhìn thấy bóng người ngoài kính cửa sổ kia.",
"Nam dùng điện thoại quay lại phía sau lưng mình, nhưng màn hình hiện khuôn mặt trắng bệch đứng ngay trong phòng khách cùng cả nhà mình luôn rồi.",
"Cả nhà hoảng loạn lùi vào góc phòng khách tối, trong khi tiếng gõ vang lên từ mọi cửa sổ trong nhà cùng một lúc rất đáng sợ luôn.",
"Ông Tư nhắc luật lần thứ ba: muốn đuổi chúng đi khỏi nhà, phải che kín mọi cửa sổ trước khi tiếng gõ thứ mười vang lên ngoài kia.",
"Nam và Linh dùng chăn che cửa sổ phòng khách thật kín, Mẹ dùng khăn che cửa sổ bếp bằng đôi tay run rẩy vì quá sợ hãi luôn.",
"Tiếng gõ thứ bảy vang lên ngoài cửa sổ phòng ngủ, tấm rèm tự mở ra dù cửa sổ đã khóa chặt từ bên trong phòng ngủ của Linh.",
"Linh nhắm mắt bước tới kéo rèm cửa sổ lại, nhưng một bàn tay lạnh từ ngoài kính chạm vào tay cô qua lớp vải rèm mỏng manh kia.",
"Mẹ kéo Linh ra khỏi cửa sổ phòng ngủ, dùng ghế chặn rèm lại thật chặt, Ông Tư đếm số tiếng gõ còn lại trong bóng tối căn nhà.",
"Tiếng gõ thứ mười vang lên rất khẽ ngoài cửa sổ, rồi mọi cửa sổ trong nhà cùng rung mạnh như sắp vỡ tung ra thành từng mảnh nhỏ.",
"Khuôn mặt trắng xuất hiện sau rèm phòng khách nhà mình, ép sát vào vải rèm mỏng, thì thầm gọi tên Nam liên tục không ngừng nghỉ chút nào luôn.",
"Nam không mở rèm cửa sổ ra nhìn nữa, quay lưng lại phía cửa sổ, cùng cả nhà ngồi quay mặt vào tường cho đến khi trời sáng hẳn.",
"Khi ánh nắng lọt qua khe rèm cửa sổ phòng khách, tiếng gõ biến mất hoàn toàn, nhưng dấu tay trên kính vẫn còn nguyên vẹn như cũ luôn.",
"Linh mở rèm cửa sổ ra ngoài sân nhà, thấy hàng chục dấu chân dẫn đến từng cửa sổ. Nghe gõ cửa sổ nửa đêm, bạn dám nhìn không?"]),
E(248,"Người Chạm Vào Tường","LUẬT: Ai chạm vào tường sẽ để lại dấu tay, và dấu tay đó sẽ tự di chuyển",[
"Nam chống tay vào tường hành lang nhà mình, cảm thấy bức tường mềm nhũn như da người thật, còn ấm lên dưới lòng bàn tay của cậu bé.",
"Linh chạm nhẹ vào bức tường hành lang lạnh lẽo, lập tức nghe tiếng tim đập phát ra từ bên trong lớp gạch lạnh của bức tường nhà mình.",
"Ông Tư nói luật Roloc hôm nay: ai chạm vào tường trong nhà sẽ để lại dấu tay, và dấu tay đó sẽ tự di chuyển khắp nơi.",
"Mẹ nhìn thấy dấu tay của Nam trên tường hành lang bắt đầu bò chậm về phía cửa phòng ngủ của Linh ở cuối hành lang nhà mình luôn.",
"Nam cố lau dấu tay trên tường bằng khăn ướt thật kỹ, nhưng dấu tay càng hiện rõ hơn, thêm nhiều ngón tay hơn bình thường rất đáng sợ.",
"Linh phát hiện dấu tay của mình xuất hiện trên trần nhà phòng khách, dù cô chưa từng chạm tay lên trần nhà cao như vậy bao giờ cả.",
"Ông Tư nhắc lại luật lần thứ hai: mỗi dấu tay trên tường nhà sẽ tìm đến phòng của người đã tạo ra nó trong đêm nay luôn.",
"Mẹ dùng sơn che dấu tay trên tường hành lang nhà mình, nhưng lớp sơn phồng lên như có thứ gì đang đẩy từ bên trong bức tường ra.",
"Tiếng cào vang lên từ bên trong bức tường hành lang, di chuyển từ phòng khách về phía phòng ngủ của Nam ở cuối hành lang tối đen kia.",
"Linh áp tai vào bức tường hành lang lạnh, nghe tiếng thì thầm gọi tên mình rất rõ, giọng nói giống hệt giọng của Mẹ trong nhà mình.",
"Ông Tư nhắc luật lần thứ ba: nếu dấu tay chạm được vào tay nắm cửa phòng, cánh cửa sẽ tự mở ra cho thứ bên trong tường.",
"Nam dán giấy kín lên tường hành lang nhà mình thật kỹ, nhưng dấu tay đen vẫn hiện xuyên qua lớp giấy trắng mỏng manh dán trên tường kia.",
"Mẹ đặt tủ gỗ chắn trước cửa phòng Linh thật chặt, trong khi dấu tay trên trần nhà bò xuống phía trên tủ gỗ chắn cửa phòng ngủ.",
"Linh đứng trong phòng ngủ của mình một mình, nghe tiếng móng tay cào nhẹ bên ngoài cửa dù hành lang không có ai đứng đó cả luôn nhé.",
"Ông Tư bảo Nam chạm tay vào bức tường đối diện hành lang để tạo dấu tay mới, dụ dấu tay cũ đổi hướng đi nơi khác ngay lập tức.",
"Dấu tay đen quay ngược lại hành lang nhà mình, bò về phía Nam trong khi tiếng tim đập trong tường nhanh dần lên rất đáng sợ luôn rồi.",
"Dấu tay chạm vào tay Nam đang đứng giữa hành lang, kéo cậu áp sát vào bức tường, như muốn kéo cậu vào bên trong tường nhà mình.",
"Linh và Mẹ nắm chặt tay Nam kéo lại phía sau thật mạnh, Ông Tư dùng búa gõ mạnh vào tường để phá nhịp tim đập bên trong.",
"Bức tường hành lang nứt ra một vệt dài sâu hoắm, dấu tay biến mất hoàn toàn, Nam ngã xuống sàn với bàn tay lạnh buốt như băng giá.",
"Trong vết nứt trên tường hành lang nhà mình, Linh nhìn thấy một con mắt đang mở ra. Dấu tay tự bò, bạn lau đi hay bỏ chạy?"]),
E(249,"Tiếng Vỗ Tay Thứ Ba","LUẬT: Nếu nghe đủ ba tiếng vỗ tay, người nghe sẽ bị gọi tên trong bóng tối",[
"Nam nghe tiếng vỗ tay vang lên trong phòng khách trống không một bóng người, hai tiếng rõ ràng nhưng không thấy bất kỳ ai đứng đó cả luôn.",
"Linh bước vào phòng khách nhà mình ngay sau đó, tiếng vỗ tay thứ ba vang lên ngay sau lưng cô, sát đến mức làm cô giật mình sợ.",
"Ông Tư giải thích luật Roloc hôm nay: nếu nghe đủ ba tiếng vỗ tay trong nhà, người nghe sẽ bị gọi tên trong bóng tối đáng sợ kia.",
"Mẹ bịt tai Linh lại thật chặt bằng hai tay, kéo cô vào bếp nhà mình, nhưng tiếng vỗ tay vẫn vang lên từ trong tủ chén bếp.",
"Nam mở tủ chén trong bếp nhà mình ra xem, bên trong chỉ có bát đĩa xếp ngay ngắn, nhưng một chiếc đĩa đang rung như vừa bị chạm.",
"Linh nghe tiếng vỗ tay thứ nhất từ phòng ngủ của mình, thứ hai từ hành lang tối, rồi mọi thứ im bặt đáng sợ trong căn nhà yên tĩnh.",
"Ông Tư nhắc lại luật lần thứ hai: tiếng vỗ tay chỉ đếm khi người nghe đang đứng một mình trong phòng tối của căn nhà mình mà thôi.",
"Cả nhà đứng sát nhau trong phòng khách nhà mình, nắm tay nhau thật chặt để không ai bị tách ra khỏi nhóm người thân yêu của mình nữa.",
"Đèn phòng khách tắt phụt tối om hoàn toàn, trong bóng tối vang lên tiếng vỗ tay thứ nhất ngay giữa vòng tròn của cả nhà đang đứng đó.",
"Linh siết chặt tay Mẹ trong tay mình thật mạnh, tiếng vỗ tay thứ hai vang lên từ phía sau ghế sofa trống không trong phòng khách tối đen.",
"Ông Tư nhắc luật lần thứ ba: muốn ngăn tiếng vỗ tay cuối cùng vang lên, mọi người phải cùng vỗ tay một nhịp thật lớn cùng lúc với nhau.",
"Cả nhà cùng vỗ tay một lần thật mạnh trong phòng khách, âm thanh vang khắp phòng, tiếng vỗ tay lạ lập tức biến mất hoàn toàn khỏi căn nhà.",
"Nhưng từ trên trần nhà phòng khách tối om vang lên tiếng vỗ tay thứ ba, chậm rãi, rõ ràng hơn tất cả những tiếng vỗ tay trước đó nữa.",
"Một giọng nói trầm gọi tên Linh từ góc phòng tối đen, khiến cô run rẩy nép sát vào Mẹ đang đứng bên cạnh mình trong phòng khách.",
"Linh không trả lời giọng nói trầm kia chút nào, còn Nam đứng chắn trước em gái mình, nhìn thẳng vào bóng tối trước mặt đầy quyết tâm bảo vệ.",
"Tiếng vỗ tay vang lên quanh Nam đang đứng giữa phòng khách, từng tiếng một như có nhiều người vô hình đang đứng vây quanh cậu bé đáng thương kia.",
"Bóng đen hiện ra sau lưng Nam trong phòng khách tối, giơ hai bàn tay lên cao, chuẩn bị vỗ tiếng cuối cùng ngay bên tai cậu bé luôn.",
"Mẹ và Linh cùng vỗ tay thật mạnh trong phòng khách, Ông Tư gõ gậy xuống sàn tạo tiếng động lớn phá vỡ nhịp vỗ của bóng đen kia.",
"Bóng đen tan biến hoàn toàn khỏi phòng khách nhà mình, đèn sáng trở lại bình thường, nhưng trên tường xuất hiện nhiều dấu bàn tay đen chồng lên nhau.",
"Đêm hôm sau, Linh nghe hai tiếng vỗ tay từ phòng Nam, rồi im lặng chờ tiếng thứ ba. Bạn làm gì trước tiếng thứ ba? Comment nhé!"]),
E(250,"Căn Phòng Không Có Lối Ra","LUẬT: Căn phòng không có lối ra sẽ mở cửa khi mọi người thừa nhận nỗi sợ thật nhất",[
"Nam mở cửa phòng ngủ nhà mình, bước vào trong phòng tối, nhưng khi quay lại phía sau, cánh cửa đã biến mất hoàn toàn khỏi bức tường trống.",
"Linh đứng trong phòng ngủ cùng Nam anh trai mình, nhìn quanh chỉ thấy bốn bức tường trống, một chiếc đồng hồ treo ngược trên tường phòng ngủ kia.",
"Ông Tư nói qua điện thoại luật Roloc cuối cùng: căn phòng không có lối ra sẽ mở cửa khi mọi người thừa nhận nỗi sợ thật nhất của mình.",
"Mẹ ở ngoài hành lang nhà mình gõ vào bức tường phòng ngủ, tiếng gõ vang lên từ mọi phía khiến Nam và Linh không biết hướng nào nữa.",
"Nam thử nói mình sợ bóng tối trong phòng ngủ, nhưng bức tường không thay đổi chút nào, đồng hồ bắt đầu chạy ngược nhanh hơn rất nhiều luôn rồi.",
"Linh thừa nhận cô sợ bị bỏ lại một mình trong bóng tối, lập tức một khe sáng nhỏ xuất hiện trên bức tường trước mặt hai anh em mình.",
"Ông Tư nhắc lại luật lần thứ hai: mỗi người phải nói đúng nỗi sợ thật nhất của mình, không được nói điều mình nghĩ là đúng đâu nhé.",
"Nam im lặng rất lâu trong phòng ngủ tối, rồi thừa nhận cậu sợ không bảo vệ được Linh và Mẹ khi bóng đen đến nhà mình nữa luôn.",
"Khe sáng trên bức tường phòng ngủ rộng thêm ra nhiều, nhưng một bóng đen đứng chắn phía sau khe sáng, không cho họ đi qua lối ra.",
"Mẹ ở ngoài hành lang cũng thừa nhận bà sợ mất hai con của mình, tiếng nói của bà vang rõ qua bức tường lạnh lẽo phòng ngủ kia.",
"Ông Tư nhắc luật lần thứ ba: người cuối cùng phải thừa nhận nỗi sợ của mình trước khi đồng hồ chạy ngược về số không trong phòng ngủ này.",
"Đồng hồ trên tường phòng ngủ chỉ còn một phút nữa thôi, kim giây quay ngược nhanh dần, căn phòng bắt đầu thu hẹp lại quanh hai anh em mình.",
"Linh nắm chặt tay Nam trong phòng ngủ tối, hai anh em lùi vào giữa phòng trong khi các bức tường tiến lại gần hơn rất đáng sợ luôn.",
"Ông Tư thừa nhận ông sợ mình là người đã mang luật Roloc vào ngôi nhà này từ nhiều năm trước, khi ông còn trẻ tuổi hơn bây giờ.",
"Bức tường phòng ngủ rung mạnh dữ dội không ngừng, khe sáng mở thành một cánh cửa thật, nhưng bóng đen vẫn đứng chắn ngay ngưỡng cửa ra vào.",
"Mẹ mở cửa phòng ngủ từ phía ngoài hành lang, đưa tay vào trong phòng tối, nắm chặt tay Linh kéo cô ra khỏi căn phòng tối đáng sợ.",
"Bóng đen kéo chân Nam lại trong phòng ngủ tối, căn phòng thu hẹp nhanh hơn nữa, đồng hồ chỉ còn mười giây cuối cùng trên bức tường kia.",
"Linh quay lại nắm tay Nam thật chặt trong phòng tối, Mẹ và Ông Tư cùng kéo mạnh, cả nhà ngã ra hành lang khi cửa đóng sập.",
"Căn phòng ngủ biến mất hoàn toàn khỏi ngôi nhà mình, chỉ còn bức tường trống với chiếc đồng hồ dừng lại đúng một giây trước số không kia.",
"Nam nhìn thấy trên tường hiện dòng chữ mới về luật tiếp theo bắt đầu. Căn phòng hỏi nỗi sợ thật nhất, bạn có dám nói ra không?"]),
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
      "chars":chars,"autoShots":True,"shotLen":1.6,"pad":0.65 if eid==241 else 0.5,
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
