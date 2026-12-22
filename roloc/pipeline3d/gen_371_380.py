#!/usr/bin/env python3
# Convert 371-380 Roloc (10 new rules, self-created)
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
(371,"Cái Dây Không Thể Cởi","LUẬT: Dây chỉ cởi khi hai người cùng tháo từng nút chậm rãi và nói lời cảm ơn, giật mạnh một mình dây sẽ siết chặt thêm không cách nào gỡ ra được nữa đâu",
 "sợi dây thừng buộc cổng nhà","Nam giật mạnh sợi dây buộc cổng, nút dây bỗng siết chặt cứng như đá, cổng không mở được, Linh và Mẹ đứng sau nhìn cậu lo lắng trong buổi sáng vội vã đến trường.",
 "Nam lúc nào cũng muốn giải quyết mọi rắc rối một mình thật nhanh không cần ai giúp","Nam nhờ Linh cùng tháo từng nút dây chậm rãi và cảm ơn em gái đã giúp mình",
 "Linh tháo dây cùng anh","sợi dây tự tuột ra mềm mại, cổng mở đón nắng sớm vàng ươm khắp sân nhà nhỏ","rắc rối khó nhất cũng gỡ được khi hai người cùng bình tĩnh tháo từng nút một","Nút thắt nào trong đời bạn đang cần người khác cùng gỡ vậy bạn ơi?"),
(372,"Lời Xin Lỗi Bị Trả Lại","LUẬT: Lời xin lỗi nói cho qua chuyện sẽ bị trả lại nguyên vẹn, chỉ xin lỗi thật lòng và sửa lỗi, lời xin lỗi mới được người kia nhận lấy trọn vẹn",
 "bức thư xin lỗi của Nam","Nam nói xin lỗi qua loa với Linh, lời nói bỗng hóa thành tờ giấy bay ngược dán vào trán cậu, Mẹ và Linh ngơ ngác nhìn dòng chữ hiện rõ trên trán Nam.",
 "Nam xin lỗi cho xong chuyện rồi lại tái phạm lỗi cũ hết lần này đến lần khác","Nam xin lỗi thật lòng với Linh và tự tay sửa lại món đồ mình làm hỏng",
 "Linh tha thứ cho anh","tờ giấy trên trán tan thành cánh hoa bay đi, hai anh em ôm nhau cười thật tươi","xin lỗi thật lòng kèm sửa lỗi mới được nhận, nói cho qua chỉ bị trả lại","Lời xin lỗi nào bạn nói cho qua mà chưa sửa lỗi vậy bạn ơi này?"),
(373,"Con Đường Chỉ Nhớ Người Chậm","LUẬT: Đường Roloc chỉ hiện rõ với người đi chậm quan sát, chạy vội đường sẽ mờ dần rồi biến mất, đi chậm lại mới thấy mọi lối tắt đẹp nhất của thị trấn",
 "con đường đất ven thị trấn","Nam chạy vội đến trường, con đường trước mặt bỗng mờ dần rồi biến mất, cậu đứng giữa bãi cỏ trống, Linh và Mẹ gọi cậu từ phía xa đầy lo lắng.",
 "Nam lúc nào cũng chạy vội vàng, không bao giờ nhìn ngắm xung quanh mình cả đâu","Nam đi chậm lại quan sát hàng cây và chào hỏi mọi người dọc đường đến trường",
 "Ông Tư đi dạo buổi sáng","con đường hiện ra rực rỡ hoa ven lối, lối tắt đẹp nhất thị trấn mở ra trước mắt","đi chậm lại mới thấy đường rõ, chạy vội chỉ lạc giữa bãi cỏ trống thôi","Bạn đang chạy vội qua điều đẹp đẽ nào mỗi ngày vậy bạn ơi này?"),
