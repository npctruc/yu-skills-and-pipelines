#!/usr/bin/env python3
# Convert 391-400 Roloc (10 new rules, self-created)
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
(391,"Chiếc Bút Chỉ Viết Khi Nghe Hết Câu","LUẬT: Bút Roloc chỉ viết khi người cầm nghe hết câu người khác nói, ngắt lời bút sẽ khô mực, lắng nghe trọn vẹn chữ mới hiện ra rõ ràng đẹp đẽ",
 "chiếc bút mực trên bàn học","Nam ngắt lời Linh đang kể chuyện, chiếc bút trên bàn bỗng khô mực không viết được chữ nào, Linh và Mẹ nhìn cậu ngạc nhiên giữa phòng học yên tĩnh buổi tối.",
 "Nam hay ngắt lời người khác, chưa nghe hết câu đã vội tranh nói phần mình","Nam im lặng nghe Linh kể hết câu chuyện rồi mới nhẹ nhàng góp ý với em gái",
 "Linh được lắng nghe trọn vẹn","chiếc bút chảy mực đều đặn, dòng chữ đẹp hiện ra sáng rõ trên trang giấy trắng tinh","nghe hết câu người khác chữ mới hiện, ngắt lời chỉ làm mực khô cạn thôi","Bạn hay ngắt lời ai nhất mà cần nghe hết câu vậy bạn ơi này nhé?"),
(392,"Hạt Mưa Chỉ Rơi Vào Bàn Tay Mở","LUẬT: Mưa Roloc chỉ rơi vào bàn tay mở ra cho đi, nắm chặt giữ riêng mưa sẽ tránh xa, mở lòng chia sẻ mưa lành mới rơi đầy tay người đó",
 "cơn mưa nhỏ trước sân nhà","Nam nắm chặt tay giữ riêng chiếc bánh, cơn mưa nhỏ trước sân bỗng tránh xa cậu, Linh và Mẹ đứng dưới mưa mát lành cười vui trong sân nhà nhỏ.",
 "Nam giữ riêng mọi món ngon, không bao giờ chia sẻ với em gái hay bạn bè","Nam mở tay chia bánh cho Linh và hàng xóm, mời mọi người cùng ăn chung vui vẻ",
 "hàng xóm được chia sẻ niềm vui","mưa lành rơi đầy bàn tay mở của Nam, sân nhà mát rượi tiếng cười rộn ràng khắp nơi","mở tay cho đi mưa lành mới rơi, nắm chặt giữ riêng chỉ khô hạn thôi","Bạn sẽ mở tay chia sẻ điều gì hôm nay vậy bạn ơi này nhé mọi người?"),
(393,"Chiếc Thang Chỉ Hiện Khi Nhường Bước","LUẬT: Thang Roloc chỉ hiện khi người leo nhường bước cho người sau, tranh leo trước thang sẽ biến mất, nhường nhau một bước thang mới vững chắc đưa mọi người lên",
 "chiếc thang gỗ sau nhà","Nam tranh leo thang trước Linh, chiếc thang gỗ bỗng biến mất, cậu ngã ngồi xuống sân, Linh và Mẹ chạy đến đỡ cậu dậy lo lắng hỏi han không ngừng luôn rồi.",
 "Nam lúc nào cũng tranh đi trước, không bao giờ nhường bước cho em gái hay người già","Nam nhường Linh và Ông Tư leo thang trước, mình đứng sau giữ thang thật vững chắc",
 "Ông Tư leo thang an toàn","chiếc thang hiện ra vững chắc sáng bóng, cả nhà leo lên mái nhà ngắm hoàng hôn đẹp","nhường nhau một bước thang mới vững, tranh đi trước chỉ ngã ngồi xuống sân thôi","Bạn sẽ nhường bước cho ai hôm nay vậy bạn ơi này nhé mọi người thân mến?"),
