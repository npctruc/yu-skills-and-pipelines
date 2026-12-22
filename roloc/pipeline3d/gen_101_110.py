#!/usr/bin/env python3
# Convert 101-110 Roloc (titles from parent; continuous arc: key -> door -> festival)
import json, os, re, unicodedata
ROOT=os.path.dirname(os.path.abspath(__file__))
POS=[(-1.5,-1.7,0.3),(0.0,-2.0,0.0),(1.5,-1.9,-0.3),(0.0,-3.8,0.0)]
WHO={'N':'nam','L':'linh','M':'me','O':'ongTu'}
FILL=["Cả nhà nhìn nhau, không ai dám thở mạnh trong giây phút ấy.",
"Ở Mười Ba, không có gì miễn phí, và cái giá luôn đến sau.",
"Không khí nặng trĩu, như thể cả thị trấn đang lặng lẽ lắng nghe.",
"Nam và Linh liếc nhau, vừa sợ hãi vừa không thể rời mắt.",
"Tiếng chuông tháp vang xa, nghe rõ đến rợn người trong đêm."]
SUF=[" trong khi Linh nắm chặt tay áo Nam, Mẹ và Ông Tư đứng sát phía sau, không ai dám nói thêm một lời nào nữa.",
" còn Linh thì thầm bảo Nam bình tĩnh, vì ở Roloc, hoảng loạn luôn khiến mọi luật kỳ lạ trở nên nguy hiểm hơn.",
" khiến Mẹ lo lắng kéo hai đứa lại gần, còn Ông Tư nheo mắt quan sát từng chi tiết nhỏ nhất xung quanh họ.",
" và Nam hiểu rằng nếu bước sai thêm một bước nữa thôi, cả nhà có thể phải trả một cái giá rất đắt.",
" trong lúc gió đêm thổi qua thị trấn Mười Ba, mang theo mùi mưa và tiếng chuông xa xăm không rõ từ đâu tới."]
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