(374,"Tờ Giấy Gấp Bảy Lần","LUẬT: Giấy gấp bảy lần sẽ giữ điều ước, nhưng mỗi nếp gấp phải là một việc tốt đã làm, gấp bằng lời nói dối giấy sẽ tự mở ra và bay mất",
 "tờ giấy trắng trên bàn học","Linh gấp giấy ước mơ, tờ giấy bỗng tự mở tung bay khắp phòng, những nếp gấp biến mất, Nam và Mẹ nhặt từng mảnh giấy trắng trong sự ngỡ ngàng khó hiểu vô cùng.",
 "Linh chỉ ước mơ mà không chịu làm việc tốt nào để xứng đáng với điều ước","Linh làm bảy việc tốt nhỏ rồi gấp giấy, mỗi nếp gấp nhớ một việc đã làm",
 "bạn cùng lớp được giúp đỡ","tờ giấy gấp thành con hạc giấy bay lên lấp lánh, điều ước sáng rực giữa phòng học","điều ước gấp bằng việc tốt mới giữ được, ước suông giấy tự bay mất thôi","Bảy việc tốt nào bạn sẽ làm cho điều ước của mình vậy bạn ơi?"),
(375,"Bóng Đèn Không Chiếu Người Nói Dối","LUẬT: Đèn Roloc không chiếu sáng người vừa nói dối, ai nói dối sẽ đứng trong bóng tối, chỉ nói thật ánh đèn mới quay lại soi rõ mặt người đó",
 "chiếc đèn bàn phòng khách","Nam nói dối Mẹ chuyện bài tập, chiếc đèn bàn bỗng tắt phụt riêng phía cậu, Nam đứng trong bóng tối, Linh và Mẹ nhìn cậu ngạc nhiên giữa phòng khách sáng trưng.",
 "Nam nói dối Mẹ là đã làm xong bài tập để được chơi game thêm một lúc nữa","Nam thú thật với Mẹ và ngồi làm bài tập nghiêm túc trước khi chơi game",
 "Mẹ tin tưởng Nam hơn","chiếc đèn bàn bật sáng ấm áp soi rõ nụ cười nhẹ nhõm của Nam bên bàn học","nói thật ánh đèn quay lại, nói dối tự đứng trong bóng tối của chính mình","Lời nói dối nào đang làm bạn đứng trong bóng tối vậy bạn ơi này?"),
(376,"Chìa Khóa Mở Bằng Sự Thật","LUẬT: Chìa khóa Roloc chỉ mở khi người cầm nói đúng sự thật mình đang giấu, nói dối chìa sẽ nặng như đá, sự thật càng khó nói cửa mở càng rộng",
 "chiếc chìa khóa đồng cũ","Linh cầm chìa khóa mở tủ đồ, chìa bỗng nặng như đá rơi xuống sàn kêu leng keng, Nam và Mẹ chạy đến đỡ giúp nhưng không ai nhấc nổi chiếc chìa khóa nhỏ.",
 "Linh giấu Mẹ chuyện làm vỡ chiếc bình hoa yêu thích của bà từ hôm qua rồi","Linh thú thật với Mẹ chuyện chiếc bình và xin lỗi bà bằng cả tấm lòng mình",
 "Mẹ tha thứ cho Linh","chiếc chìa khóa nhẹ bẫng sáng bóng, tủ đồ mở ra đầy những món quà kỷ niệm đẹp","sự thật khó nói nhất mở được cánh cửa rộng nhất trong lòng người thân yêu","Sự thật nào bạn đang giấu mà cần nói ra hôm nay vậy bạn ơi này?"),
(377,"Gương Mặt Trong Nước Lặng","LUẬT: Mặt nước lặng chỉ phản chiếu người đang bình tĩnh, lòng đang giận dữ nước sẽ đục ngầu, hít thở sâu bình tâm lại mới thấy rõ chính mình trong nước",
 "chậu nước sau sân nhà","Nam cúi nhìn chậu nước khi đang giận Linh, mặt nước bỗng đục ngầu xoáy mạnh, gương mặt cậu méo mó đáng sợ, Linh và Mẹ đứng sau lo lắng nhìn cậu.",
 "Nam giận dữ quát em gái chỉ vì chuyện nhỏ nhặt không đáng chút nào cả đâu","Nam hít thở sâu đếm đến mười rồi nhẹ nhàng nói chuyện với Linh thật bình tĩnh",
 "Linh hết giận anh trai","mặt nước trong veo phẳng lặng phản chiếu nụ cười hiền của hai anh em bên nhau","lòng bình tĩnh mới thấy rõ chính mình, giận dữ chỉ làm nước đục ngầu thôi","Lúc giận dữ bạn làm gì để mặt nước lòng mình lặng lại vậy bạn?"),
