#!/usr/bin/env python3
# Convert 481-490 Roloc titles ChatGPT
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

# fields: id,title,rule, obj, hook, bad, good, helped, reward, lesson, question
DATA=[
(481,"Khi Roloc Cấm Mang Theo Bóng","LUẬT: Cấm mang theo bóng, bóng của ai phải để lại ở cửa nhà",
 "chiếc bóng đen nằm ở cửa nhà số mười ba","Sáng nay Nam bước ra cửa, cái bóng của cậu tự tách ra nằm lì trước thềm không chịu đi theo, Linh và Mẹ hoảng hốt, Ông Tư bảo hôm nay Roloc cấm mang theo bóng.",
 "Nam cố kéo cái bóng đi học cho bằng được, bóng nặng như đá ghì cậu ngã nhào giữa sân nhà luôn",
 "Nam để bóng ở cửa, đi nhẹ nhàng không bóng, chào hỏi mọi người bằng nụ cười thật tươi",
 "bà cụ hàng xóm sợ mất bóng của mình","cái bóng tự quay về đúng lúc hoàng hôn, cả nhà nhẹ nhõm, phố chiều vàng óng ấm áp lạ thường",
 "bóng không mang theo được, buông bỏ điều nặng nề mới bước đi nhẹ nhàng được","Một ngày không có bóng, bạn sẽ thấy thế nào vậy bạn ơi này?"),
(482,"Khi Roloc Cấm Ngủ Quá Ba Tiếng","LUẬT: Cấm ngủ quá ba tiếng, chuông tháp sẽ gọi dậy đúng giờ",
 "chiếc đồng hồ báo thức trên đầu giường","Nam ngủ nướng quá ba tiếng, chuông tháp đồng hồ bỗng vang ngay trong phòng ngủ kéo cậu bật dậy, Linh và Mẹ cười nghiêng ngả, Ông Tư bảo Roloc cấm ngủ quá ba tiếng rồi.",
 "Nam trùm chăn ngủ tiếp mặc kệ chuông reo, chuông càng reo to làm cả nhà không ngủ được nữa",
 "Nam dậy sớm tập thể dục, phụ Mẹ nấu bữa sáng, học bài xong vẫn còn thời gian chơi",
 "Linh cũng hay ngủ nướng cuối tuần","ngày dài ra kỳ lạ, cả nhà làm xong bao việc, tối đến ngủ ngon sâu giấc hơn hẳn mọi ngày",
 "ngủ quá ba tiếng bị chuông gọi, dậy sớm mới có ngày dài trọn vẹn được","Bạn ngủ mấy tiếng mỗi đêm vậy, kể cho mình nghe nhé bạn ơi?"),
(483,"Khi Roloc Cấm Chạm Vào Màu Đỏ","LUẬT: Cấm chạm vào màu đỏ, chạm vào là tay nhuộm đỏ cả ngày",
 "quả táo đỏ mọng trên bàn ăn","Linh vừa chạm vào quả táo đỏ, bàn tay cô bé nhuộm đỏ rực không rửa sạch được, Nam và Mẹ sững sờ nhìn, Ông Tư bảo hôm nay Roloc cấm chạm vào màu đỏ rồi đấy.",
 "Nam tò mò chạm hết đồ đỏ trong nhà, hai tay đỏ chót như đeo găng tay, rửa mãi không sạch",
 "Cả nhà dùng găng tay vải, phân loại đồ đỏ để riêng, nấu ăn cẩn thận không chạm trực tiếp",
 "bác bán cà chua ngoài chợ sớm","tay hết đỏ đúng lúc mặt trời lặn, bữa cơm tối rực rỡ sắc màu, cả nhà cười vang vui vẻ",
 "màu đỏ cấm chạm càng tò mò càng dính, cẩn thận mới tránh được rắc rối cả ngày","Màu nào bạn thích nhất vậy, bình luận cho mình biết nhé bạn ơi?"),
(484,"Khi Roloc Cấm Đi Giật Lùi","LUẬT: Cấm đi giật lùi, ai đi lùi sẽ quay về điểm xuất phát",
 "con hẻm nhỏ dẫn ra phố chính","Nam đi giật lùi trêu Linh, bỗng chốc cậu quay về đúng cửa nhà như chưa từng bước đi, Mẹ và Ông Tư nhìn nhau, Roloc hôm nay cấm đi giật lùi rồi các con ạ.",
 "Nam cố đi lùi qua hẻm cho nhanh, cứ lùi một bước lại về đầu hẻm, mệt nhoài không tiến được",
 "Nam quay mặt đi thẳng về phía trước, nhìn đường cẩn thận, đến trường sớm hơn mọi ngày luôn",
 "cậu bạn nhỏ hay đi lùi khoe tài","con hẻm mở ra phố mới đẹp lạ, cả nhà đi dạo khám phá, ai cũng háo hức vui mừng khôn xiết",
 "đi giật lùi chỉ quay về chỗ cũ, nhìn về phía trước mới đến được nơi mình muốn","Điều gì bạn cần ngừng nhìn lại phía sau vậy bạn ơi này nhé?"),
(485,"Khi Roloc Cấm Nói Dối","LUẬT: Cấm nói dối, nói dối là mũi dài thêm một phân ngay",
 "chiếc gương soi trong phòng khách","Nam nói dối Mẹ là đã làm bài tập xong, mũi cậu dài thêm một phân trước gương, Linh ôm bụng cười, Ông Tư bảo Roloc hôm nay cấm nói dối, ai dối mũi dài ngay.",
 "Nam quanh co chối lỗi làm vỡ ly, mũi dài dần chạm cả vào cửa, xấu hổ không dám ra đường",
 "Nam thú nhận mọi lỗi thật lòng, xin lỗi Mẹ và Linh, mũi ngắn dần trở lại bình thường",
 "bạn cùng lớp hay nói dối chuyện nhỏ","mũi Nam trở lại như cũ, cả nhà tin tưởng nhau hơn, bữa cơm tối ấm áp tiếng cười yêu thương",
 "nói dối mũi dài thêm, nói thật lòng mới giữ được khuôn mặt và lòng tin","Lời thật nào khó nói nhất với bạn vậy, kể nghe nhé bạn ơi?"),
(486,"Khi Roloc Cấm Quên Tên Mình","LUẬT: Cấm quên tên mình, quên tên là người khác gọi không nghe thấy",
 "tấm bảng tên treo trước cửa lớp","Linh bỗng quên mất tên mình giữa lớp học, bạn bè gọi mãi cô bé không nghe thấy gì, Nam và Mẹ lo lắng chạy đến, Ông Tư bảo Roloc cấm quên tên mình hôm nay rồi.",
 "Nam trêu chọc gọi Linh bằng tên khác, Linh càng hoang mang lạc lõng giữa sân trường đông người luôn",
 "Nam viết tên Linh lên bảng, kể kỷ niệm hai anh em, Linh nhớ lại tên mình mỉm cười rạng rỡ",
 "cậu bạn mới chuyển trường chưa ai nhớ tên","cả lớp gọi tên nhau thân thiết hơn, Linh tự tin giới thiệu mình, bạn mới cũng có thêm nhiều bạn",
 "quên tên mình là lạc lõng, nhớ mình là ai mới nghe được tiếng gọi yêu thương","Tên của bạn có ý nghĩa gì vậy, bình luận kể mình nghe nhé?"),
(487,"Khi Roloc Cấm Ăn Sau Tiếng Chuông","LUẬT: Cấm ăn sau tiếng chuông, chuông reo là phải dừng bữa ngay",
 "mâm cơm tối thơm phức giữa nhà","Chuông tháp vừa reo, mâm cơm tối bỗng bị tấm kính vô hình che kín không ai gắp được nữa, Nam và Linh ngơ ngác, Mẹ và Ông Tư bảo Roloc cấm ăn sau tiếng chuông rồi.",
 "Nam cố gắp trộm miếng thịt sau chuông, đũa xuyên qua kính rơi xuống bàn, bụng đói meo cả tối",
 "Cả nhà ăn đúng giờ trước chuông, nấu vừa đủ không thừa, ngồi trò chuyện sau bữa cơm ấm cúng",
 "bác hàng xóm hay ăn khuya một mình","bữa cơm đúng giờ ngon lạ thường, cả nhà khỏe mạnh ngủ ngon, sáng dậy ai cũng tràn đầy năng lượng",
 "ăn sau chuông bị ngăn lại, ăn đúng giờ mới ngon và khỏe mạnh được lâu dài","Bạn thường ăn tối lúc mấy giờ vậy, kể cho mình nghe nhé?"),
(488,"Khi Roloc Cấm Mở Mắt Dưới Nước","LUẬT: Cấm mở mắt dưới nước, mở mắt là thấy thành phố dưới đáy hồ",
 "hồ nước trong xanh sau nhà ông Tư","Nam lặn xuống hồ mở mắt, bỗng thấy cả thành phố thu nhỏ lấp lánh dưới đáy nước sâu, Linh và Mẹ gọi mãi cậu không lên, Ông Tư bảo Roloc cấm mở mắt dưới nước hôm nay.",
 "Nam lặn đi lặn lại ngắm thành phố đáy hồ, suýt hết hơi làm cả nhà hoảng hốt kéo cậu lên bờ",
 "Nam bơi trên mặt nước an toàn, đeo kính bơi của Linh, ngắm cá bơi mà không lặn sâu nữa",
 "Linh sợ nước chưa dám tập bơi","hồ nước trong veo cá bơi tung tăng, Linh tập bơi được một đoạn, cả nhà vỗ tay chúc mừng cô bé",
 "mở mắt dưới nước thấy điều kỳ lạ nhưng nguy hiểm, an toàn vẫn quan trọng hơn tò mò","Bạn có biết bơi không vậy, bình luận cho mình biết nhé bạn?"),
(489,"Khi Roloc Cấm Đứng Yên Quá Lâu","LUẬT: Cấm đứng yên quá lâu, đứng yên là chân mọc rễ xuống đất",
 "sân trường rộng dưới nắng sớm","Nam đứng yên chờ bạn quá lâu, hai chân cậu mọc rễ nhỏ bám chặt xuống sân trường không nhúc nhích được, Linh và Mẹ hoảng hốt chạy đến, Ông Tư bảo Roloc cấm đứng yên quá lâu.",
 "Nam cố đứng yên thách thức luật Roloc, rễ mọc dài hơn ghì chặt cậu, bạn bè phải kéo mãi mới ra",
 "Nam đi lại vận động liên tục, rủ bạn bè chơi đuổi bắt, giúp thầy cô dọn sân trường sạch đẹp",
 "bác bảo vệ trường hay đứng một chỗ","sân trường rộn ràng tiếng cười vận động, ai cũng khỏe khoắn, rễ cây tan biến thành hoa nhỏ xinh",
 "đứng yên quá lâu chân mọc rễ, vận động mỗi ngày mới khỏe mạnh dẻo dai được","Hôm nay bạn đã vận động được bao nhiêu rồi vậy bạn ơi này?"),
(490,"Khi Roloc Cấm Nhìn Lên Trời","LUẬT: Cấm nhìn lên trời, nhìn lên là thấy điều chưa nên thấy",
 "bầu trời chiều rực rỡ trên tháp đồng hồ","Linh ngước nhìn lên trời, bỗng thấy những dòng chữ vàng viết tên mọi người bay lơ lửng trên mây, Nam và Mẹ vội kéo cô bé cúi xuống, Ông Tư bảo Roloc cấm nhìn lên trời hôm nay.",
 "Nam tò mò ngước nhìn mãi tìm tên mình trên mây, mắt hoa lên suýt ngã giữa quảng trường đông người luôn",
 "Cả nhà nhìn xuống đất trồng hoa, chăm sóc khu vườn nhỏ, niềm vui ở ngay dưới chân mình thôi",
 "bà cụ thích ngắm mây mỗi chiều","khu vườn nở hoa rực rỡ, bầu trời chiều đẹp dịu dàng, cả nhà ngắm hoàng hôn bên nhau hạnh phúc",
 "nhìn lên trời thấy điều chưa nên thấy, trân trọng điều trước mắt mới bình yên được","Điều đẹp nhất trước mắt bạn hôm nay là gì vậy bạn ơi này?"),
]

