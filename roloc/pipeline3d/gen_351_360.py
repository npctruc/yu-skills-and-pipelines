#!/usr/bin/env python3
# Convert 351-360 Roloc (ChatGPT titles 351-360)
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
(351,"Chiếc Gương Không Phản Chiếu Khuôn Mặt","LUẬT: Gương chỉ hiện khuôn mặt thật khi người soi dám nói thật lòng mình, ai giấu giếm gương sẽ trống trơn không hiện bóng ai trong đó nữa",
 "chiếc gương lớn trong phòng khách","Nam soi gương buổi sáng, chiếc gương trống trơn không hiện khuôn mặt cậu, chỉ thấy căn phòng phía sau, Linh và Mẹ đứng cạnh cũng biến mất khỏi gương luôn rồi.",
 "Nam giấu chuyện làm vỡ bình hoa rồi đổ lỗi cho con mèo hàng xóm","Nam thú nhận với Mẹ chuyện bình hoa và tự dọn dẹp mảnh vỡ cẩn thận",
 "Mẹ của Nam","khuôn mặt Nam hiện rõ trong gương, sáng rạng rỡ hơn bao giờ hết luôn","gương chỉ soi được người dám sống thật lòng với chính mình và mọi người","Điều thật lòng nào bạn chưa dám nói ra để gương hiện lại khuôn mặt mình?"),
(352,"Chiếc Đồng Hồ Đếm Những Lần Bỏ Lỡ","LUẬT: Đồng hồ đếm ngược mỗi lần bỏ lỡ cơ hội tốt, ai nắm lấy cơ hội kịp lúc kim đồng hồ sẽ quay chậm lại, bỏ lỡ mãi thời gian sẽ hết sạch",
 "chiếc đồng hồ treo tường nhà Nam","Đồng hồ treo tường bỗng chạy nhanh gấp mười lần, kim giờ quay vù vù, Nam và Linh hoảng hốt nhìn thời gian trôi mất, Mẹ gọi hai con mà không kịp nữa rồi.",
 "Nam trì hoãn mọi việc, bỏ lỡ buổi học nhóm và trận bóng với bạn bè","Nam làm ngay việc quan trọng nhất và đến đúng hẹn với bạn bè của mình",
 "bạn bè của Nam","kim đồng hồ quay chậm lại dịu dàng, buổi chiều dài ra ấm áp lạ thường luôn","cơ hội bỏ lỡ không quay lại, nắm lấy kịp lúc thời gian sẽ ở bên mình","Cơ hội nào bạn đang bỏ lỡ mà cần nắm lấy ngay hôm nay vậy bạn ơi?"),
(353,"Cơn Mưa Chỉ Rơi Trên Những Điều Bị Lãng Quên","LUẬT: Mưa chỉ rơi trên những điều bị lãng quên, ai nhớ lại và chăm sóc điều cũ kỹ, mưa sẽ tạnh và nắng ấm sẽ trở lại với nơi ấy ngay",
 "cơn mưa lạ trên mái nhà cũ","Mưa rơi đúng trên mái nhà kho cũ kỹ mà không rơi nơi khác, Nam và Linh ướt sũng đứng nhìn, Mẹ ngạc nhiên vì trời xung quanh vẫn nắng chang chang luôn.",
 "cả nhà quên mất nhà kho chứa đồ kỷ niệm của ông bà từ nhiều năm nay","cả nhà dọn dẹp nhà kho, sửa mái và kể lại chuyện xưa cho hai cháu nghe",
 "những kỷ niệm của ông bà","mưa tạnh hẳn, nắng vàng chiếu xuống nhà kho sạch sẽ ấm áp vô cùng luôn rồi","điều bị lãng quên sẽ bị mưa làm ướt, nhớ lại chăm sóc nắng sẽ về","Điều quý giá nào nhà bạn đang lãng quên cần nhớ lại chăm sóc ngay hôm nay?"),