(394,"Tiếng Hát Chỉ Vang Khi Hát Cùng Nhau","LUẬT: Bài hát Roloc chỉ vang khi mọi người hát cùng nhau, hát một mình tiếng sẽ tắt dần, hòa giọng cùng nhau giai điệu mới bay xa khắp thị trấn yên bình",
 "bài hát buổi tối trong nhà","Linh hát một mình trong phòng, tiếng hát bỗng tắt dần không vang được nữa, Nam và Mẹ bước vào ngạc nhiên nhìn cô bé im lặng giữa căn phòng nhỏ yên tĩnh.",
 "Linh thích hát một mình, không bao giờ rủ gia đình hát cùng cho vui nhà vui cửa","Linh rủ cả nhà hát cùng, mỗi người một đoạn, hòa giọng thật vui vẻ ấm áp",
 "cả nhà hát cùng nhau","tiếng hát vang xa khắp phố, hàng xóm mở cửa hát theo rộn ràng cả khu phố nhỏ","hòa giọng cùng nhau giai điệu mới bay xa, hát một mình tiếng tắt dần thôi","Bạn sẽ rủ ai hát cùng mình tối nay vậy bạn ơi này nhé mọi người?"),
(395,"Chiếc Túi Chỉ Nhẹ Khi Chia Sẻ","LUẬT: Túi Roloc càng giữ nhiều đồ riêng càng nặng, chia sẻ đồ trong túi cho người cần túi sẽ nhẹ dần, cho đi đúng người túi nhẹ như không có gì",
 "chiếc túi vải của Nam","Chiếc túi vải của Nam bỗng nặng trĩu không nhấc nổi, đồ đạc chất đầy trong túi, Linh và Mẹ giúp cậu kéo túi giữa chợ đông người qua lại tấp nập luôn.",
 "Nam giữ hết đồ chơi và sách cũ trong túi, không cho ai mượn hay tặng ai cả","Nam chia sẻ sách và đồ chơi cho bạn bè cần đến, tặng những món mình không dùng nữa",
 "bạn bè nhận được món quà","chiếc túi nhẹ bẫng bay phấp phới, Nam cười tươi chạy nhảy khắp chợ cùng Linh vui vẻ","chia sẻ cho người cần túi mới nhẹ, giữ hết riêng mình chỉ nặng trĩu thôi nhé","Món đồ nào trong túi bạn nên tặng người cần vậy bạn ơi này nhé?"),
(396,"Ngọn Nến Chỉ Sáng Khi Che Cho Người Khác","LUẬT: Nến Roloc chỉ sáng khi người cầm che gió cho người bên cạnh, chỉ lo cho mình nến sẽ tắt, che chở người khác ánh sáng mới bền lâu ấm áp",
 "ngọn nến trên bàn thờ nhỏ","Nam che ngọn nến cho riêng mình, nến bỗng tắt phụt trong gió, Linh và Mẹ đứng trong bóng tối lạnh lẽo, cả nhà nhìn nhau lo lắng không biết làm sao nữa.",
 "Nam chỉ lo giữ phần sáng cho mình, không quan tâm em gái đang đứng trong bóng tối","Nam che gió cho ngọn nến của Linh trước, hai anh em cùng giữ ánh sáng cho nhau",
 "Linh có ánh sáng ấm áp","hai ngọn nến sáng bền lâu ấm áp, phòng khách rực rỡ ánh vàng dịu dàng khắp mọi góc","che chở người khác ánh sáng mới bền, chỉ lo cho mình nến tắt phụt thôi","Bạn sẽ che gió cho ngọn nến của ai vậy bạn ơi này nhé mọi người?"),
(397,"Con Đường Chỉ Ngắn Khi Đi Cùng Bạn","LUẬT: Đường Roloc chỉ ngắn lại khi đi cùng bạn đồng hành, đi một mình đường dài vô tận, đi cùng nhau trò chuyện đường xa cũng hóa gần trong chốc lát thôi",
 "con đường đến trường buổi sáng","Nam đi một mình đến trường, con đường bỗng dài vô tận không thấy cổng trường đâu, Linh và Mẹ gọi cậu từ phía sau xa xôi đầy lo lắng bất an luôn.",
 "Nam thích đi một mình, không chờ Linh cùng đi học dù hai anh em cùng đường","Nam chờ Linh cùng đi, hai anh em trò chuyện vui vẻ suốt quãng đường đến trường",
 "Linh đi học cùng anh trai","con đường ngắn lại trong chốc lát, cổng trường hiện ra ngay trước mắt hai anh em nhỏ","đi cùng nhau đường xa hóa gần, đi một mình đường dài vô tận không lối","Bạn sẽ đi cùng ai trên đường ngày mai vậy bạn ơi này nhé mọi người?"),
