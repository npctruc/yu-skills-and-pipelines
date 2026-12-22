#!/usr/bin/env python3
# Fix 061-070: shorten narration to 25-27 words/scene (was 171-200s, >180s Shorts cap)
# Keeps env/chars/subtitle/sfx; normalizes speakers to Nam/Linh/Mẹ/Ông Tư (+NPC phụ Mi/Mai/Tí),
# ensures all 4 main cast appear in every episode.
import json, os, copy
ROOT = os.path.dirname(os.path.abspath(__file__))
PAD = {1:"Thật lạ!",2:"Thật kỳ lạ.",3:"Cả hai sững sờ.",4:"Không ai dám nói gì.",
       5:"Cả nhà nhìn nhau đầy lo lắng.",6:"Không khí bỗng nặng trĩu đến khó thở."}
POS4 = [(-1.6,-3.4,0.3),(1.6,-3.4,-0.3),(-1.6,-3.4,0.3),(1.6,-3.4,-0.3)]

NARR = {
"061":[
'Nam: "Linh! Chân tớ dính chặt xuống đường, không bước được nữa rồi!" Linh kéo tay Nam nhưng bàn chân cậu vẫn không nhúc nhích chút nào.',
'Ông Tư chạy đến, chỉ những dấu chân đỏ hiện dần sau lưng Nam: "Đừng bước nữa! Cháu chỉ còn đúng một bước cuối cùng thôi!"',
'Ông Tư: "Cứ bước thứ mười ba chạm đất, một bước tương lai của cháu biến mất. Hết bước, cháu không tiến lên được nữa đâu!"',
'Linh: "Vậy cứ đứng yên là được!" Nam giơ ngón tay cái ăn mừng, hai đứa đứng bất động giữa phố như hai bức tượng đá.',
'Linh: "Nhưng nếu phải chạy khỏi đây thì sao?" Một vết nứt bỗng xuất hiện dưới chân Nam, bò dần về phía Linh đang đứng kia.',
'Nam: "Tớ thử bước một bước nhé!" Linh: "Khoan, cậu đã đi mười hai bước rồi!" Vòng tròn đỏ hiện ngay dưới chân Nam rồi.',
'Nam: "Á! Chân tớ bị khóa rồi!" Bàn chân phát sáng đỏ, những dấu chân phía trước biến mất từng cái một trước mắt Linh.',
'Linh: "Ông ơi, có cách nào phá luật không?" Ông Tư: "Có, nhưng người khác sẽ phải trả giá thay cho cháu đấy."',
'Ông Tư: "Bước lùi không bị tính, nhưng mỗi bước lùi của cháu khiến một người khác mất một bước tiến của họ."',
'Nam: "Tớ không thể cứu mình bằng cách làm hại người khác!" Linh: "Vậy cậu định làm gì bây giờ hả Nam?"',
'Linh: "Khoan! Nếu tớ bước thay cậu thì sao?" Nam: "Không! Tớ không muốn cậu gặp chuyện vì tớ đâu Linh!"',
'Linh: "Tớ chưa dùng hết mười ba bước, tớ sẽ thử tìm cách!" Cô đi mười hai bước rồi dừng ngay trước mặt Nam.',
'Linh bước ngang một bước, vòng đỏ hiện ra nhưng không khóa chân cô: "Bước ngang hình như không bị tính đâu Nam!"',
'Nam: "Cậu tìm được cách rồi!" Linh nhìn xuống tay mình, một dấu chân của Nam bỗng xuất hiện trên đó thật kỳ lạ.',
'Ông Tư: "Bước ngang vẫn tính nếu cháu đang tiến về phía trước!" Vòng tròn đỏ lan rộng dần dưới chân Linh đang đứng.',
'Nam nắm tay Linh, hai đứa đứng song song: "Nếu không bước một mình được, tớ sẽ bước cùng cậu, Linh à!"',
'Nam: "Cùng lùi một bước, chia sẻ nó thì không ai phải mất bước tiến!" Hai dấu chân nhập thành một duy nhất.',
'Ông Tư: "Hai đứa phá được giới hạn rồi! Luật không biết ai phải trả giá!" Dấu chân đỏ hóa thành màu xanh lá.',
'Mẹ chạy đến ôm hai đứa, Ông Tư vẫn đứng yên mỉm cười: "Ta đã dùng hết bước chân từ lâu rồi các cháu."',
'Nam và Linh nắm tay Ông Tư cùng bước đi: "Nếu là bạn, bạn có dám lùi một bước để cứu người khác không?"',
],
"062":[
'Nam đứng trước cửa xe, phía sau là căn phòng cũ cậu cố quên: "Sao xe lại đưa tớ về đúng nơi này vậy?!"',
'Ông Tư đưa Nam chiếc vé trắng chỉ ghi số không sáu hai: "Mua vé đi cháu, đừng hỏi điểm đến làm gì."',
'Ông Tư: "Ai cầm vé trắng sẽ đến nơi mình muốn nhất nhưng luôn né tránh. Xé vé sớm, cháu mắc kẹt giữa hai nơi!"',
'Linh: "Tớ muốn tới nơi có đồ ăn ngon!" Nam: "Tớ muốn tới siêu thị!" Hai đứa cười, mỗi người cầm một vé.',
'Ông Tư: "Xe đến rồi, nhớ ngồi yên cho đến khi xe dừng hẳn nhé." Nam và Linh bước lên xe, cửa khép lại.',
'Linh: "Ủa, sao xe chạy mà cảnh vật không thay đổi?" Cùng một chiếc ghế ở bến xe cứ lặp lại ngoài cửa sổ.',
'Nam: "Linh, nhìn vé của tớ đi, nó đang hiện chữ!" Trên vé hiện dòng chữ: nơi bạn không muốn nhớ lại.',
'Linh nắm chặt vé, nhìn xuống sàn xe: "Vé của tớ ghi nơi tớ từng bỏ đi. Đừng nói là thật nhé..."',
'Nam lao đến kéo cửa xe nhưng cửa không mở: "Tớ muốn xuống! Tớ không thể tới nơi đó được đâu Linh!"',
'Nam đưa hai tay định xé vé, Linh giữ chặt lại: "Ông Tư đã cảnh báo rồi, xé là mắc kẹt đấy Nam!"',
'Linh đưa tay về phía chiếc vé của Nam: "Khoan! Nếu không xé mà đổi người cầm vé thì sao hả?"',
'Linh cầm vé của Nam, dòng chữ bắt đầu biến đổi: "Tớ nhận vé này, nhưng tớ phải nói điều tớ sợ nhất."',
'Linh: "Điều tớ sợ nhất là một ngày cậu sẽ không còn nhớ tớ." Vé đổi màu hồng, hiện hình hai đứa cạnh nhau.',
'Nam nắm tay Linh, cả hai cùng nhìn tấm vé: "Cậu không cần nói điều đó để cứu tớ đâu Linh à."',
'Nam lấy lại vé, viết thêm tên Linh lên mặt sau: "Nếu điểm đến là điều muốn giữ, tớ cũng được chọn!"',
'Nam: "Tớ không cần quay về quá khứ, tớ muốn đi tiếp cùng cậu!" Vé trắng chuyển xanh, cửa xe lóe ánh sáng.',
'Linh: "Xe đang dừng nhưng cửa vẫn chưa mở!" Hai đứa giữ chặt vé, chiếc xe rung lắc rồi chậm dần lại.',
'Ông Tư: "Hai cháu đã chọn được điểm đến rồi." Cửa mở, ánh sáng ban ngày chiếu vào, hai đứa bước xuống xe.',
'Mẹ chờ sẵn ở bến, Ông Tư cất những vé trắng vào hộp: "Họ vẫn chờ một người dám nhận vé thay."',
'Nam và Linh rời bến xe, vé hóa tờ giấy trắng: "Nếu vé đưa bạn về điều sợ nhất, bạn lên xe hay bỏ chạy?"',
],
"063":[
'Linh chỉ vào khoảng trống nơi căn nhà từng đứng: "Nam! Nhà tớ biến mất rồi! Vừa nãy nó còn ở đây mà!"',
'Nam nhìn đầu ngón tay mình đang phát sáng vàng: "Tớ chỉ chỉ đường đến nhà cậu thôi mà, sao lại thế này?"',
'Ông Tư: "Hai người cùng chỉ một hướng, con đường ngắn đi một nửa, nhưng thứ ở phía sau sẽ biến mất!"',
'Nam chỉ về tháp đồng hồ, Linh vô tình chỉ theo: "Vậy mình đến tháp nhanh hơn, nhưng đừng mất thêm gì nhé."',
'Nam: "Nhìn kìa, chỉ còn nửa con đường!" Linh quay lại: "Nhưng chiếc ghế của Ông Tư đâu mất rồi hả Nam?"',
'Linh nắm tay Nam kéo xuống, không cho cậu giơ tay: "Đừng chỉ nữa! Chúng ta cứ đi bộ bình thường thôi nhé."',
'Nam chỉ một mình về phía trước, con đường không thay đổi: "Thấy chưa, luật chỉ chạy khi có hai người cùng chỉ."',
'Linh: "Vậy nếu một người chỉ, người kia nhìn hướng khác?" Hai đứa thử chỉ hai hướng, đường vẫn giữ nguyên.',
'Nam quay về tháp đồng hồ, Linh quay ngược lại hẳn: "Hay mình chỉ về hai phía đối diện nhau xem sao Linh?"',
'Nam: "Một, hai, ba, chỉ!" Hai luồng sáng vàng và xanh va chạm giữa không trung, mặt đất rung lên nhè nhẹ.',
'Linh: "Đường không rút ngắn nữa, hình như nó đang dài ra!" Những vật đã biến mất bắt đầu hiện lại dần dần.',
'Nam: "Mình làm được rồi!" Linh nhìn khoảng trống, lo lắng: "Chờ đã, sao nhà tớ vẫn chưa trở lại vậy Nam?"',
'Ông Tư chỉ hai vết sáng trên mặt đường: "Đảo chiều trả lại thứ vừa mất, thứ mất lâu hơn cần thêm lần nữa."',
'Linh: "Tớ chỉ về nhà mình, cậu chỉ ngược lại nhé!" Hai đứa đứng cùng một điểm, chỉnh lại hướng thật chuẩn.',
'Nam: "Sẵn sàng chưa Linh?" Linh: "Lần này phải lấy lại tất cả!" Hai ngón trỏ hướng thẳng về hai phía đối diện.',
'Nam: "Một, hai, ba, đảo chiều!" Mặt đất phát sáng, căn nhà của Linh bắt đầu hiện lại từng phần một rõ ràng.',
'Linh: "Nhà tớ đang trở lại rồi, đừng dừng lại!" Căn nhà hiện hoàn toàn, nhưng ngón tay Nam bỗng phát sáng đỏ.',
'Nam: "Tớ không chỉ thêm được nữa!" Linh đặt tay Nam xuống, tự chỉ về căn nhà, luồng sáng đỏ biến mất.',
'Mẹ và Ông Tư nhìn căn nhà đã trở lại nguyên vẹn: "Hướng đi không quan trọng bằng cả hai cùng muốn đến."',
'Nam và Linh đi bộ về nhà, không ai giơ tay: "Rút ngắn đường mà mất một thứ phía sau, bạn có chọn không?"',
],
"064":[
'Nam: "Chạy đi Linh! Tiếng hét của tớ vừa biến thành bức tường!" Bức tường sóng âm trong suốt chặn ngang cả hành lang.',
'Linh: "Cậu chỉ hét một tiếng thôi mà!" Nam chạm tay vào tường, bàn tay lập tức bị đẩy ngược trở lại ngay.',
'Ông Tư vỗ tay, một khối vuông nhỏ xuất hiện rồi biến mất: "Âm thanh lớn nhất sẽ hóa vật thể, càng lớn càng cứng!"',
'Nam hít sâu định hét lớn hơn, Linh vội bịt miệng cậu: "Đừng! Cậu sẽ tạo ra bức tường còn lớn hơn đấy!"',
'Nam vỗ tay một cái, tấm chắn nhỏ hình bàn tay xuất hiện: "Thử tiếng vỗ tay xem sao, một cái thôi nhé Linh."',
'Linh: "Nó chắn đường rồi!" Hai đứa cố đẩy tấm chắn nhưng nó không nhúc nhích, cứ đứng yên giữa hành lang hẹp.',
'Nam gõ mạnh vào tường, khối âm thanh lớn hơn xuất hiện: "Tiếng lớn phá cái cũ nhưng lại tạo thứ mới to hơn!"',
'Linh nhìn các khối âm thanh xếp chồng khóa hết lối đi: "Mình đang tự xây nhà tù cho chính mình rồi Nam ơi!"',
'Linh ra hiệu im lặng, cả hai đứng bất động: "Nếu mình không phát ra âm thanh nữa thì tường có tan không?"',
'Một tiếng tích tắc vang lên, bức tường xuất hiện vết nứt nhỏ: "Nam nghe thấy không, tiếng gì đó rất khẽ kìa!"',
'Linh nhìn chiếc đồng hồ nhỏ cuối hành lang: "Đó là tiếng đồng hồ, nhưng nó không phá nổi bức tường đâu Nam."',
'Nam chỉ chiếc lá nhỏ dưới sàn, thì thầm thật khẽ: "Âm thanh nhỏ nhất trong im lặng, có khi là lá rơi."',
'Nam nhẹ nhàng nhấc chiếc lá lên ngang tầm mắt: "Tiếng lá chạm đất nhỏ hơn tiếng vỗ tay rất nhiều lần đấy Linh."',
'Linh ra hiệu cả hai ngừng cử động, nín thở hoàn toàn: "Phải tắt mọi tiếng động trước, kể cả tiếng thở của mình."',
'Nam thả chiếc lá xuống nền, cả hai nín thở quan sát: chiếc lá rơi chậm rãi với âm thanh cực kỳ nhỏ bé.',
'Bức tường âm thanh tách ra một khe hở vừa đủ một người: "Nó đang mở ra kìa Nam, một lối nhỏ thôi!"',
'Hai đứa bò qua khe hở, các khối âm thanh rung lên: "Không được nói, thêm một tiếng lớn là khe đóng lại!"',
'Linh vừa qua khỏi khe, Nam làm rơi vòng tay nhưng kịp giữ lại trước khi nó chạm xuống sàn nhà lạnh lẽo.',
'Mẹ và Ông Tư nhìn bức tường dần tan biến: "Hai đứa hiểu sức mạnh của sự im lặng rồi đấy các cháu."',
'Nam nhặt chiếc lá, bước đi thật nhẹ nhàng: "Chỉ có một tiếng nhỏ để thoát hiểm, bạn sẽ chọn tiếng gì?"',
],
"065":[
'Linh giơ tấm ảnh gia đình, Nam nhìn mà không nhận ra ai: "Nam! Cậu quên mất mẹ mình rồi sao vậy hả?"',
'Nam cầm chiếc hộp nhạc phát sáng bên kệ trống: "Tớ vừa mua hộp nhạc này, nó không có giá tiền đâu."',
'Ông Tư chỉ quầy thanh toán đầy kỷ vật trong hộp kính: "Món không giá mua bằng kỷ vật, mất kèm ký ức tương đương!"',
'Linh: "Cậu mua hộp nhạc bằng gì vậy Nam?" Nam nhìn cổ tay trống trơn: "Tớ đưa chiếc vòng tay cũ của mình."',
'Linh chỉ người phụ nữ trong ảnh, mắt Nam trống rỗng: "Cậu không chỉ mất đồ, cậu mất cả ký ức về mẹ!"',
'Nam: "Trả lại món hàng được không ông?" Ông Tư đóng hộp kính: "Không hoàn tiền, chỉ mua bằng kỷ vật khác thôi."',
'Linh nhìn những món hàng không giá trên kệ siêu thị: "Phải tìm cách lấy lại ký ức cho cậu mới được Nam."',
'Linh nhấc chiếc đồng hồ giống của Ông Tư lên xem: "Nhìn kìa, mặt kính hiện hình Ông Tư, nó cũng không giá!"',
'Linh đặt đồng hồ lên quầy mà không đưa kỷ vật: "Nếu cháu không cần sở hữu nó thì sao hả ông Tư?"',
'Linh đẩy đồng hồ về phía hộp kính đồ thất lạc: "Cháu không nhận miễn phí, cháu chỉ trả nó về đúng chủ."',
'Ông Tư ngạc nhiên nhìn ngăn kính tự mở ra: "Cháu không mua mà trả lại, quầy này không tính tiền đâu cháu."',
'Chiếc đồng hồ trở về hộp đồ thất lạc an toàn: "Vì tớ đâu có mua nó, tớ chỉ trả lại thôi mà."',
'Nam đặt hộp nhạc lên quầy thanh toán, nhìn Ông Tư: "Vậy nếu cháu trả hộp nhạc lại thì sao hả ông?"',
'Nam đặt hộp nhạc vào ngăn đồ thất lạc, tay không: "Cháu không cần sở hữu, chỉ muốn trả về đúng chỗ của nó."',
'Ông Tư chỉ hộp kính chứa những kỷ vật đã mất: "Trả đồ rồi, nhưng ký ức không tự quay về đâu cháu."',
'Linh mở tấm ảnh gia đình, chỉ người phụ nữ trong ảnh: "Cậu không cần mua lại ký ức, cậu tạo ra nó đi!"',
'Nam đặt tay lên tấm ảnh, hộp nhạc phát giai điệu quen thuộc: "Tớ không nhớ bà ấy, nhưng tớ muốn gặp bà."',
'Ông Tư đóng hộp kính, vòng tay hiện lại trong ngăn thất lạc: "Cháu chọn giữ điều quan trọng bằng cách khác rồi."',
'Linh: "Cậu nhớ mẹ chưa Nam?" Nam nắm tấm ảnh, bước ra siêu thị: "Chưa, nhưng tớ biết mình muốn về với ai."',
'Nam cất ảnh vào túi áo, cùng Linh rời siêu thị: "Chọn món đồ muốn có hay ký ức yêu quý, bạn giữ gì?"',
],
"066":[
'Nam đứng giữa phố, mọi đồ vật hóa trắng đen trước mắt: "Linh! Tớ không nhìn thấy màu sắc nữa rồi, cứu tớ với!"',
'Linh kéo Nam vào dưới mái hiên, mưa đập xuống mặt đường: "Cậu vừa bước ra ngoài mưa sao? Quay lại ngay đi!"',
'Ông Tư chỉ một người dân không cử động được ngón tay: "Nghe mưa phải ở dưới mái che, bước ra sẽ mất một khả năng!"',
'Nam nhìn bàn tay mình, mọi màu đều thành xám xịt: "Tớ mất khả năng nhìn màu bao lâu, tớ không muốn mất thêm!"',
'Hai đứa nhìn bầu trời mây đen phủ kín thị trấn: "Cứ đợi mưa tạnh thôi, nhưng trời chẳng có vẻ sắp tạnh."',
'Một bé gái tên Mi đứng giữa mưa khóc, nhìn về mái hiên: "Nhìn kìa Linh, em bé đang đứng ngoài đường kìa!"',
'Mi: "Anh chị ơi, em không tìm thấy mẹ!" Linh định chạy ra ngoài nhưng Nam giữ chặt tay cô lại ngay.',
'Nam: "Cậu ra ngoài sẽ mất thêm một khả năng đấy!" Linh nhìn Mi, hai bàn tay nắm chặt, lòng rối bời vô cùng.',
'Nam ném chiếc ô qua khoảng trống về phía Mi, ô mở ra nhưng bị gió mạnh thổi bay đi mất hút luôn.',
'Nam nhìn mái hiên nhỏ, nhận ra không đủ rộng đón Mi: "Không dùng ô được, còn thứ gì che cho em ấy?"',
'Nam nhìn bóng mái hiên rồi nhìn hai cánh tay mình: "Mái che có thể là bất cứ thứ gì, kể cả người."',
'Nam dang hai tay đo khoảng cách từ mái hiên đến Mi: "Nếu một người dùng cơ thể che cho người khác thì sao?"',
'Nam bước ra mưa, dang tay thành mái che trên đầu Mi: "Linh đứng đây, tớ sẽ che cho em ấy vào trong!"',
'Nam cúi người che cho Mi, đưa em về phía Linh: "Anh ổn, em chạy vào mái hiên nhanh lên đi bé Mi!"',
'Linh kéo Mi vào dưới mái hiên an toàn, Nam vẫn đứng giữa mưa: "Nam! Cậu không tự che cho mình được!"',
'Nam ôm tai, tiếng Linh méo dần rồi biến mất hẳn: "Linh ơi, tớ không nghe thấy cậu nói gì nữa rồi này!"',
'Linh chạy ra nắm tay Nam kéo về mái hiên: "Nhìn tớ này, đừng cố đứng nữa, mình cùng vào trong thôi Nam!"',
'Linh kéo Nam vào mái hiên, Mi đưa tay đỡ cậu: "Chúng ta cùng vào, đừng để ai đứng ngoài mưa nữa nhé!"',
'Mẹ lau nước trên áo Nam, Ông Tư mỉm cười hiền: "Thính giác sẽ trở lại thôi, cháu làm tốt lắm Nam à."',
'Nam và Linh bước dưới nắng sau cơn mưa tạnh hẳn: "Che mưa cho người khác mà mình bị ướt, bạn có làm không?"',
],
"067":[
'Nam soi gương, một bên tóc xanh chuyển thành bạc trắng: "Linh! Cậu cảm ơn tớ mà tóc tớ bạc mất nửa rồi!"',
'Linh định nói cảm ơn lần nữa để kiểm tra thử xem, Nam vội bịt miệng cô, cả hai nhìn đồng hồ tường.',
'Ông Tư chỉ đồng hồ đếm ngược đang chạy trên tường: "Mỗi lời cảm ơn lấy một phút, đáp không có gì sẽ hoàn lại!"',
'Nam: "Vậy cậu nói không có gì là xong!" Linh nói xong, tóc Nam lập tức trở lại màu xanh như cũ ngay.',
'Linh: "Dễ quá, cứ cảm ơn rồi đáp lại là xong!" Nam nhìn kim giây chạy: "Nhưng nếu người nhận không trả lời?"',
'Ông Tư nhìn đồng hồ đeo tay kim chạy rất nhanh: "Có người cảm ơn ta ba lần mà ta chưa kịp đáp lại."',
'Nam lấy giấy ghi tên những người có thể đã cảm ơn: "Phải tìm người đã cảm ơn ông, thị trấn đông lắm!"',
'Linh định gọi tên người đó, Nam lập tức ngăn lại ngay: "Người ấy cảm ơn nữa là ông mất thêm một phút!"',
'Ông Tư chỉ chiếc đồng hồ đang đếm ngược từng giây một: "Ta cần nghe đúng câu không có gì từ người nhận."',
'Hai đứa chạy ra phố, ra hiệu mọi người đừng nói cảm ơn: "Mình hỏi mọi người nhé, nhưng đừng ai cảm ơn thêm!"',
'Mai bước đến, cúi đầu nhìn xuống đất ngại ngùng nói khẽ: "Người từng nói cảm ơn Ông Tư, chính là tớ đấy..."',
'Mai: "Tớ cảm ơn ông vì cứu em trai tớ, nhưng tớ không biết phải trả lời thế nào cho đúng nữa."',
'Nam chỉ đồng hồ trên tay Ông Tư đang chạy nhanh: "Chỉ cần nói một câu thôi, bọn tớ đã thử rồi Mai."',
'Mai tiến lại gần Ông Tư, hai người đứng đối diện nhau: "Ông ơi, cháu đã cảm ơn ông vì cứu em cháu."',
'Mai ngập ngừng, Ông Tư đưa tay ra hiệu bình tĩnh lại: "Cháu chỉ muốn nói rằng... ông cứ nghe cháu nói đã."',
'Mai: "Cháu cảm ơn ông, ông không cần nói gì đâu." Ông Tư đặt tay lên vai Mai, chiếc đồng hồ dừng lại.',
'Đồng hồ trở về bình thường, tóc Ông Tư bạc như cũ: "Thời gian trở lại rồi, ông không còn nợ phút nữa!"',
'Nam: "Từ giờ đừng cảm ơn lung tung nhé mọi người!" Linh mỉm cười: "Cảm ơn đúng lúc vẫn rất quan trọng mà Nam."',
'Mẹ và Ông Tư vẫy tay chào hai đứa ra về: "Lời cảm ơn không nên là món nợ, nó là sự trân trọng."',
'Linh đặt tay lên vai Nam thay lời cảm ơn chân thành: "Mỗi lời cảm ơn lấy một phút, bạn còn nói cảm ơn không?"',
],
"068":[
'Nam đứng đầu hàng, người cuối hàng giơ tay quyết định: "Tớ chỉ mua một quả táo, sao phải mua cả sạp?!"',
'Tí chỉ vào giỏ táo lớn, Nam bị đẩy lùi lại phía sau: "Tớ đứng cuối hàng nên tớ được chọn thay cậu!"',
'Ông Tư chỉ hàng người xếp trước sạp táo ngoài chợ: "Người cuối quyết định thay người đầu, nhưng phải nhận hậu quả tương ứng!"',
'Linh bước ra phía cuối hàng, Nam kéo tay cô lại: "Nếu tớ đứng cuối, tớ chọn giúp cậu được không Nam?"',
'Tí: "Muốn đổi chỗ phải đợi hàng kết thúc đã!" Linh đứng sau Tí, cả hàng người lập tức dịch chuyển theo ngay.',
'Linh giơ tay quyết định thay cho Nam ở đầu hàng: "Tớ quyết định Nam chỉ mua đúng một quả táo thôi nhé!"',
'Một quả táo xuất hiện trong giỏ Nam, nhưng giỏ Linh đầy ắp: "Khoan, sao giỏ của tớ lại nặng thế này?!"',
'Nam cố nhấc giỏ táo giúp Linh nhưng giỏ không nhúc nhích: "Tớ không muốn cậu gánh hết hậu quả thay tớ đâu Linh!"',
'Tí tiến đến cuối hàng, giơ tấm bảng đổi chỗ lên cao: "Tớ giúp được, nhưng phải đổi quyền quyết định với tớ!"',
'Tí giơ tay về phía sạp hàng, giỏ táo rung lên bần bật: "Tớ quyết định thì cậu mua hết sạp này luôn đấy!"',
'Nam nhìn hàng người kéo dài đến cuối chợ đông đúc kia: "Không còn hàng chờ thì không còn người cuối nữa Linh!"',
'Linh: "Người cuối cùng phải tự nguyện nhường quyền mới được." Hai đứa quay về phía Tí, ra hiệu mọi người đứng yên.',
'Nam: "Tí, cậu nhường quyền cho người đầu tiên được không?" Tí khoanh tay đứng chắn trước sạp: "Tại sao tớ phải thế?"',
'Linh đặt giỏ táo xuống, chỉ những người đang chờ đợi: "Cậu không cần chịu hậu quả thay ai, hãy để mọi người tự quyết."',
'Nam đưa tay ra, Tí nhìn bàn tay ấy một lúc lâu: "Nhường quyền thì cậu không phải chịu hậu quả thay người khác."',
'Tí hạ tay xuống, bảng quyền quyết định biến mất hẳn: "Được rồi, tớ nhường quyền cho người đầu tiên trong hàng này."',
'Hàng người tự tách ra, mỗi người tự chọn món mình muốn: "Giờ mọi người tự quyết định, không ai gánh thay ai nữa!"',
'Giỏ táo của Linh nhẹ bẫng, Tí lấy một quả táo ăn: "Không còn ai quyết định thay, mọi thứ bình thường rồi!"',
'Mẹ và Ông Tư nhìn Tí xếp hàng như mọi người: "Có quyền quyết định không nghĩa là quyết định thay người khác."',
'Nam và Linh nhường lượt cho người phía trước mình: "Đứng cuối hàng được quyết định thay người đầu, bạn sẽ chọn gì?"',
],
"069":[
'Nam đập tay vào cánh cửa, ba ổ khóa phát sáng đỏ rực: "Tớ nói đúng hết rồi mà, sao cửa vẫn khóa?!"',
'Nam nhìn vào khe cửa, ánh sáng mờ xuất hiện bên trong: "Tớ bảo người bên trong mở cửa đi, họ không nghe!"',
'Ông Tư chỉ ba ổ khóa đỏ trên cánh cửa gỗ cũ: "Cửa chỉ mở khi nói đúng điều người bên trong mong nghe!"',
'Linh ghé tai vào cửa, cố nghe tiếng động bên trong nhà: "Người bên trong muốn nghe gì, mình phải đoán thôi Nam."',
'Nam đứng thẳng, nói lớn về phía cánh cửa đang khóa chặt: "Tớ nghĩ họ muốn nghe câu tớ đến rồi đấy Linh."',
'Nam: "Tớ đến rồi!" Cửa không mở, một ổ khóa mới xuất hiện, cánh cửa rung nhẹ, màn hình khóa đỏ rực lên.',
'Linh tiến lên phía trước, chuẩn bị nói thử một câu khác: "Có thể họ muốn nghe lời xin lỗi từ mình chăng?"',
'Linh: "Tôi xin lỗi!" Cánh cửa thêm một ổ khóa đỏ nữa, các ổ khóa rung lên, chẳng có tác dụng gì cả.',
'Nam nhìn hàng ổ khóa đỏ trên cửa, Linh lùi lại quan sát: "Chỉ còn một lần thử trước khi cửa khóa hẳn!"',
'Linh nhìn khe cửa, nghe tiếng thở dài từ bên trong vọng ra: "Nếu người bên trong đang buồn thì sao hả Nam?"',
'Nam đặt tay lên cửa, chuẩn bị nói câu an ủi chân thành: "Tớ sẽ nói mọi chuyện rồi sẽ ổn thôi, Linh nhé."',
'Nam: "Mọi chuyện sẽ ổn thôi!" Cửa rung mạnh, một ổ khóa lớn xuất hiện, tiếng kim loại nặng vang lên chói tai.',
'Linh lùi khỏi cửa, nhìn cánh cửa như nhìn chính mình vậy: "Sao mình cứ phải đoán điều người khác muốn nghe?"',
'Linh đặt tay lên ngực rồi nhìn thẳng vào Nam bên cạnh: "Điều cần nói là thứ người đứng ngoài thật sự muốn nói."',
'Linh nhìn thẳng vào cửa, nói bằng giọng chân thành nhất: "Tớ không muốn cậu phải giả vờ mạnh mẽ nữa đâu Nam."',
'Nam đặt tay lên cánh cửa, không còn cố đoán ý nữa: "Tớ cũng muốn nói thật, tớ rất sợ mất cậu Linh."',
'Các ổ khóa lần lượt mở ra, cánh cửa từ từ hé mở: "Tớ muốn được lắng nghe, và cậu cũng xứng đáng vậy."',
'Mẹ mở cửa, nhìn hai đứa rồi bật khóc nức nở nghẹn ngào: "Mẹ chỉ muốn nghe ai đó nói họ thật sự ở lại."',
'Ông Tư nhìn cánh cửa đã mở, ổ khóa biến mất hết: "Đôi khi họ chỉ cần nghe điều thật lòng từ cháu thôi."',
'Nam và Linh quay lại nhìn cánh cửa mở rồi bước đi: "Nói điều người khác muốn nghe hay thật lòng, bạn chọn gì?"',
],
"070":[
'Linh đứng bất động trước tháp đồng hồ, người xung quanh đi xuyên qua cô: "Nam! Không ai nhìn thấy tớ nữa rồi này!"',
'Nam chạy đến nắm tay Linh nhưng bàn tay xuyên qua cánh tay cô: "Linh, cử động đi! Cậu đang biến thành trong suốt!"',
'Ông Tư chỉ mặt đồng hồ lớn, kim giây chuyển đỏ rực: "Mỗi người chỉ dừng đúng sáu mươi giây mỗi ngày thôi cháu!"',
'Linh nhìn xuống đôi tay đang dần trong suốt của mình: "Tớ chỉ muốn ngắm tháp đồng hồ một chút thôi mà Nam ơi..."',
'Nam cố nắm tay Linh nhưng không thể giữ được cô lại: "Tớ sẽ kéo cậu đi, tớ không dừng lại nữa đâu Linh!"',
'Nam chạy vòng quanh Linh, tìm cách chạm vào cô bạn mình: "Tớ phải tìm cách, đừng để bản thân biến mất nhé!"',
'Ông Tư mở đồng hồ bỏ túi, kim chạy ngược lại chậm rãi: "Bị thế giới bỏ lại, đứng yên không tự quay về được."',
'Nam đứng đối diện Linh, chuẩn bị dừng lại cùng cô bạn: "Nếu tớ đứng yên cùng Linh thì sao hả mọi người?"',
'Nam đứng yên đúng một nhịp, đồng hồ trên tay sáng đỏ: "Tớ thử một giây thôi, Linh đừng lo cho tớ nhé!"',
'Nam bắt đầu trong suốt, một phần cánh tay biến mất dần: "Tớ vẫn nhìn thấy cậu, nhưng cậu đang mờ đi Nam!"',
'Linh giơ một ngón tay, ra hiệu Nam nhìn đồng hồ đếm ngược: "Không cùng dừng lâu được, phải chia thời gian ra thôi!"',
'Linh đặt bàn tay trong suốt lên mặt đồng hồ của Nam: "Cậu còn thời gian dừng, cậu cho tớ một phần được không?"',
'Linh nắm tay Nam, cả hai chuẩn bị chuyển động đồng bộ cùng nhau: "Cùng dừng và cùng bước, không ai đứng yên một mình!"',
'Cả hai cùng nhấc chân rồi đặt xuống nhịp nhàng đồng đều: "Một, hai, ba, cùng bước!" Cơ thể Linh hiện rõ hơn.',
'Linh nắm chặt tay Nam, hai đứa cùng đi từng bước một: "Tớ chạm vào cậu được rồi, mình làm được rồi Nam!"',
'Ông Tư chỉ đồng hồ đếm ngược, kim đã gần về số không: "Thời gian dừng của hai đứa vẫn chung một giới hạn!"',
'Hai đứa chạy đồng bộ về phía chân tháp đồng hồ cao lớn: "Phải bước tiếp, không được dừng nữa, cùng đi thôi Linh!"',
'Đồng hồ điểm đúng giờ, ánh sáng trắng bao phủ cả hai đứa: "Vượt qua rồi, tớ không còn trong suốt nữa rồi Nam!"',
'Mẹ ôm Linh, Ông Tư nhìn kim đồng hồ chạy bình thường: "Đó mới là cách dùng thời gian, không ai bị bỏ lại."',
'Nam và Linh cùng bước khỏi tháp, không ai ngoái lại: "Chỉ được dừng sáu mươi giây mỗi ngày, bạn dành cho ai?"',
],
}