(354,"Những Bức Thư Không Thể Được Gửi","LUẬT: Thư chỉ gửi được khi người viết nói thật điều trong lòng, viết lời sáo rỗng thư sẽ quay về hộp thư, không bao giờ tới tay người nhận được đâu",
 "hộp thư đỏ trước cổng nhà","Linh bỏ thư vào hộp thư, sáng hôm sau thư lại nằm trước cửa nhà, phong bì nguyên vẹn chưa mở, Nam và Mẹ nhìn nhau không hiểu vì sao thư quay về vậy.",
 "Linh viết thư cảm ơn cô giáo bằng lời mẫu có sẵn, chẳng có cảm xúc thật nào","Linh viết lại bức thư bằng lời thật lòng kể kỷ niệm với cô giáo kính yêu",
 "cô giáo của Linh","bức thư bay đi nhẹ nhàng và cô giáo hồi âm đầy yêu thương ấm áp luôn","lời thật lòng mới tới được trái tim người nhận, lời sáo rỗng sẽ quay về","Bạn muốn viết thư thật lòng cho ai mà chưa dám gửi đi vậy bạn ơi?"),
(355,"Thành Phố Của Những Màu Sắc Đổi Chỗ","LUẬT: Màu sắc trong phố đổi chỗ khi mọi người chỉ nhìn mọi thứ theo một cách, ai chịu nhìn bằng góc nhìn mới, màu sắc sẽ trở lại đúng chỗ của mình",
 "con phố đầy màu sắc lạ lùng","Sáng nay cây xanh thành màu tím, trời xanh thành màu hồng, Nam và Linh dụi mắt tưởng mình mơ, Mẹ và hàng xóm chạy ra phố nhìn cảnh tượng kỳ lạ này.",
 "Nam cãi nhau với Linh vì chỉ khăng khăng ý mình đúng, không nghe em gái","Nam lắng nghe Linh giải thích và nhìn sự việc bằng góc nhìn của em gái mình",
 "Linh em gái Nam","màu sắc trở lại đúng chỗ, phố xá rực rỡ đẹp hơn cả ngày thường luôn rồi","nhìn bằng góc nhìn mới thế giới sẽ đúng màu, cố chấp mọi thứ sẽ đảo lộn","Bạn có đang nhìn ai đó chỉ bằng một góc nhìn cũ kỹ nào không vậy?"),
(356,"Những Chiếc Hộp Chứa Đựng Tiếng Cười","LUẬT: Hộp chỉ chứa được tiếng cười thật lòng chia sẻ với người khác, ai giữ tiếng cười cho riêng mình, hộp sẽ rỗng tuếch và niềm vui cũng biến mất theo luôn",
 "chiếc hộp gỗ nhỏ của Ông Tư","Ông Tư mở chiếc hộp gỗ, tiếng cười trong trẻo bay ra khắp phòng, Nam và Linh cười theo không dứt, Mẹ ngạc nhiên hỏi hộp chứa gì mà vui đến thế này vậy.",
 "Nam giữ chuyện vui cho riêng mình, không kể cho bạn bè nghe bao giờ cả","Nam kể chuyện vui cho cả lớp nghe và chia sẻ niềm vui với mọi người xung quanh",
 "bạn bè cùng lớp","chiếc hộp đầy ắp tiếng cười mới, mở ra là cả nhà vui suốt buổi tối luôn","tiếng cười chia sẻ sẽ nhân lên, giữ riêng niềm vui sẽ tan biến mất thôi","Chuyện vui nào bạn sẽ chia sẻ với mọi người hôm nay vậy bạn ơi?"),
(357,"Khu Vườn Của Những Hạt Giống Vô Hình","LUẬT: Hạt giống vô hình chỉ nảy mầm khi gieo bằng việc tốt thầm lặng, ai khoe khoang việc tốt hạt sẽ khô héo, làm tốt lặng lẽ hoa sẽ nở rực rỡ nhất",
 "khu vườn sau nhà Ông Tư","Ông Tư gieo hạt giống vô hình xuống đất, Nam và Linh nhìn mãi không thấy hạt đâu, Mẹ tò mò hỏi vườn trống trơn thế này trồng được gì hả ông ơi.",
 "Nam làm việc tốt rồi khoe khắp xóm, mong mọi người khen ngợi mình thật nhiều","Nam lặng lẽ tưới cây cho hàng xóm đi vắng mà không kể với ai cả đâu",
 "bà cụ hàng xóm","khu vườn nở đầy hoa rực rỡ thơm ngát, ai đi qua cũng trầm trồ khen ngợi luôn","việc tốt thầm lặng là hạt giống quý nhất, khoe khoang hoa sẽ héo khô thôi","Việc tốt thầm lặng nào bạn sẽ gieo hôm nay mà không khoe với ai vậy?"),