(398,"Chiếc Hộp Chỉ Mở Khi Đủ Ba Lời Cảm Ơn","LUẬT: Hộp Roloc chỉ mở khi nghe đủ ba lời cảm ơn thật lòng trong ngày, thiếu một lời hộp khóa chặt, cảm ơn đủ đầy hộp mới mở ra món quà quý",
 "chiếc hộp gỗ nhỏ trên bàn","Chiếc hộp gỗ nhỏ khóa chặt không mở được, Nam cố cậy mãi không ra, Linh và Mẹ nhìn chiếc hộp ngạc nhiên, bên trong như có món quà đang chờ đợi ai đó.",
 "Nam nhận giúp đỡ của mọi người mà quên nói cảm ơn, coi đó là chuyện đương nhiên","Nam cảm ơn Mẹ, Linh và Ông Tư thật lòng vì những điều nhỏ bé mỗi ngày",
 "cả nhà nhận lời cảm ơn","chiếc hộp mở ra món quà quý giá lấp lánh, cả nhà ôm nhau cười hạnh phúc vô cùng","cảm ơn đủ đầy hộp mới mở, quên cảm ơn món quà mãi khóa chặt thôi nhé","Ba lời cảm ơn nào bạn sẽ nói hôm nay vậy bạn ơi này nhé mọi người?"),
(399,"Bức Tranh Chỉ Hiện Khi Nhìn Bằng Lòng Biết Ơn","LUẬT: Tranh Roloc chỉ hiện hình khi người xem nhớ điều mình biết ơn, nhìn bằng lòng chê bai tranh sẽ trắng xóa, biết ơn thật lòng bức tranh mới rực rỡ sắc màu",
 "bức tranh treo phòng khách","Bức tranh phòng khách bỗng trắng xóa không còn hình ảnh, Nam chê bai mọi thứ trong nhà, Linh và Mẹ nhìn bức tranh trống trơn ngỡ ngàng không hiểu chuyện gì xảy ra.",
 "Nam hay chê bai cơm nhà và đồ đạc cũ, không biết ơn những gì mình đang có","Nam nhớ lại những điều Mẹ làm cho mình và nói lời biết ơn thật chân thành",
 "Mẹ xúc động vì lời biết ơn","bức tranh hiện ra rực rỡ sắc màu, cả gia đình trong tranh mỉm cười ấm áp hạnh phúc","biết ơn thật lòng tranh mới rực rỡ, chê bai chỉ làm tranh trắng xóa thôi nhé","Điều gì bạn biết ơn nhất trong nhà mình vậy bạn ơi này nhé mọi người?"),
(400,"Chiếc Đồng Hồ Chỉ Chạy Khi Cả Nhà Cùng Ăn Cơm","LUẬT: Đồng hồ Roloc chỉ chạy khi cả nhà cùng ăn cơm đủ mặt, thiếu một người kim đồng hồ dừng lại, bữa cơm đủ mặt thời gian mới trôi êm đềm hạnh phúc",
 "chiếc đồng hồ treo tường nhà","Chiếc đồng hồ treo tường bỗng dừng kim không chạy nữa, bữa cơm thiếu Nam vắng mặt, Linh và Mẹ nhìn chiếc ghế trống buồn bã trong phòng ăn yên tĩnh lặng lẽ.",
 "Nam hay ăn cơm riêng một mình xem điện thoại, bỏ bữa cơm cùng gia đình thường xuyên","Nam về ăn cơm đủ mặt cùng cả nhà, cất điện thoại và trò chuyện với mọi người",
 "cả nhà ăn cơm đủ mặt","chiếc đồng hồ chạy êm đềm trở lại, bữa cơm ấm áp tiếng cười vang khắp phòng ăn nhỏ","bữa cơm đủ mặt thời gian mới êm đềm, thiếu một người kim đồng hồ dừng lại","Bữa cơm nào bạn sẽ ăn đủ mặt cùng nhà vậy bạn ơi này nhé mọi người?"),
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