# (id,title,rule,envs,beats[20])
EPS=[
(101,"Chiếc Chìa Khóa Dưới Tháp Đồng Hồ","LUẬT: Chìa khóa dưới tháp chỉ mở được một cánh cửa, và sẽ khóa lại một ký ức",
["clock_tower","house_front","living_room","hallway","market"],[
"Nam nhặt chiếc chìa khóa đen dưới tháp đồng hồ, tay cậu lập tức lạnh buốt, mọi chiếc đồng hồ quanh đó cùng dừng lại",
"Linh chạy tới kéo Nam lùi lại, nhưng chiếc chìa khóa tự quay trong tay cậu, chỉ thẳng về phía nhà không số",
"Ông Tư nói luật của Roloc: chìa khóa dưới tháp chỉ mở một cánh cửa, đổi lại nó sẽ khóa một ký ức",
"Nam cười gượng bảo chỉ là chìa khóa cũ, nhưng ổ khóa vô hình trên ngực cậu bỗng phát sáng đỏ rực lên",
"Mẹ chạy ra, mặt tái đi khi thấy chìa khóa, bà bảo cả nhà phải về ngay trước khi chuông tháp vang",
"Trên đường về, mọi cánh cửa hai bên phố tự hé mở, như đang chờ Nam chọn một cánh để bước vào",
"Linh đếm được mười ba cánh cửa đang mở, cánh cuối cùng không có số, chỉ có dấu tay đen trên gỗ",
"Ông Tư cảnh báo đừng nhìn vào khe cửa, vì thứ bên trong sẽ học được khuôn mặt của người nhìn nó",
"Nam nghe tiếng Linh gọi từ trong cánh cửa không số, dù Linh thật đang đứng ngay cạnh cậu lúc này",
"Mẹ nắm tay Nam thật chặt, lần đầu bà thừa nhận mình từng thấy chiếc chìa khóa này nhiều năm trước",
"Chìa khóa rung mạnh, kéo Nam về phía cửa không số, Linh và Ông Tư phải giữ chặt vai cậu lại",
"Qua khe cửa, Nam thấy một thị trấn giống hệt Roloc, nhưng mọi người đều đi ngược và không có bóng",
"Một cậu bé tóc xanh đứng bên kia cửa, mỉm cười giống hệt Nam, rồi giơ lên chiếc chìa khóa thứ hai",
"Linh hét lên bảo Nam nhắm mắt, vì cậu bé kia đang đếm ngược bằng giọng nói của chính cậu",
"Mẹ nói ký ức bị khóa có thể là của bà, và bà không muốn Nam phải trả giá thay mình",
"Chuông tháp bắt đầu vang, chìa khóa trong tay Nam nóng dần, cánh cửa không số mở rộng thêm một gang",
"Nam quyết định không mở cửa, cậu ném chìa khóa xuống đất, nhưng nó bay ngược lại, cắm thẳng vào ổ khóa vô hình",
"Ánh sáng bùng lên, cánh cửa khép lại, Nam ngã xuống, Linh đỡ cậu, còn Mẹ bật khóc vì nhớ ra điều gì đó",
"Về nhà, Nam phát hiện mình quên mất đường tới tháp đồng hồ, dù cậu đã đi qua đó hàng trăm lần",
"Ông Tư hỏi bạn: nếu chìa khóa mở được mọi cánh cửa nhưng khóa một ký ức, bạn có dám dùng không? Comment nhé"]),
(102,"Bên Kia Cánh Cửa Roloc","LUẬT: Bên kia cửa Roloc, mọi lời nói đều trở thành sự thật sau một phút",
["door_interior","hallway","living_room","bedroom","clock_tower"],[
"Nam tỉnh dậy thấy mình đứng bên kia cánh cửa không số, Linh ở phía bên này đập cửa gọi tên cậu",
"Thị trấn bên kia giống hệt Roloc, chỉ khác mọi biển hiệu đều viết ngược, người dân bước đi không phát ra tiếng",
"Ông Tư nói qua khe cửa: bên kia Roloc, mọi lời nói đều thành sự thật đúng một phút sau đó",
"Nam lỡ nói trời sắp mưa, đúng một phút sau, mưa đen rơi xuống, nhuộm mái tóc xanh của cậu thành màu xám",
"Linh viết giấy luồn qua khe cửa, dặn Nam tuyệt đối không nói điều gì tiêu cực hay nhắc tới cái chết",
"Mẹ ở bên này khóc, bà nói ngày xưa bà từng bước qua cánh cửa ấy và phải bỏ lại một người",
"Nam gặp cậu bé tóc xanh giống hệt mình, cậu bé bảo mình là phần ký ức bị khóa của Nam",
"Cậu bé nói nếu Nam ở lại, Linh bên kia sẽ quên cậu, còn cậu sẽ được sống mãi không già đi",
"Nam thử nói mình muốn về nhà, mặt đất rung lên, một con đường sáng mở ra nhưng dẫn thẳng tới tháp đồng hồ",
"Linh bên này nghe tiếng Nam qua cửa, cô nói cô sẽ chờ, dù phải chờ bao lâu đi nữa",
"Mưa đen làm mọi người bên kia tan thành bóng, cậu bé tóc xanh bắt đầu mờ dần trước mắt Nam",
"Ông Tư bảo Nam phải nói một sự thật đau lòng nhất, cánh cửa mới chịu mở ra cho cậu trở về",
"Nam thú nhận cậu luôn sợ Mẹ giấu chuyện gì đó, và sợ một ngày cả nhà sẽ bỏ rơi mình",
"Cánh cửa rung mạnh, khe sáng mở rộng, Linh thò tay qua nắm lấy tay Nam kéo mạnh về phía mình",
"Cậu bé tóc xanh mỉm cười, đưa Nam một mảnh gương nhỏ, bảo giữ lấy để nhớ đường quay lại",
"Mặt đất bên kia nứt ra, thị trấn ngược bắt đầu sụp xuống, Nam chạy theo con đường sáng tới cánh cửa",
"Nam lao qua khe cửa đúng lúc chuông tháp vang, Linh và Mẹ kéo cậu ngã nhào xuống sàn nhà",
"Cánh cửa không số biến mất khỏi phố, chỉ còn mảnh gương trong tay Nam phản chiếu một con mắt đang chớp",
"Mẹ ôm Nam thật chặt, bà hứa sẽ kể hết bí mật của Roloc vào tối nay, không giấu nữa",
"Linh hỏi bạn: nếu bên kia cửa mọi lời nói thành thật, bạn sẽ nói điều gì đầu tiên? Hãy comment nhé"]),
(103,"Mẹ Và Bí Mật Của Roloc","LUẬT: Ai nghe bí mật của Roloc phải giữ nó, nếu kể lại sẽ mất giọng một ngày",
["living_room","bedroom","hallway","house_front","market"],[
"Mẹ ngồi giữa phòng khách, đặt mảnh gương lên bàn, mảnh gương lập tức hiện lên hình Mẹ thời trẻ",
"Linh và Nam ngồi sát bên Mẹ, Ông Tư khóa hết cửa sổ, bảo tối nay không ai được ra khỏi nhà",
"Mẹ nói luật cũ: ai nghe bí mật của Roloc phải giữ kín, kể lại cho người ngoài sẽ mất giọng một ngày",
"Mẹ kể mười ba năm trước, bà và Ông Tư từng mở cánh cửa không số để cứu thị trấn khỏi cơn mưa đen",
"Người bị bỏ lại bên kia cửa là em trai của Mẹ, cậu bé tóc xanh mà Nam đã gặp hôm qua",
"Nam sững người, hóa ra cậu bé kia mang ký ức của cậu lẫn ký ức của người cậu chưa từng biết",
"Linh hỏi vì sao Mẹ giấu suốt bao năm, Mẹ khóc bảo bà sợ cánh cửa sẽ tìm đến hai đứa",
"Ông Tư thừa nhận chính ông đã khóa ký ức của Mẹ bằng chiếc chìa khóa đen dưới tháp đồng hồ",
"Mảnh gương rung lên, giọng cậu bé vang ra, bảo lễ hội ánh sáng sắp tới là cơ hội cuối cùng",
"Mẹ nói trong lễ hội, mọi cánh cửa của Roloc sẽ mở cùng lúc trong đúng mười ba phút ngắn ngủi",
"Nam quyết định sẽ cứu người cậu của mình, dù phải bước qua cánh cửa không số thêm một lần nữa",
"Linh nắm tay Nam, nói lần này cô sẽ đi cùng, không để Nam một mình bên kia cửa nữa",
"Mẹ hoảng hốt ngăn lại, nhưng Ông Tư bảo hai đứa mang dòng máu của người giữ cửa, chỉ chúng làm được",
"Bên ngoài, mọi đèn đường cùng chớp tắt, một bóng đen cao lớn đứng trước nhà, không có khuôn mặt",
"Bóng đen gõ cửa đúng ba lần, rồi để lại một chiếc lông đen dài và một tấm vé lễ hội cũ",
"Ông Tư nhặt chiếc lông, mặt ông biến sắc, bảo đây là dấu hiệu của người gác chợ ký ức",
"Mẹ ôm hai đứa, bà nói nếu phải chọn, bà thà mất giọng cả đời còn hơn mất thêm người thân",
"Nam cất tấm vé vào túi, mảnh gương sáng lên, hiện ra bản đồ thị trấn với mười ba điểm đang phát sáng",
"Cả nhà nhìn nhau, biết rằng hành trình qua mười ba điểm ấy sẽ bắt đầu ngay sáng ngày mai",
"Ông Tư hỏi bạn: nếu biết bí mật khiến mình mất giọng, bạn có muốn nghe không? Hãy comment lựa chọn nhé"]),
(104,"Bóng Đen Ở Siêu Thị","LUẬT: Trong siêu thị lúc nửa đêm, bóng đen chỉ đuổi theo người nhìn thẳng vào nó",
["supermarket","street_day","living_room","hallway","bus_stop"],[
"Nam và Linh vào siêu thị mua đồ cho lễ hội, đèn bỗng tắt, một bóng đen cao lớn đứng cuối dãy hàng",
"Linh kéo Nam nấp sau kệ bánh, bóng đen bước đi không tiếng động, mọi camera an ninh cùng quay về phía nó",
"Ông Tư gọi điện dặn: bóng đen ở siêu thị chỉ đuổi theo người nhìn thẳng vào nó, tuyệt đối đừng nhìn",
"Nam cúi đầu bước lùi, nhưng bóng đen dừng lại đúng trước mặt cậu, hơi lạnh phả ra từ cơ thể nó",
"Mẹ ở nhà lo lắng gọi liên tục, Linh tắt chuông điện thoại, sợ tiếng động sẽ dẫn bóng đen tới gần hơn",
"Trên kệ hàng, mọi hộp sữa đều in hình thị trấn Roloc, với một cánh cửa đen ở chính giữa bao bì",
"Linh phát hiện điểm phát sáng đầu tiên trên bản đồ chính là siêu thị này, nằm ngay dưới quầy thu ngân",
"Bóng đen đưa tay chỉ về phía quầy thu ngân, như đang mời hai đứa bước tới nhận một món quà",
"Nam nhớ lời Ông Tư, cậu nhìn xuống sàn, thấy bóng của mình đang chỉ ngược lại về phía bóng đen",
"Một nhân viên siêu thị bước ra, mắt nhắm nghiền, miệng lẩm bẩm đếm từ một tới mười ba không ngừng",
"Linh kéo Nam bò dưới kệ hàng tới quầy thu ngân, phía sau tiếng bước chân không tiếng động vẫn bám theo sát",
"Dưới quầy thu ngân có một chiếc hộp nhỏ phát sáng, bên trong là mảnh gương thứ hai của thị trấn",
"Nam vừa chạm vào hộp, mọi đèn siêu thị bật sáng, bóng đen tan thành hàng trăm chiếc lông đen bay khắp nơi",
"Nhân viên mở mắt, ngơ ngác như vừa tỉnh giấc, không nhớ gì về mười phút vừa rồi trong siêu thị",
"Linh nhặt một chiếc lông đen, trên lông khắc dòng chữ nhỏ: điểm thứ hai ở bến xe cuối tuyến",
"Mẹ chạy tới ôm hai đứa, bà bảo bóng đen không làm hại người giữ gương, nó chỉ đang thử lòng can đảm",
"Ông Tư tới nơi, ông nói mỗi điểm phát sáng đều có một người gác, và không phải ai cũng hiền lành",
"Nam ghép hai mảnh gương lại, bản đồ hiện rõ đường tới bến xe, kèm theo giờ khởi hành lúc mười ba giờ",
"Cả nhà ra khỏi siêu thị, phía sau lưng, bóng đen lại xuất hiện trên kính cửa, vẫy tay chào tạm biệt",
"Linh hỏi bạn: nếu gặp bóng đen trong siêu thị, bạn sẽ chạy hay đứng yên nhắm mắt? Comment nhé"]),
(105,"Chuyến Xe Đến Bến Xe Cũ","LUẬT: Xe cuối tuyến chỉ chở người mang theo một ký ức muốn quên nhất",
["bus_stop","street_day","living_room","market","clock_tower"],[
"Nam và Linh tới bến xe cũ, một chiếc xe buýt không số dừng lại, tài xế không có khuôn mặt rõ ràng",
"Linh nắm chặt mảnh gương, tài xế chìa tay ra, bảo mỗi hành khách phải trả vé bằng một ký ức",
"Ông Tư nói luật của chuyến xe cuối tuyến: xe chỉ chở người mang theo ký ức muốn quên nhất của mình",
"Nam nhớ lại ngày cậu bị bạn bè trêu vì tóc xanh, ký ức ấy bay ra thành một tấm vé giấy",
"Linh trả vé bằng ký ức lần cô làm mất chiếc kẹp tóc ngôi sao, nước mắt cô rơi xuống sàn xe",
"Xe lăn bánh qua thị trấn, ngoài cửa sổ là Roloc của mười ba năm trước, Mẹ thời trẻ đang chạy trên phố",
"Mẹ gọi điện, giọng bà run run, bảo đừng xuống xe ở trạm không tên, dù có nghe ai gọi mình",
"Xe dừng ở trạm không tên, một cậu bé tóc xanh đứng chờ, gọi Nam bằng cái tên chỉ Mẹ mới biết",
"Linh giữ chặt Nam lại, cô bảo đó là ký ức đang thử kéo cậu xuống xe để ở lại mãi mãi",
"Tài xế quay đầu lại, lần đầu ông lên tiếng, bảo điểm thứ hai nằm ngay dưới ghế ngồi của Nam",
"Nam cúi xuống, thấy mảnh gương thứ ba dán dưới ghế, bên cạnh là chiếc lông đen thứ hai còn ấm",
"Xe bỗng tăng tốc, mọi hành khách khác tan thành khói, chỉ còn Nam, Linh và tài xế không mặt",
"Linh nhìn qua cửa sổ, thấy Ông Tư đứng ở bến xe thật, đang vẫy tay ra hiệu kéo dây dừng xe",
"Nam kéo dây, xe phanh gấp, cửa mở ra ngay trước bến xe cũ, trời đã tối dù mới chỉ trưa",
"Tài xế đưa Nam tấm vé chưa dùng, bảo vé này sẽ đưa một người từ bên kia cửa trở về nhà",
"Mẹ chạy tới, ôm hai đứa, bà nhận ra tấm vé chính là vé bà đã đánh mất mười ba năm trước",
"Ông Tư ghép mảnh gương thứ ba, bản đồ hiện điểm tiếp theo: lớp học cũ ở trường trung học Roloc",
"Nam cất tấm vé cẩn thận, cậu biết đây là hy vọng lớn nhất để cứu người cậu bị bỏ lại",
"Cả nhà rời bến xe, phía sau, chiếc xe không số biến mất, chỉ còn tiếng chuông xe vang trong gió",
"Ông Tư hỏi bạn: nếu phải trả một ký ức để lên xe, bạn sẽ quên điều gì? Hãy comment nhé"]),
(106,"Hộp Ký Ức Trong Lớp Học","LUẬT: Hộp ký ức trong lớp học chỉ mở khi cả lớp cùng nhớ về một ngày",
["classroom","hallway","living_room","bedroom","market"],[
"Nam và Linh lẻn vào lớp học cũ buổi tối, mọi bàn ghế tự xếp thành vòng tròn quanh một chiếc hộp gỗ",
"Linh chạm vào hộp, tiếng cười của học sinh mười ba năm trước vang lên, dù lớp học hoàn toàn trống rỗng",
"Ông Tư nói luật của hộp ký ức: hộp chỉ mở khi mọi người cùng nhớ về một ngày duy nhất",
"Mẹ đứng ở cửa lớp, bà nhớ ngày lễ hội ánh sáng năm xưa, ngày bà và em trai cùng thả đèn trời",
"Nam và Linh nhắm mắt tưởng tượng ngày ấy, chiếc hộp rung nhẹ, nắp hộp hé mở một khe sáng nhỏ",
"Bên trong hộp là những bức ảnh lớp học, trong ảnh, cậu bé tóc xanh luôn đứng cạnh Mẹ thời trẻ",
"Linh lật mặt sau ảnh, thấy dòng chữ: người giữ cửa thứ ba là cô giáo chủ nhiệm năm ấy",
"Bảng đen tự viết phấn, hiện lên bài học cuối cùng: đừng bao giờ đếm quá mười ba trong lớp này",
"Nam lỡ đếm số bàn trong lớp, tới mười ba thì mọi cửa sổ cùng đóng sầm, đèn lớp tắt phụt",
"Tiếng bước chân đi quanh lớp, một giọng phụ nữ dịu dàng gọi tên Mẹ như gọi học sinh cũ",
"Mẹ bật khóc, bà nhận ra giọng cô giáo, người đã ở lại lớp học này để canh giữ hộp ký ức",
"Cô giáo hiện ra mờ ảo bên bục giảng, bà đưa Mẹ mảnh gương thứ tư và chiếc lông đen thứ ba",
"Bà dặn lễ hội năm nay, người giữ cửa phải đủ bốn người, nếu thiếu một, cánh cửa sẽ nuốt cả thị trấn",
"Linh hỏi người thứ tư là ai, cô giáo chỉ vào Nam, rồi chỉ vào Linh, mỉm cười không nói thêm",
"Nam hiểu hai đứa, Mẹ và Ông Tư chính là bốn người giữ cửa của thế hệ này ở Roloc",
"Đèn lớp sáng trở lại, bàn ghế về vị trí cũ, chỉ còn chiếc hộp trống và mùi phấn thoang thoảng",
"Mẹ ôm bức ảnh lớp học vào ngực, bà hứa sẽ đưa em trai về, dù phải chờ thêm mười ba năm nữa",
"Ông Tư ghép mảnh gương, bản đồ hiện điểm tiếp theo: sạp chợ cũ, nơi bán những món đồ không có giá",
"Cả nhà rời lớp học, phía sau, tiếng chuông trường vang lên một hồi dài như lời chào tạm biệt",
"Linh hỏi bạn: nếu hộp ký ức mở ra, bạn muốn xem lại ngày nào nhất? Hãy comment chia sẻ nhé"]),
(107,"Chiếc Lông Đen Ở Chợ","LUẬT: Ở chợ Roloc, món đồ không có giá phải trả bằng một lời hứa thật lòng",
["market","street_day","living_room","supermarket","forest"],[
"Nam và Linh tới chợ Roloc buổi sáng, một sạp hàng không biển hiệu bán toàn lông đen và gương vỡ",
"Bà chủ sạp không có bóng, bà mỉm cười bảo hai đứa cứ chọn món mình cần, giá cả tính sau",
"Ông Tư dặn luật của chợ: món đồ không có giá phải trả bằng một lời hứa thật lòng, không được nuốt lời",
"Linh thấy mảnh gương thứ năm nằm giữa sạp, bên cạnh là chiếc lông đen lớn nhất hai đứa từng thấy",
"Bà chủ nói mảnh gương này đổi bằng lời hứa: Nam phải hứa không bao giờ bỏ Linh lại một mình",
"Nam hứa ngay không do dự, mảnh gương sáng lên, nhưng một sợi chỉ đỏ xuất hiện quấn quanh cổ tay hai đứa",
"Mẹ tới chợ, bà nhận ra bà chủ sạp chính là người gác chợ ký ức, người đã để lại lông đen trước nhà",
"Bà chủ gật đầu, bảo lễ hội năm nay khác mọi năm, vì người bên kia cửa đã bắt đầu đếm ngược",
"Nam hỏi đếm ngược tới điều gì, bà chủ chỉ lên tháp đồng hồ, kim giờ đang quay ngược rất chậm",
"Chợ bỗng im lặng, mọi người bán hàng cùng quay đầu nhìn về phía tháp, như đang chờ một tín hiệu",
"Linh nắm sợi chỉ đỏ, cô cảm nhận được nhịp tim của Nam, và cả nỗi sợ cậu đang giấu trong lòng",
"Bà chủ tặng thêm một chiếc chuông nhỏ, bảo khi chuông tự reo, nghĩa là cánh cửa sắp mở ra",
"Mẹ cảm ơn bà chủ, bà hứa sẽ giữ lời hứa với em trai, đưa cậu về nhà trong lễ hội này",
"Ông Tư ghép mảnh gương thứ năm, bản đồ hiện điểm tiếp theo: khu rừng ký ức ở rìa thị trấn",
"Nam và Linh rời chợ, sợi chỉ đỏ vẫn nối hai cổ tay, kéo dài ra rồi mờ dần trong nắng",
"Bà chủ sạp biến mất cùng sạp hàng, chỉ còn một chiếc lông đen cắm trên mặt đất nơi bà đứng",
"Linh nhặt chiếc lông, trên lông khắc giờ lễ hội: mười ba giờ, ngày mười ba, tại tháp đồng hồ",
"Cả nhà về chuẩn bị, Mẹ lấy ra bộ đồ lễ hội cũ, Ông Tư mài lại chiếc chìa khóa đen đã gỉ",
"Nam nhìn sợi chỉ đỏ trên tay, cậu biết lời hứa với Linh sẽ là thứ giữ cậu lại với thế giới này",
"Ông Tư hỏi bạn: nếu phải hứa một điều để đổi lấy món đồ quý nhất, bạn hứa gì? Comment nhé"]),
(108,"Đêm Trong Rừng Ký Ức","LUẬT: Trong rừng ký ức, ai gọi tên người đã mất sẽ nghe họ trả lời",
["forest","house_front","living_room","clock_tower","market"],[
"Cả nhà vào rừng ký ức lúc chạng vạng, đom đóm bay thành hàng dài, dẫn đường sâu vào giữa rừng tối",
"Linh nắm sợi chỉ đỏ đi cạnh Nam, Mẹ và Ông Tư đi sau, mỗi người cầm một mảnh gương phát sáng",
"Ông Tư nói luật của rừng: ai gọi tên người đã mất trong rừng này, sẽ nghe họ trả lời thật",
"Mẹ run run gọi tên em trai, từ sâu trong rừng, một giọng cậu bé đáp lại, gọi bà là chị",
"Nam và Linh sững người, giọng nói ấy giống hệt cậu bé tóc xanh bên kia cánh cửa không số",
"Cậu bé bảo mình vẫn ổn, nhưng mỗi năm bên kia cửa, cậu lại quên thêm một khuôn mặt người thân",
"Mẹ khóc, bà hứa lễ hội này sẽ đưa cậu về, dù phải đánh đổi bất cứ điều gì của mình",
"Rừng bỗng nổi gió, đom đóm tắt hết, một vòng tròn cây cổ thụ hiện ra với mảnh gương thứ sáu ở giữa",
"Linh bước vào vòng tròn lấy mảnh gương, mặt đất dưới chân cô hiện lên những dấu chân phát sáng",
"Nam kéo Linh lại kịp lúc, dấu chân ấy dẫn thẳng tới một cánh cửa đen giữa hai thân cây lớn",
"Ông Tư bảo đó là cửa phụ của Roloc, mở nó lúc này sẽ khiến lễ hội bắt đầu sớm hơn dự định",
"Cậu bé trong rừng cảnh báo: người gác cửa bên kia đã biết kế hoạch, hắn đang chờ ở tháp đồng hồ",
"Mẹ hỏi người gác cửa là ai, rừng im lặng thật lâu, rồi mọi cây cùng rung lá như đang sợ hãi",
"Linh ghép mảnh gương thứ sáu, bản đồ gần như hoàn chỉnh, chỉ thiếu mảnh cuối ở phố cũ Roloc",
"Chuông nhỏ trong túi Nam tự reo một tiếng, cả nhà nhìn nhau, biết thời gian không còn nhiều nữa",
"Đom đóm sáng trở lại, dẫn cả nhà ra khỏi rừng, phía sau giọng cậu bé vẫn gọi theo Mẹ",
"Về tới nhà, Mẹ ngồi lặng rất lâu, rồi lấy ra chiếc đèn trời cũ của em trai năm xưa",
"Ông Tư bảo ngày mai cả nhà tới phố cũ lấy mảnh gương cuối, rồi chuẩn bị cho lễ hội ánh sáng",
"Nam nhìn sợi chỉ đỏ, cậu thầm hứa sẽ đưa mọi người về nhà an toàn, không bỏ lại ai nữa",
"Linh hỏi bạn: nếu nghe người thân đã mất trả lời trong rừng, bạn có dám gọi tên họ không? Comment nhé"]),
(109,"Mảnh Gương Ở Phố Cũ","LUẬT: Phố cũ Roloc chỉ hiện ra với người mang theo đủ sáu mảnh gương",
["street_day","market","living_room","hallway","clock_tower"],[
"Sáng hôm sau, cả nhà tới khu phố cũ, nhưng con phố trong bản đồ hoàn toàn không tồn tại trên thực tế",
"Linh giơ sáu mảnh gương lên, ánh sáng phản chiếu mở ra một con phố cổ hiện lên giữa hai dãy nhà",
"Ông Tư nói luật của phố cũ: con phố chỉ hiện ra với người mang theo đủ sáu mảnh gương của thị trấn",
"Phố cũ giống Roloc mười ba năm trước, người dân mặc đồ xưa, không ai nhìn thấy cả nhà đang đi qua",
"Mẹ dừng trước căn nhà cũ của mình, trong sân, Mẹ thời trẻ đang chơi cùng em trai tóc xanh",
"Nam và Linh đứng lặng nhìn, lần đầu hai đứa thấy Mẹ cười vô tư như một cô bé mười bảy tuổi",
"Ông Tư thời trẻ bước ra từ nhà bên cạnh, ông trao cho Mẹ thời trẻ chiếc chìa khóa đen đầu tiên",
"Linh hiểu mọi chuyện bắt đầu từ ngày ấy, ngày cánh cửa không số lần đầu xuất hiện ở Roloc",
"Cuối phố cũ là tiệm gương không biển hiệu, mảnh gương cuối cùng treo ngay giữa cửa tiệm đang phát sáng",
"Chủ tiệm là một ông lão giống hệt Ông Tư, ông bảo mảnh gương cuối đổi bằng ký ức đẹp nhất của Nam",
"Nam nhớ ngày cả nhà cùng ăn cơm, cười đùa bên nhau, ký ức ấy bay ra thành một quả cầu sáng nhỏ",
"Ông lão nhận quả cầu, trao mảnh gương cuối, bảo ký ức đẹp nhất sẽ trở lại khi lễ hội kết thúc",
"Mẹ ôm Nam, bà nói cậu đã hy sinh quá nhiều, nhưng Nam cười bảo cả nhà quan trọng hơn",
"Bảy mảnh gương ghép lại thành một tấm gương tròn hoàn chỉnh, bản đồ lễ hội hiện rõ trên mặt gương",
"Phố cũ mờ dần, cả nhà trở lại phố thật, chuông nhỏ trong túi Nam reo lên ba tiếng liên tiếp",
"Ông Tư nhìn tháp đồng hồ, kim giờ chỉ mười hai giờ năm mươi, lễ hội ánh sáng sắp bắt đầu rồi",
"Cả nhà chạy về chuẩn bị đèn trời, Mẹ mang theo tấm vé xe cũ, Linh giữ chặt sợi chỉ đỏ",
"Nam cầm tấm gương tròn, trong gương, cậu bé tóc xanh đang mỉm cười và vẫy tay chào cả nhà",
"Trời bắt đầu tối, đèn lễ hội khắp Roloc cùng sáng lên, tiếng chuông tháp vang khắp thị trấn nhỏ",
"Linh hỏi bạn: nếu phải đổi ký ức đẹp nhất để cứu người thân, bạn có đổi không? Hãy comment nhé"]),
(110,"Lễ Hội Ánh Sáng Roloc","LUẬT: Trong lễ hội ánh sáng, mười ba cánh cửa mở cùng lúc đúng mười ba phút",
["clock_tower","street_day","market","living_room","house_front"],[
"Lễ hội ánh sáng bắt đầu, mười ba cánh cửa đen cùng xuất hiện quanh tháp đồng hồ, chuông vang mười ba hồi",
"Nam, Linh, Mẹ và Ông Tư đứng bốn góc tháp, mỗi người giữ một mảnh gương, sợi chỉ đỏ nối Nam và Linh",
"Ông Tư nhắc luật cuối: mười ba cánh cửa chỉ mở cùng lúc đúng mười ba phút, quá giờ sẽ đóng vĩnh viễn",
"Mẹ giơ tấm vé xe cũ lên, cánh cửa không số mở ra, cậu bé tóc xanh đứng bên kia, đã lớn hơn trước",
"Linh nắm tay Nam bước tới ngưỡng cửa, sợi chỉ đỏ phát sáng, giữ hai đứa không bị tách ra",
"Người gác cửa bên kia hiện ra, bóng đen cao lớn không mặt, hắn bảo một người phải ở lại thay thế",
"Mẹ bước lên định ở lại thay em trai, nhưng Nam và Linh cùng kéo bà lại, không ai được bỏ lại",
"Ông Tư giơ chiếc chìa khóa đen, ông nói người giữ cửa đời trước mới là người phải trả món nợ này",
"Bóng đen cười vang, mọi cánh cửa rung mạnh, đèn lễ hội khắp thị trấn chớp tắt liên tục không ngừng",
"Nam giơ tấm gương tròn lên, ánh sáng lễ hội hội tụ vào gương, chiếu thẳng vào bóng đen không mặt",
"Bóng đen tan dần, để lộ khuôn mặt một ông lão buồn bã, chính là người giữ cửa đầu tiên của Roloc",
"Ông lão nói hắn chỉ muốn được về nhà, mười ba năm giữ cửa đã khiến hắn quên mất tên mình",
"Mẹ đưa tấm vé xe cho ông lão, bảo vé này đưa một người trở về, và người đó chính là ông",
"Cậu bé tóc xanh bước qua cửa, ôm chầm lấy Mẹ, hai chị em khóc nức nở sau mười ba năm xa cách",
"Ông lão cầm vé bước vào ánh sáng, mỉm cười cảm ơn, rồi tan thành hàng ngàn đốm sáng bay lên trời",
"Mười ba cánh cửa cùng khép lại, đèn trời khắp Roloc bay lên, ký ức đẹp nhất của Nam trở lại nguyên vẹn",
"Nam và Linh nhìn nhau cười, sợi chỉ đỏ mờ dần rồi biến mất, lời hứa đã được giữ trọn vẹn",
"Cả nhà đứng dưới tháp đồng hồ, người cậu tóc xanh giờ đã là một thanh niên, vẫn cười giống hệt Nam",
"Mẹ nói từ nay Roloc sẽ không còn cánh cửa nào nữa, thị trấn Mười Ba cuối cùng cũng được bình yên",
"Ông Tư hỏi bạn: nếu lễ hội mở ra cánh cửa về quá khứ, bạn có bước qua không? Hãy comment nhé"]),
]