def ensure_cast(ep):
    # speakers -> chars: ensure nam/linh/me/ongTu each appear >=2 scenes
    from collections import Counter
    cnt = Counter(c['who'] for sc in ep['scenes'] for c in sc['chars'])
    order = [19,18,17,0,2,20-1]
    for who in ['nam','linh','me','ongTu']:
        tries = 0
        while cnt[who] < 2 and tries < 20:
            idx = [19,18,16,0,2,4,6,8,10,12,14][tries % 11]; tries += 1
            sc = ep['scenes'][idx]
            if any(c['who']==who for c in sc['chars']) or len(sc['chars'])>=4: continue
            x,z,ry = POS4[len(sc['chars'])%4]
            sc['chars'].append({"who":who,"x":x,"z":z,"ry":ry,
                                "expr":"smile" if idx>=16 else "neutral","action":"idle"})
            cnt[who]+=1
    return cnt

for eid, lines in NARR.items():
    assert len(lines)==20, eid
    path = os.path.join(ROOT,'episodes',f'{eid}.json')
    ep = json.load(open(path))
    for sc, narr in zip(ep['scenes'], lines):
        w = len(narr.split())
        if w < 25:
            narr = narr.rstrip() + ' ' + PAD[25-w]
            w = len(narr.split())
        assert 25 <= w <= 27, (eid, sc['id'], w, narr)
        sc['narration'] = narr
    # NPC renamed in narration: 065 Cô Thu -> Ông Tư, 069 người bên trong -> Mẹ
    rename = {'065':'ongTu','069':'me'}.get(eid)
    if rename:
        for sc in ep['scenes']:
            for c in sc['chars']:
                if c['who']=='npc': c['who']=rename
    cnt = ensure_cast(ep)
    json.dump(ep, open(path,'w'), ensure_ascii=False, indent=1)
    # script md (same format as gen_061_070.py)
    md=[f"# {eid} — {ep['title']}\n\n- Slug: `{ep['slug']}`\n- Hook: {ep['hook']}\n- Luật: {ep['rule']}\n- Số cảnh: 20\n"]
    for i,sc in enumerate(ep['scenes'],1):
        md.append(f"\n## Cảnh {i} — {sc['env']}\n- Nhân vật: "+", ".join(f"{c['who']}({c['expr']}/{c['action']})" for c in sc['chars'])+f"\n- Thoại: {sc['narration']}\n- Phụ đề: {sc['subtitle']}\n")
    open(f"/home/hatch/workspace/youtube-roblox/Scripts_Archive/{ep['slug']}.md",'w').write(''.join(md))
    print(eid, ep['slug'], 'words', sum(len(s['narration'].split()) for s in ep['scenes']), dict(cnt))
print('OK')