def scenes_for(d):
 eid,title,rule,obj,hook,bad,good,helped,reward,lesson,question=d
 T=[
  hook,
  f"Cả nhà quây quần quanh {obj}, ai cũng tò mò không hiểu vì sao chuyện lạ lại xảy ra đúng hôm nay, không khí trong nhà bỗng lặng đi đầy hồi hộp lo lắng.",
  f"Ông Tư chậm rãi giải thích luật Roloc mới của thị trấn: {rule.split(': ',1)[1]}.",
  f"Nam thử làm ngược lại ngay lập tức, {bad}, hậu quả xảy ra rõ ràng trước mắt cả nhà, Linh nắm chặt tay Mẹ lo lắng nhìn anh trai của mình.",
  f"Linh kéo tay anh lại khuyên đừng thử nữa, cô bé nhận ra luật này chạm đúng thói quen xấu của cả nhà bấy lâu nay mà không ai chịu sửa đổi cả đâu.",
  f"Mẹ bình tĩnh bảo hai con thử làm điều ngược lại, {good}, kỳ lạ là mọi thứ bắt đầu thay đổi tốt lên từng chút một trước mắt cả nhà mình luôn rồi.",
  f"Ông Tư nhắc lại luật lần thứ hai, dặn hai cháu rằng {lesson}, giá của bài học này không hề rẻ chút nào đâu các cháu yêu quý của ông ạ.",
  f"Linh cũng thử làm theo, cô bé giúp đỡ {helped} bằng cả tấm lòng, niềm vui lan tỏa khắp xung quanh, ai nhìn thấy cũng mỉm cười ấm áp theo hai anh em nhỏ.",
  f"Hàng xóm nghe chuyện lạ chạy đến xem, ai cũng thử áp dụng luật mới vào nhà mình, thị trấn Mười Ba hôm ấy rộn ràng tiếng cười và những điều kỳ diệu nhỏ bé.",
  f"Một người trong xóm không tin, cố tình làm ngược lại như Nam lúc đầu, hậu quả đến ngay lập tức làm ông hoảng hốt hứa sẽ thay đổi từ hôm nay luôn rồi đấy.",
  f"Ông Tư nhắc luật lần thứ ba, nói rằng ở Mười Ba không có gì miễn phí, điều tốt đẹp luôn đổi bằng sự thay đổi thật lòng của chính mình mỗi ngày thôi.",
  f"Cả nhà cùng nhau sửa lại thói quen cũ, Nam và Linh chia nhau việc, Mẹ mỉm cười nhìn hai con trưởng thành hơn hẳn chỉ sau một ngày kỳ lạ này luôn rồi.",
  f"Buổi chiều {obj} bỗng phát sáng dịu dàng, phần thưởng của luật Roloc xuất hiện: {reward}, cả nhà reo lên vui mừng ôm chầm lấy nhau hạnh phúc vô cùng luôn rồi đấy.",
  f"Linh vẽ lại câu chuyện hôm nay vào cuốn sổ tay nhỏ, bức tranh nhắc cả nhà nhớ bài học quý giá này mỗi khi thói quen cũ quay lại cám dỗ mình nữa nhé.",
  f"Mẹ nấu bữa cơm ngon đãi cả nhà mừng ngày đặc biệt, Ông Tư kể thêm chuyện xưa của thị trấn, bữa cơm hôm ấy ấm áp đầy tiếng cười yêu thương trìu mến nhất luôn.",
  f"Đêm xuống cả nhà đi ngủ với lòng nhẹ nhõm, Nam nằm nghĩ về bài học hôm nay, cậu hứa với chính mình sẽ không quay lại thói quen cũ nữa đâu nhé mọi người.",
  f"Sáng hôm sau thử thách mới lại đến, Nam suýt nữa làm theo thói quen cũ, Linh nhắc anh nhớ luật Roloc, cậu dừng lại kịp lúc và chọn làm điều đúng đắn nhất.",
  f"Nhờ lựa chọn đúng đắn ấy, {reward} lại xuất hiện rực rỡ hơn trước, cả nhà và hàng xóm vỗ tay chúc mừng hai anh em nhỏ của thị trấn Mười Ba yên bình này.",
  f"Ông Tư ghi luật mới vào cuốn sổ dày của ông, dặn hai cháu hãy kể bài học này cho bạn bè nghe, điều tốt đẹp chia sẻ ra sẽ nhân lên gấp nhiều lần nữa.",
  f"{question} Bình luận câu trả lời của bạn để luật Roloc hôm nay cũng mang điều tốt đẹp đến nhà bạn nhé mọi người thân mến ơi, hẹn gặp lại tập sau!",
 ]
 assert len(T)==20
 return list(zip(ENVS,CODES,T))

for d in DATA:
 eid,title,rule=d[0],d[1],d[2]
 slug=f"{eid}_{slugify(title)}"
 scenes=[]
 for i,(env,codes,narr) in enumerate(scenes_for(d),1):
  w=len(narr.split())
  if w<25: narr=narr+' '+PAD[25-w]
  if len(narr.split())>27: narr=' '.join(narr.split()[:27]).rstrip(',;')+'.'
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