(358,"Những Chiếc Ghế Chỉ Dành Cho Người Biết Lắng Nghe","LUẬT: Ghế chỉ vững chắc cho người biết lắng nghe người khác nói hết, ai cắt ngang lời người khác ghế sẽ lung lay, lắng nghe trọn vẹn ghế sẽ êm ái nhất",
 "chiếc ghế gỗ trong phòng khách","Nam ngồi xuống ghế nói chen ngang lời Linh, chiếc ghế bỗng lung lay suýt đổ, cậu ngã chúi xuống sàn, Linh và Mẹ giật mình chạy đến đỡ cậu dậy ngay lập tức.",
 "Nam hay cắt ngang lời mọi người, chưa nghe hết đã vội tranh cãi đúng sai","Nam ngồi yên lắng nghe Linh và Mẹ nói hết câu rồi mới nhẹ nhàng đáp lại",
 "Linh và Mẹ","chiếc ghế êm ái vững chắc, cả nhà trò chuyện ấm áp hiểu nhau hơn nhiều luôn","lắng nghe trọn vẹn là món quà quý nhất dành cho người mình yêu thương nhất","Hôm nay bạn sẽ lắng nghe ai nói hết câu mà không cắt ngang vậy bạn?"),
(359,"Ngày Mọi Người Đều Đổi Nghề","LUẬT: Hôm nay mọi người phải làm nghề của người khác một ngày, ai coi thường nghề người khác sẽ vất vả gấp bội, ai trân trọng sẽ học được điều quý giá",
 "khu chợ đông đúc buổi sáng","Sáng nay Mẹ thành bác bán rau, Ông Tư thành thầy giáo, Nam và Linh ngơ ngác nhìn cả thị trấn đổi nghề, ai cũng lóng ngóng với công việc mới lạ lùng này luôn.",
 "Nam chê nghề quét rác vất vả thấp kém, không thèm chào bác lao công mỗi sáng","Nam phụ bác lao công quét phố và cảm ơn bác giữ đường sạch đẹp mỗi ngày",
 "bác lao công trong xóm","cả thị trấn hiểu và trân trọng nghề của nhau, phố xá vui vẻ ấm áp lạ thường","mỗi nghề đều đáng trân trọng, đổi chỗ mới hiểu vất vả của người khác thật nhiều","Bạn muốn thử làm nghề của ai một ngày để hiểu họ hơn vậy bạn ơi?"),
(360,"Chiếc Cầu Nối Những Lời Cảm Ơn","LUẬT: Cầu chỉ bắc qua sông khi hai bờ cùng nói lời cảm ơn nhau, ai quên cảm ơn cầu sẽ đứt đoạn, cảm ơn thật lòng cầu sẽ vững chắc dài lâu mãi",
 "chiếc cầu qua sông cuối thị trấn","Chiếc cầu qua sông bỗng đứt đoạn giữa chừng, Nam và Linh đứng bờ này gọi Mẹ bờ bên kia, Ông Tư nhìn dòng sông chảy xiết mà lo lắng vô cùng luôn rồi.",
 "Nam nhận quà và sự giúp đỡ của mọi người mà quên nói lời cảm ơn bao giờ","Nam cảm ơn Mẹ, Linh, Ông Tư và hàng xóm đã giúp đỡ mình bấy lâu nay",
 "cả thị trấn Mười Ba","chiếc cầu bắc lại vững chắc, hai bờ sông nối liền bằng những lời cảm ơn ấm áp","lời cảm ơn thật lòng bắc được cây cầu nối mọi khoảng cách xa xôi nhất đời","Hôm nay bạn sẽ nói lời cảm ơn thật lòng với ai đầu tiên vậy bạn ơi?"),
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