CODES=[["NLMO"],["NL"],["NLO"],["NL"],["NLM"],["NL"],["LMO"],["NL"],["NM"],["NLMO"]]
for eid,title,rule,envs,beats in EPS:
 assert len(beats)==20,(eid,len(beats))
 slug=f"{eid}_{slugify(title)}"
 scenes=[]
 for i,beat in enumerate(beats,1):
  narr=beat.rstrip('.')+'.'
  if len(narr.split())<25:
   need=26-len(narr.split())
   narr=narr+' '+' '.join(FILL[(i+eid)%len(FILL)].split()[:need]).rstrip('.,')+'.'
  env=envs[(i-1)%len(envs)]
  if i==1: codes="NLMO"
  elif i==3: codes="NLO"
  elif i in (17,18,19,20): codes="NLMO"
  elif i%4==0: codes="NLM"
  elif i%4==2: codes="NL"
  else: codes="NLO" if i%3==0 else "NL"
  chars=[]
  for j,code in enumerate(codes):
   x,z,ry=POS[j%4]
   act='point' if i%4==1 and j==0 else 'wave' if i==20 and j==0 else 'idle'
   c={"who":WHO[code],"x":x,"z":z,"ry":ry,"expr":exprs(i,len(codes))[j],"action":act}
   if act in ("point","wave"): c.update(at=0.25,span=0.5)
   chars.append(c)
  sub=re.split(r'[.:,]',beat)[0][:42].strip()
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