(378,"Bàn Tay Không Thể Buông","LUẬT: Ai nắm tay người đang buồn sẽ không buông được cho đến khi người kia mỉm cười, bỏ mặc bạn bè lúc buồn bàn tay sẽ lạnh dần không ai nắm nữa",
 "bàn tay Linh nắm tay bạn","Linh nắm tay người bạn đang khóc, bàn tay hai đứa bỗng dính chặt không buông được, Nam và Mẹ nhìn hai cô bé ngạc nhiên giữa sân trường nắng vàng rực rỡ.",
 "Linh từng bỏ mặc bạn thân lúc bạn buồn để đi chơi với nhóm bạn mới quen","Linh ở bên an ủi bạn đến khi bạn mỉm cười trở lại mới buông tay ra nhẹ nhàng",
 "người bạn thân của Linh","hai bàn tay tự buông ra ấm áp, bạn của Linh cười tươi cảm ơn cô bé thật nhiều","nắm tay người đang buồn đến khi họ cười là món quà quý nhất đời này","Ai đang buồn cần bạn nắm tay ở bên lúc này vậy bạn ơi này nhé?"),
(379,"Chiếc Hộp Chứa Điều Chưa Nói","LUẬT: Hộp Roloc chứa mọi điều chưa nói của nhà, hộp đầy sẽ tự mở tung, nói ra điều trong lòng mỗi ngày hộp mới nhẹ dần và nhà mới yên ấm",
 "chiếc hộp gỗ trên tủ","Chiếc hộp gỗ trên tủ bỗng rung mạnh rồi mở tung, những mảnh giấy bay khắp phòng khách, Nam Linh và Mẹ nhặt từng mảnh đọc những điều chưa từng nói với nhau.",
 "Cả nhà ai cũng giấu điều trong lòng, không ai chịu nói ra với nhau điều gì","Cả nhà ngồi lại nói ra điều trong lòng và lắng nghe nhau thật chân thành",
 "Mẹ hiểu hai con hơn","chiếc hộp gỗ nhẹ bẫng thơm mùi gỗ mới, phòng khách ấm áp tiếng cười cả nhà mình","nói ra điều trong lòng hộp mới nhẹ, giấu mãi hộp đầy sẽ mở tung thôi","Điều chưa nói nào bạn cần nói với người thân hôm nay vậy bạn ơi?"),
(380,"Cánh Cửa Chỉ Mở Khi Đủ Bốn Người","LUẬT: Cửa Roloc chỉ mở khi đủ bốn người cùng đẩy và gọi tên nhau, thiếu một người cửa khóa chặt, gia đình đủ mặt đồng lòng mọi cánh cửa đều mở",
 "cánh cửa lớn cuối phố","Nam Linh và Mẹ đẩy cánh cửa lớn cuối phố, cửa không nhúc nhích dù ba người cố hết sức, Ông Tư còn ở nhà, cả ba nhìn nhau thở dài đầy mệt mỏi.",
 "Nam hay tách khỏi gia đình đi một mình, bữa cơm nhà cũng vắng mặt cậu thường xuyên","Nam về nhà ăn cơm cùng cả nhà và rủ Ông Tư cùng đi mở cánh cửa lớn",
 "Ông Tư cùng cả nhà","cánh cửa lớn mở ra rực rỡ, phía sau là khu vườn hoa đẹp nhất thị trấn Mười Ba","gia đình đủ mặt đồng lòng mọi cánh cửa đều mở, thiếu một người cửa khóa chặt","Bữa cơm nào bạn sẽ về đủ mặt cùng gia đình mình vậy bạn ơi này?"),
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
