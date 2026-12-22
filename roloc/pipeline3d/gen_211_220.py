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
(211,"Câu Nói Khiến Việc Nhà Nhân Bốn","LUẬT: Nói 'để lát nữa' khiến công việc của mình nhân lên gấp bốn",[
("living_room","NLMO","Nam vừa định nằm nghỉ thì bốn đống việc khổng lồ xuất hiện trước mặt, Linh, Mẹ và Ông Tư hoảng hốt nhìn quanh."),
("living_room","NLM","Buổi sáng, Nam hứa giúp Mẹ dọn nhà nhưng mải chơi, để Linh và Ông Tư làm thay gần như mọi việc."),
("living_room","NLO","Ông Tư cảnh báo luật Roloc: ai nói để lát nữa trước vật kỳ lạ, công việc của mình sẽ nhân gấp bốn."),
("house_front","NL","Nam không tin, cười lớn nói để lát nữa mới quét sân, bốn cây chổi lập tức xuất hiện ngay trước mặt cậu."),
("living_room","LM","Linh tức giận định trả chổi cho Nam, lại nói để lát giải quyết, nhiệm vụ lập tức chuyển sang cho Mẹ."),
("living_room","NLM","Mẹ vừa nhận thêm việc thì bốn chậu quần áo xuất hiện, căn nhà nhỏ trở nên chật chội, hỗn loạn hơn bao giờ hết."),
("living_room","NO","Ông Tư cố thu dọn đồ đạc nhưng càng làm càng nhiều, Nam vẫn nghĩ chờ một lúc mọi thứ sẽ biến mất."),
("living_room","NL","Linh phát hiện mỗi lần ai trì hoãn, một nhiệm vụ mới xuất hiện, tự động bám theo người vừa nói câu cấm kỵ."),
("bedroom","NL","Nam giấu chổi dưới gầm giường, bốn cây chổi khác lập tức mọc lên, cậu không còn chỗ nào để nằm nghỉ."),
("living_room","NLMO","Mẹ bảo mọi người làm ngay, Ông Tư lại nói để lát ăn xong rồi tính, bàn ăn đầy bát bẩn."),
("living_room","NL","Linh chia việc cho từng người, Nam lén ngồi xuống nói để lát nữa làm cũng chưa muộn, mọi việc nhân đôi."),
("living_room","NLMO","Cả nhà mệt mỏi nhìn căn phòng ngập đồ đạc, chiếc đồng hồ kỳ lạ trên tường bắt đầu quay nhanh hơn bình thường."),
("living_room","MO","Mẹ nhận thêm việc, Ông Tư phải xách chổi, rửa bát, thu dọn đồ đạc, ông bắt đầu mất hết kiên nhẫn."),
("living_room","NL","Linh nhận ra muốn phá luật, người gây hậu quả phải tự hoàn thành việc đầu tiên mình đã cố tình trì hoãn."),
("house_front","NLO","Nam cầm chổi quét sân nhưng làm qua loa, bụi bẩn quay trở lại, bốn đống rác mới xuất hiện ngay sau lưng."),
("house_front","NO","Ông Tư khuyên Nam làm thật nghiêm túc, luật chỉ biến mất khi người trì hoãn chịu trách nhiệm đến cùng."),
("living_room","NLMO","Nam quét sạch sân, rửa hết bát, gấp toàn bộ quần áo, những nhiệm vụ kỳ lạ lần lượt tan biến trước cả nhà."),
("living_room","NLMO","Khi việc cuối cùng hoàn thành, đồng hồ ngừng quay, căn nhà gọn gàng trở lại, mọi người cuối cùng được ngồi nghỉ."),
("living_room","NLM","Nam hiểu trì hoãn chỉ khiến việc nhỏ thành việc lớn, bắt tay làm ngay sẽ giúp mọi chuyện nhẹ nhàng hơn."),
("living_room","NLMO","Nếu được chọn, bạn làm việc ngay hay nói để lát nữa rồi đối mặt hậu quả như Nam? Bình luận nhé!"),
]),
(212,"Chiếc Gương Nói Thật","LUẬT: Nói dối trước gương, hình phản chiếu hiện đúng cảm xúc thật",[
("living_room","NLMO","Nam nhìn vào gương, khuôn mặt mình đang nhăn nhó, dù cậu cố mỉm cười trước Linh, Mẹ và Ông Tư."),
("living_room","NLM","Trước đó, Nam làm vỡ chiếc bình của Mẹ nhưng đổ lỗi cho Linh, cả nhà tranh cãi suốt buổi sáng hôm ấy."),
("living_room","NLO","Ông Tư cảnh báo luật Roloc: ai nói dối trước chiếc gương, sẽ bị phản chiếu chính xác cảm xúc thật của mình."),
("living_room","NL","Nam không tin, đứng trước gương nói mình vô tội, hình trong gương lập tức đỏ mặt, cúi đầu đầy xấu hổ."),
("living_room","NLM","Linh thử nói mình không giận Nam, hình phản chiếu lại khoanh tay, trợn mắt, quay mặt đi khiến mọi người bật cười."),
("living_room","NLM","Mẹ nói mình không mệt sau khi dọn nhà, gương hiện rõ đôi mắt thâm quầng, dáng người uể oải của bà."),
("living_room","NLO","Ông Tư tuyên bố mình không sợ chiếc gương, hình phản chiếu lại run rẩy, ôm chặt cây gậy, lùi về phía sau."),
("living_room","NL","Nam nhận ra chiếc gương không nói dối, nó chỉ cho thấy cảm xúc mà mọi người đang cố che giấu trong lòng."),
("living_room","NL","Linh hỏi Nam có thật sự làm vỡ bình không, cậu lắc đầu, hình trong gương liên tục gật đầu thừa nhận."),
("living_room","NLM","Mẹ nhìn hai hình ảnh trái ngược của Nam, buồn bã hỏi vì sao cậu không dám nói thật ngay từ đầu."),
("living_room","NL","Nam che gương bằng tấm khăn, hình phản chiếu vẫn hiện trên tường, tiếp tục chỉ tay về phía chiếc bình vỡ."),
("living_room","NLO","Ông Tư giải thích luật chỉ biến mất khi người nói dối tự thú nhận, sửa chữa lỗi lầm một cách chân thành."),
("living_room","NL","Linh thừa nhận mình từng giận Nam, hình phản chiếu của cô mỉm cười nhẹ nhõm, trở lại giống hệt khuôn mặt thật."),
("living_room","NL","Nam vẫn im lặng, hình phản chiếu bắt đầu xuất hiện những vết nứt mỗi khi cậu cố che giấu sự thật."),
("living_room","NLM","Mẹ nói bà không giận vì chiếc bình, bà buồn khi Nam không đủ tin tưởng để nói thật với gia đình."),
("living_room","NLO","Ông Tư cũng thừa nhận mình sợ chiếc gương, hình phản chiếu của ông đứng thẳng dậy, mỉm cười đầy tự tin trở lại."),
("living_room","NLMO","Nam cuối cùng thú nhận chính mình làm vỡ bình, xin lỗi Linh, hứa dùng tiền tiết kiệm mua bình mới cho Mẹ."),
("living_room","NLMO","Ngay khi Nam nói thật, chiếc gương sáng lên, mọi hình phản chiếu trở lại bình thường, căn phòng yên tĩnh lạ thường."),
("living_room","NLM","Cả nhà hiểu nói thật có thể khó lúc đầu, nhưng luôn nhẹ lòng hơn che giấu, khiến người khác chịu oan."),
("living_room","NLMO","Nếu chiếc gương nói thật xuất hiện trước mặt, bạn có dám thú nhận lỗi lầm của mình không? Bình luận thật lòng nhé!"),
]),
(213,"Chiếc Đồng Hồ Ăn Thời Gian","LUẬT: Tua nhanh thời gian sẽ mất đúng khoảng thời gian tương ứng trong tương lai",[
("living_room","NLMO","Nam vừa mở mắt đã thấy trời tối, Linh, Mẹ và Ông Tư hoảng hốt vì cả ngày bỗng biến mất."),
("bedroom","NL","Buổi sáng, Nam nhặt được chiếc đồng hồ kỳ lạ, liên tục quay kim để bỏ qua những việc mình không muốn làm."),
("living_room","NLO","Ông Tư cảnh báo luật Roloc: mỗi lần tua nhanh thời gian, người dùng mất đúng khoảng thời gian tương ứng trong tương lai."),
("classroom","NL","Nam không tin, quay kim qua giờ học để chơi game, khi dừng lại thì bữa trưa đã biến mất khỏi bàn."),
("living_room","NLM","Linh thử quay đồng hồ chậm lại cứu buổi chiều, mọi người bỗng nói chuyện, di chuyển chậm như đang ở dưới nước."),
("living_room","NLM","Mẹ cố nấu bữa tối thật nhanh, nguyên liệu vừa vào nồi đã chín, cháy, biến thành tro chỉ trong vài giây."),
("bedroom","NO","Ông Tư định ngủ một giấc ngắn, khi tỉnh dậy râu ông đã dài thêm, chiếc gậy bị phủ đầy bụi."),
("living_room","NL","Nam nhận ra thời gian bị mất không biến mất hoàn toàn, nó đang bị chiếc đồng hồ nuốt dần vào mặt kính."),
("living_room","NL","Linh nghe tiếng tích tắc phát ra từ bụng đồng hồ, giống như nó đang nhai những giờ phút Nam đã bỏ qua."),
("living_room","NLM","Mẹ bảo Nam trả lại thời gian cho cả nhà, cậu sợ quay ngược kim, mọi người sẽ lặp lại ngày hôm nay."),
("living_room","NLO","Ông Tư đọc dòng chữ sau đồng hồ, phát hiện chỉ người gây hậu quả mới mở khóa được thời gian đã mất."),
("living_room","NLMO","Nam thử quay kim ngược lại, cả nhà lập tức quay về buổi sáng, phải ăn lại bữa sáng giống hệt lần trước."),
("living_room","NL","Linh ngăn Nam tiếp tục nghịch đồng hồ, mỗi lần quay ngược, ký ức của mọi người lại mờ đi một chút."),
("living_room","NLMO","Mẹ quên mất mình đã nấu món gì, Ông Tư liên tục hỏi hôm nay là ngày nào, cả nhà càng hoảng loạn."),
("living_room","NL","Nam hiểu bỏ qua việc khó không làm chúng biến mất, chỉ khiến thời gian quý giá bị đánh mất mãi mãi."),
("living_room","NLO","Ông Tư bảo Nam tự hoàn thành những việc đã tua qua, bắt đầu từ bài tập, việc nhà, lời xin lỗi Linh."),
("living_room","NLMO","Nam làm bài, quét nhà, giúp Mẹ nấu ăn, xin lỗi Linh, chiếc đồng hồ rung mạnh, nhả ra từng luồng sáng."),
("living_room","NLMO","Thời gian cả nhà trở lại bình thường, chiếc đồng hồ nứt vỡ, biến thành đồng hồ cát nhỏ nằm yên trên bàn."),
("living_room","NLM","Nam học được thời gian không thể tua qua như video, mỗi khoảnh khắc cần được sống, sử dụng thật có ý nghĩa."),
("living_room","NLMO","Nếu có đồng hồ tua thời gian, bạn sẽ bỏ qua điều gì hay trân trọng từng phút? Bình luận lựa chọn nhé!"),
]),
(214,"Cái Bóng Không Nghe Lời","LUẬT: Luôn ra lệnh mà không tự làm sẽ bị chính cái bóng phản kháng",[
("house_front","NLMO","Nam đứng giữa sân nhưng cái bóng của cậu lại chạy vào nhà, Linh, Mẹ và Ông Tư kinh ngạc nhìn theo."),
("living_room","NLM","Trước đó, Nam liên tục sai khiến mọi người làm thay việc của mình, còn nói cái bóng cũng phải nghe lời cậu."),
("house_front","NLO","Ông Tư cảnh báo luật Roloc: ai luôn ra lệnh mà không tự làm, sẽ bị chính cái bóng của mình phản kháng."),
("house_front","NL","Nam giơ tay bảo cái bóng đứng yên, nó lại khoanh tay, lắc đầu, ngồi xuống như đang giận dỗi cậu vậy."),
("house_front","NL","Linh thử bảo cái bóng quay lại, nó chỉ vào Nam, làm động tác quét nhà, rửa bát, gấp quần áo."),
("living_room","NM","Mẹ gọi Nam vào phụ bếp, cái bóng lập tức chạy theo Mẹ, Nam vẫn đứng ngoài sân không thể di chuyển."),
("house_front","NLO","Ông Tư cười lớn vì Nam bị chính cái bóng dạy dỗ, rồi bóng của ông cũng bắt đầu tự ý nhảy múa."),
("house_front","NL","Nam cố chạy theo cái bóng, càng đuổi càng mệt, cái bóng lại thong thả ngồi uống nước dưới bóng cây mát."),
("house_front","NL","Linh nhận ra cái bóng chỉ làm những việc Nam từng hứa sẽ làm, nhưng cuối cùng lại đẩy cho người khác."),
("living_room","NLM","Mẹ liệt kê việc nhà của Nam, cái bóng gật đầu liên tục, chỉ thẳng vào cây chổi đang dựng bên cửa."),
("house_front","NL","Nam thử xin lỗi cái bóng, nó vẫn quay mặt đi, vì cậu chưa thật sự bắt tay làm bất cứ việc gì."),
("house_front","NLO","Ông Tư giải thích luật chỉ chấm dứt khi Nam tự hoàn thành toàn bộ phần việc, không sai khiến ai nữa."),
("house_front","NL","Nam cầm chổi quét sân, cái bóng lập tức đứng cạnh, bắt chước từng động tác của cậu một cách nghiêm túc."),
("house_front","NL","Linh mang quần áo ra phơi, Nam chủ động giúp đỡ thay vì đứng nhìn, cái bóng dần trở lại dưới chân cậu."),
("living_room","NLM","Mẹ nhờ Nam rửa bát, cậu lập tức làm ngay, cái bóng vui vẻ giơ hai tay như đang ăn mừng chiến thắng."),
("living_room","NO","Ông Tư định sai Nam lấy nước, nhớ lại luật Roloc nên tự đứng dậy, bóng của ông cũng ngoan ngoãn đi theo."),
("house_front","NLMO","Khi Nam hoàn thành việc cuối cùng, cái bóng bước trở lại vị trí cũ, cúi đầu cảm ơn cậu trước cả nhà."),
("house_front","NLMO","Nam thử giơ tay, cái bóng lập tức làm theo, luật Roloc đã biến mất, mọi thứ trở lại bình thường như trước."),
("living_room","NLM","Nam hiểu muốn người khác tôn trọng mình, trước hết phải tự làm việc, không đẩy trách nhiệm cho bất kỳ ai."),
("living_room","NLMO","Nếu cái bóng của bạn bỗng không nghe lời, bạn sẽ làm gì đầu tiên? Bình luận cách xử lý bên dưới nhé!"),
]),
(215,"Chiếc Túi Không Đáy","LUẬT: Mỗi món lấy ra từ túi không đáy khiến một món khác biến mất",[
("living_room","NLMO","Nam thò tay vào chiếc túi nhỏ, kéo ra cả một chiếc ghế, Linh, Mẹ và Ông Tư sững sờ không nói nên lời."),
("street_day","NL","Buổi sáng, Nam nhặt được chiếc túi kỳ lạ bên đường, phát hiện bên trong có thể chứa mọi thứ cậu muốn lấy ra."),
("living_room","NLO","Ông Tư cảnh báo luật Roloc: túi không đáy chỉ cho lấy đồ, mỗi món lấy ra khiến một món khác biến mất."),
("living_room","NL","Nam không tin, lấy ra một chiếc bánh lớn, hộp cơm trưa của Linh lập tức biến mất khỏi bàn ăn ngay."),
("living_room","NLM","Linh tức giận bảo Nam trả lại hộp cơm, cậu lại lấy thêm nước ngọt, đôi dép của Mẹ biến mất."),
("living_room","NLMO","Mẹ đi chân trần khắp nhà tìm dép, Ông Tư phát hiện chiếc gậy quen thuộc của mình cũng không còn ở góc cửa."),
("living_room","NLO","Nam cố lấy gậy từ trong túi, thứ xuất hiện lại là cây gậy phát sáng, cả nhà càng thêm hoảng hốt."),
("living_room","NL","Linh nhận ra chiếc túi luôn lấy đi món đồ người khác đang cần nhất, mỗi khi Nam tham lam lấy thêm thứ mới."),
("bedroom","NL","Nam lấy ra đồ chơi, quần áo, bánh kẹo chất đầy phòng, sách vở của Linh lần lượt biến mất không dấu vết."),
("living_room","NLM","Mẹ bảo Nam dừng lại, cậu vẫn muốn lấy một chiếc xe đạp mới để khoe với bạn bè trong xóm."),
("living_room","NLO","Ngay khi xe đạp xuất hiện, chiếc giường của Ông Tư biến mất, ông phải ngồi xuống sàn nhà đầy mệt mỏi."),
("living_room","NLO","Ông Tư giải thích muốn phá luật, Nam phải trả lại toàn bộ đồ đã lấy, chỉ giữ thứ mình thật sự cần."),
("living_room","NLM","Nam bắt đầu bỏ bánh kẹo, đồ chơi, quần áo vào túi, từng món đồ bị mất của cả nhà dần xuất hiện."),
("living_room","NLMO","Linh nhận lại sách vở, hộp cơm, Mẹ tìm thấy đôi dép, Ông Tư vui mừng khi chiếc gậy trở về bên cạnh."),
("house_front","NL","Nam tiếc chiếc xe đạp mới nên giấu nó sau nhà, chiếc túi lập tức rung mạnh, hút mất chiếc bàn ăn."),
("living_room","NLM","Mẹ nói lòng tham không bao giờ có đáy, Nam không dừng lại, cả căn nhà cũng có thể bị túi nuốt mất."),
("living_room","NLMO","Nam quyết định trả lại xe đạp, mọi món đồ còn lại, chiếc túi phát sáng, thu nhỏ dần trong lòng bàn tay cậu."),
("living_room","NLMO","Khi món đồ cuối cùng được trả lại, căn nhà đầy đủ trở lại, chiếc túi biến thành túi vải bình thường."),
("living_room","NLM","Nam hiểu lấy quá nhiều thứ không thuộc về mình, sẽ khiến người khác mất đi những điều họ thật sự cần thiết."),
("living_room","NLMO","Nếu có chiếc túi không đáy, bạn lấy món gì đầu tiên, chấp nhận mất điều gì? Bình luận bên dưới nhé!"),
]),
]
EPS += [
(216,"Tiếng Vọng Biết Bắt Chước","LUẬT: Thích bắt chước người khác để trêu đùa sẽ bị tiếng vọng bám theo cả ngày",[
("living_room","NLMO","Nam vừa nói một câu, tiếng vọng trong nhà lập tức lặp lại gấp mười lần, Linh, Mẹ và Ông Tư phải bịt tai."),
("living_room","NL","Trước đó, Nam liên tục trêu chọc Linh bằng cách bắt chước giọng nói của cô, dù Linh nhiều lần bảo cậu dừng lại."),
("living_room","NLO","Ông Tư cảnh báo luật Roloc: ai thích bắt chước người khác để trêu đùa, sẽ bị tiếng vọng bám theo suốt ngày."),
("living_room","NL","Nam thử nói khẽ một câu, tiếng vọng vẫn vang khắp nhà, lặp lại từng chữ khiến cậu không giấu được điều gì."),
("living_room","NL","Linh hỏi Nam có còn muốn trêu mình nữa không, tiếng vọng lặp lại câu hỏi, Nam đỏ mặt vì xấu hổ."),
("living_room","NLMO","Mẹ gọi cả nhà ăn cơm, tiếng vọng biến lời gọi thành một bản hợp xướng hỗn loạn vang khắp căn bếp nhỏ."),
("living_room","NLO","Ông Tư cố nói chuyện nghiêm túc, tiếng vọng lại bắt chước giọng khàn của ông, mọi người không nhịn được cười lớn."),
("living_room","NL","Nam nhận ra tiếng vọng chỉ lặp lại những lời thiếu tôn trọng, còn câu tử tế thì vang lên rất nhẹ nhàng."),
("living_room","NL","Linh thử nói một lời cảm ơn, tiếng vọng lập tức trở nên ấm áp, không còn làm cả nhà khó chịu nữa."),
("living_room","NLM","Mẹ khuyên Nam muốn người khác lắng nghe mình, trước hết phải biết tôn trọng cảm xúc, lời nói của họ đã."),
("living_room","NL","Nam định xin lỗi Linh nhưng lại cười vì tiếng vọng, âm thanh bắt chước lập tức vang lớn hơn trước rất nhiều."),
("living_room","NLO","Ông Tư giải thích luật chỉ biến mất khi Nam thật lòng xin lỗi, ngừng biến lời người khác thành trò đùa."),
("living_room","NL","Nam im lặng một lúc, nhìn Linh, nói lời xin lỗi chân thành, tiếng vọng lần đầu lặp lại bằng giọng dịu dàng."),
("living_room","NL","Linh chấp nhận lời xin lỗi, bảo Nam hứa không bắt chước giọng của cô để trêu chọc thêm lần nào nữa."),
("living_room","NLMO","Mẹ thử gọi mọi người ăn cơm, tiếng vọng chỉ vang nhẹ một lần rồi biến mất như chưa từng xuất hiện."),
("living_room","NLMO","Ông Tư nói một câu đùa vui, cả nhà cùng cười, tiếng vọng không còn lặp lại, mọi người thở phào nhẹ nhõm."),
("living_room","NL","Nam chủ động giúp Linh dọn bàn, lắng nghe cô nói hết câu, chứng tỏ cậu đã thật sự thay đổi cách cư xử."),
("living_room","NLMO","Khi bữa cơm bắt đầu, căn nhà yên tĩnh trở lại, chỉ còn tiếng cười tự nhiên của Nam, Linh, Mẹ, Ông Tư."),
("living_room","NLM","Nam hiểu trêu đùa chỉ vui khi mọi người cùng vui, làm người khác khó chịu thì không còn là trò đùa nữa."),
("living_room","NLMO","Bạn từng bị ai bắt chước giọng nói để trêu chọc chưa, bạn xử lý thế nào? Bình luận chia sẻ bên dưới nhé!"),
]),
(217,"Chiếc Ghế Không Cho Ngồi Yên","LUẬT: Chỉ nghĩ đến chỗ tốt cho mình sẽ bị chiếc ghế từ chối đến khi biết chia sẻ",[
("living_room","NLMO","Nam vừa ngồi xuống, chiếc ghế lập tức rung mạnh, hất cậu xuống sàn, Linh, Mẹ và Ông Tư giật mình hoảng hốt."),
("living_room","NLM","Trước đó, Nam liên tục giành chiếc ghế êm nhất, không nhường Mẹ đang mệt, còn cười khi Linh phải ngồi ghế gãy."),
("living_room","NLO","Ông Tư cảnh báo luật Roloc: ai chỉ nghĩ đến chỗ tốt cho mình, sẽ bị chiếc ghế từ chối đến khi biết chia sẻ."),
("living_room","NL","Nam không tin, ôm chặt chiếc ghế ngồi xuống lần nữa, ghế lại trượt vòng quanh phòng, cậu chóng mặt ngã nhào."),
("living_room","NL","Linh thử ngồi lên chiếc ghế, nó lập tức đứng yên, phép thuật chỉ nhắm vào người ích kỷ giành chỗ người khác."),
("living_room","NLM","Mẹ mệt mỏi ngồi xuống chiếc ghế gỗ cứng, Nam nhìn thấy nhưng vẫn cố giữ chiếc ghế êm cho riêng mình."),
("living_room","LMO","Ông Tư chống gậy đứng dậy nhường chỗ cho Mẹ, chiếc ghế êm tự trượt đến bên bà như mời bà ngồi nghỉ."),
("living_room","NL","Nam tức giận kéo ghế về phía mình, càng kéo chiếc ghế càng nặng, như bị gắn chặt xuống nền nhà lạnh lẽo."),
("living_room","NL","Linh nói chiếc ghế không ghét Nam, nó dạy cậu sự thoải mái không nên xây trên mệt mỏi của người khác."),
("living_room","NLM","Mẹ bảo Nam không cần nhường nếu cậu thật sự mệt, Nam biết mình vừa ngủ dậy, hoàn toàn khỏe mạnh bình thường."),
("living_room","NLO","Ông Tư kể ngày xưa ông từng bị chiếc ghế Roloc hất ngã, vì giành chỗ với một bà cụ giữa trời mưa lớn."),
("living_room","NLO","Nam hỏi cách phá luật, Ông Tư đáp cậu phải tự nguyện nhường chỗ tốt nhất cho người cần nó hơn mình."),
("living_room","NLM","Nam nhìn Mẹ đang xoa lưng mệt mỏi, nhìn Linh ngồi nghiêng trên chiếc ghế gãy, lòng bắt đầu thấy xấu hổ."),
("living_room","NLM","Cậu đứng dậy mời Mẹ ngồi ghế êm, mình mang ghế gãy ra sửa để Linh có chỗ ngồi vững chắc hơn."),
("living_room","NL","Chiếc ghế êm lập tức ngừng rung, Nam định ngồi lại, nó vẫn nhẹ nhàng trượt ra xa như chưa hoàn toàn tin cậu."),
("living_room","NLO","Linh ngạc nhiên hỏi vì sao, Ông Tư nói lòng tốt phải từ quan tâm thật sự, không phải để phá phép thuật."),
("living_room","NLMO","Nam không giành nữa, trải chiếu ngồi dưới sàn, rót nước cho Mẹ, Linh cùng Ông Tư bằng thái độ vui vẻ thật lòng."),
("living_room","NLMO","Chiếc ghế bỗng phát sáng, tự trượt đến bên Nam rồi đứng yên, báo hiệu luật Roloc đã biến mất khỏi nhà."),
("living_room","NLM","Nam hiểu nhường nhịn không làm mình thiệt thòi, mà khiến mọi người trong gia đình cảm thấy được yêu thương, tôn trọng hơn."),
("living_room","NLMO","Nếu chỉ còn một chiếc ghế êm, bạn sẽ nhường cho ai đầu tiên trong gia đình? Bình luận lựa chọn nhé!"),
]),
(218,"Chiếc Ô Chỉ Che Một Người","LUẬT: Chiếc ô ích kỷ chỉ che cho người biết nghĩ đến người khác",[
("street_day","NLMO","Trời mưa lớn, Nam cầm chiếc ô kỳ lạ nhưng nước vẫn đổ xuống đầu cậu, Linh, Mẹ, Ông Tư đứng khô ráo bên cạnh."),
("market","NLM","Trước đó, Nam giành chiếc ô duy nhất, chạy trước một mình, để Linh cùng Mẹ bị ướt khi đi chợ về nhà."),
("street_day","NLO","Ông Tư cảnh báo luật Roloc: chiếc ô ích kỷ chỉ che cho người biết nghĩ đến người khác, không che kẻ chỉ lo cho mình."),
("street_day","NL","Nam không tin, giương ô thật cao nhưng mưa vẫn xuyên qua vải, tóc và áo cậu ướt sũng chỉ trong vài giây."),
("street_day","NL","Linh bước vào dưới ô, mưa lập tức ngừng rơi trên đầu cô, chiếc ô vẫn hoạt động bình thường với người khác."),
("street_day","NLM","Mẹ đứng cạnh Linh cũng được che khô ráo, Nam càng chen vào giữa, nước càng đổ xuống người cậu nhiều hơn."),
("street_day","NLO","Ông Tư cười khẽ, bước ra ngoài mưa, chiếc ô tự nghiêng theo che cho ông dù ông không hề cầm cán."),
("street_day","NL","Nam tức giận gấp ô lại, cơn mưa kỳ lạ vẫn chỉ rơi đúng trên đầu cậu như đám mây nhỏ bám theo."),
("street_day","NL","Linh nói chiếc ô không trừng phạt Nam, nó phản chiếu cách cậu từng bỏ mặc mọi người giữa cơn mưa trước đó."),
("street_day","NLM","Mẹ nhắc Nam một chiếc ô nhỏ vẫn che được nhiều người, nếu mọi người biết đứng gần, nhường nhau một chút."),
("street_day","NLO","Ông Tư hỏi Nam có nhớ cảm giác lạnh khi bị ướt không, cậu gật đầu, nhìn Linh và Mẹ đầy hối hận."),
("street_day","NLO","Nam hỏi cách phá luật, Ông Tư đáp cậu phải tự nguyện chịu ướt để che cho người khác, không tính thiệt hơn."),
("street_day","NLMO","Mưa càng lớn, Nam cầm ô che cho Mẹ và Linh, mình bước ra ngoài để Ông Tư có chỗ đứng khô ráo."),
("street_day","NL","Ban đầu nước vẫn rơi trên đầu Nam, khi cậu mỉm cười thật lòng, đám mây nhỏ bắt đầu tan dần trên cao."),
("street_day","NLMO","Linh kéo Nam đứng sát vào giữa, Mẹ nghiêng ô thêm một chút, Ông Tư giữ cán ô để gió không thổi bay."),
("street_day","NLMO","Chiếc ô bỗng mở rộng hơn bình thường, đủ che cho cả bốn người, dù trước đó nó chỉ là chiếc ô rất nhỏ."),
("street_day","NLMO","Nam xin lỗi Linh và Mẹ vì đã bỏ mặc họ, hứa từ nay sẽ không chạy trước khi trời mưa nữa."),
("street_day","NLMO","Đám mây kỳ lạ biến mất, chiếc ô trở lại kích thước cũ, cả nhà vẫn đứng sát nhau cười vui dưới mưa."),
("living_room","NLM","Nam hiểu chia sẻ không làm mình mất đi sự che chở, mà giúp mọi người cùng vượt qua khó khăn nhẹ nhàng hơn."),
("living_room","NLMO","Nếu chỉ có một chiếc ô giữa trời mưa, bạn sẽ che cho ai đầu tiên? Bình luận lựa chọn của mình nhé!"),
]),
(219,"Chiếc Chìa Khóa Mở Mọi Cánh Cửa","LUẬT: Chìa khóa mở mọi cửa khiến mọi cánh cửa của người dùng không khóa được nữa",[
("hallway","NL","Nam vừa tra chìa khóa vào cửa phòng Linh, cánh cửa lập tức mở ra, dù Linh đã khóa rất kỹ từ bên trong."),
("hallway","NL","Trước đó, Nam nhặt được chiếc chìa khóa vàng, tò mò muốn xem Linh giấu gì trong ngăn kéo riêng của mình."),
("living_room","NLO","Ông Tư cảnh báo luật Roloc: chìa khóa mở mọi cửa, sẽ khiến mọi cánh cửa của người dùng không còn khóa được nữa."),
("living_room","NLM","Nam không tin, mở tủ của Mẹ tìm bánh, ngay sau đó cửa phòng cậu tự bật mở, không thể đóng lại."),
("bedroom","NL","Linh phát hiện nhật ký của mình bị xê dịch, cô tức giận hỏi Nam vì sao tự ý vào phòng người khác."),
("living_room","NLM","Mẹ thử khóa cửa bếp nhưng ổ khóa lập tức bung ra, cả nhà không còn nơi nào giữ được sự riêng tư."),
("hallway","NO","Ông Tư đóng cửa phòng mình, cánh cửa vẫn tự mở, chiếc gậy của ông bị gió thổi ngã xuống sàn nhà."),
("hallway","NL","Nam nhận ra mỗi lần cậu mở cửa của người khác, một cánh cửa thuộc về cậu lại mất khả năng khóa chặt."),
("living_room","NL","Linh nói sự riêng tư không phải bí mật xấu, đó là quyền được tôn trọng của mỗi người trong gia đình."),
("living_room","NLMO","Mẹ bảo Nam trả chìa khóa, cậu vẫn muốn mở chiếc hộp cũ của Ông Tư để xem bên trong có gì."),
("living_room","NLMO","Ngay khi hộp mở ra, toàn bộ cửa trong nhà đồng loạt bật mở, gió lùa mạnh, giấy tờ bay khắp phòng khách."),
("living_room","NLO","Ông Tư giải thích muốn phá luật, Nam phải xin lỗi, trả lại chìa khóa, hứa không xâm phạm không gian riêng của ai."),
("bedroom","NL","Nam nhìn Linh đang ôm nhật ký, lần đầu hiểu cảm giác bị người khác tự ý xem đồ riêng khó chịu thế nào."),
("living_room","NLMO","Cậu xin lỗi Linh, Mẹ và Ông Tư, đặt chiếc chìa khóa vàng lên bàn, không mở thêm bất cứ cánh cửa nào."),
("living_room","NL","Linh vẫn chưa hết giận, cô nói sẽ tha thứ nếu Nam học được cách gõ cửa, chờ được đồng ý."),
("living_room","NLM","Mẹ đóng cửa bếp, ổ khóa bắt đầu hoạt động trở lại, cửa phòng Nam vẫn hé mở như chờ cậu giữ lời hứa."),
("hallway","NL","Nam gõ cửa phòng Linh, chờ cô cho phép mới bước vào, trả lại cuốn sách cậu từng mượn mà chưa hỏi."),
("living_room","NLMO","Chiếc chìa khóa vàng tan thành ánh sáng, mọi cánh cửa trong nhà đóng lại bình thường, sự riêng tư được khôi phục."),
("living_room","NLM","Nam hiểu dù là người thân, mỗi người vẫn cần được tôn trọng không gian riêng, quyền lựa chọn của mình nữa."),
("living_room","NLMO","Nếu có chìa khóa mở mọi cánh cửa, bạn sẽ dùng nó hay trả lại ngay? Bình luận lựa chọn của mình nhé!"),
]),
(220,"Chiếc Bình Ước Ba Điều","LUẬT: Mỗi điều ước ích kỷ lấy đi một điều quý giá mà người ước không hay biết",[
("living_room","NLMO","Nam vừa ước có thật nhiều đồ chơi, căn phòng lập tức ngập đồ, Linh, Mẹ và Ông Tư không còn chỗ đứng."),
("living_room","NL","Trước đó, Nam tìm thấy chiếc bình cũ trong kho, nghe tiếng nói hứa sẽ thực hiện đúng ba điều ước của cậu."),
("living_room","NLO","Ông Tư cảnh báo luật Roloc: mỗi điều ước ích kỷ, sẽ lấy đi một điều quý giá mà người ước không hay biết."),
("house_front","NL","Nam không nghe, ước có chiếc xe điều khiển mới, chiếc xe đạp cũ gắn bó của cậu lập tức biến mất khỏi sân."),
("living_room","NLM","Linh hỏi Nam có thật sự cần thêm đồ chơi không, Mẹ phải dọn đống hộp chất cao đến tận trần nhà."),
("bedroom","NL","Nam ước mình không phải làm bài tập, sách vở lập tức biến mất, cậu cũng quên luôn bài học quan trọng ngày mai."),
("living_room","NLO","Ông Tư nhìn chiếc bình rung mạnh, nói điều ước thứ ba sẽ quyết định hậu quả cuối cùng cho cả gia đình."),
("living_room","NLMO","Nam định ước giàu có, nhưng thấy Mẹ mệt mỏi, Linh buồn bã, Ông Tư ho vì bụi từ đống đồ chơi."),
("living_room","NL","Linh nói điều quý giá nhất không phải đồ chơi, mà là thời gian cả nhà ngồi ăn cơm, trò chuyện cùng nhau."),
("living_room","NLM","Mẹ bảo Nam nếu còn một điều ước, hãy dùng nó để sửa chữa những gì lòng tham của cậu đã gây ra."),
("living_room","NLO","Ông Tư nhắc luật chỉ biến mất khi người ước chọn điều tốt cho người khác, thay vì chỉ nghĩ đến bản thân."),
("living_room","NL","Nam nhìn căn phòng hỗn loạn, nhớ lại trước khi có chiếc bình, cả nhà ít đồ nhưng luôn cười nói vui vẻ."),
("living_room","NL","Cậu ước mọi thứ trở lại như cũ, chiếc bình im lặng, điều ước phải xuất phát từ lòng chân thành thật sự."),
("living_room","NLMO","Nam xin lỗi Mẹ vì làm nhà bừa bộn, xin lỗi Linh vì chiếm hết không gian, cảm ơn Ông Tư đã cảnh báo."),
("living_room","NL","Sau lời xin lỗi, chiếc bình phát sáng nhẹ, như đang chờ Nam nói điều ước cuối cùng bằng trái tim biết chia sẻ."),
("living_room","NLMO","Nam ước cả nhà luôn khỏe mạnh, có thời gian bên nhau, biết trân trọng những gì mình đang có mỗi ngày."),
("living_room","NLMO","Đống đồ chơi biến mất, sách vở và xe đạp trở lại, căn phòng gọn gàng như chưa từng có phép thuật xảy ra."),
("living_room","NLMO","Chiếc bình nứt ra, biến thành chậu cây nhỏ, Mẹ đặt bên cửa sổ nhắc cả nhà về bài học hôm nay."),
("living_room","NLM","Nam hiểu điều ước đẹp nhất không phải có thêm thật nhiều, mà là giữ được những người, khoảnh khắc quý giá bên mình."),
("living_room","NLMO","Nếu chỉ còn một điều ước cuối cùng, bạn sẽ ước điều gì cho gia đình mình? Bình luận chia sẻ bên dưới nhé!"),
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
