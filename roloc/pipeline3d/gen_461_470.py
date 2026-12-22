#!/usr/bin/env python3
# Convert 461-470 Roloc (titles from ChatGPT batch)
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
(461,"Cửa Đổi Địa Điểm","LUẬT: Cánh cửa mở ra nơi người mở đang nghĩ tới nhất",
 "cánh cửa gỗ trước hiên nhà","Nam mở cửa nhà lại bước thẳng vào lớp học, Linh và Mẹ ngơ ngác đứng giữa sân trường, Ông Tư cười bảo cánh cửa hôm nay nghe theo suy nghĩ của người mở luôn rồi đấy.",
 "Nam nghĩ lung tung lúc mở cửa, hết vào chợ lại vào rừng, suýt lạc mất đường về nhà mình",
 "Nam đứng yên nghĩ rõ nơi cần đến, mở cửa chậm rãi và bước qua với tâm trí tập trung nhất",
 "Linh cần đến trường đúng giờ học","cánh cửa phát sáng mở ra sân trường đầy nắng, Linh vào lớp kịp giờ, cả nhà reo vui luôn",
 "muốn đến đúng nơi phải biết rõ mình muốn gì, nghĩ lan man thì đường đi cũng rối","Nếu cửa nhà mở ra nơi bạn nghĩ tới, bạn đi đâu vậy?"),
(462,"Bậc Thang Tự Thay Đổi","LUẬT: Bậc thang cao thấp theo lòng kiên nhẫn của người bước",
 "cầu thang gỗ trong nhà cũ","Nam chạy vội lên cầu thang, bậc thang bỗng cao vút như núi, Linh và Mẹ đứng dưới gọi cậu chậm lại, Ông Tư bảo cầu thang hôm nay đo lòng kiên nhẫn luôn rồi đấy các cháu ạ.",
 "Nam càng vội càng nhảy bậc, cầu thang càng cao thêm, cậu mệt lả ngồi bệt giữa chừng luôn",
 "Nam bước chậm từng bậc, hít thở đều, cầu thang thấp dần xuống như bình thường trở lại ngay",
 "Mẹ leo lên lấy đồ trên gác","cầu thang thành đường hoa êm ái, Mẹ lên gác nhẹ nhàng, cả nhà vỗ tay chúc mừng luôn rồi",
 "vội vàng làm đường dài thêm, kiên nhẫn từng bước thì núi cao cũng thành đường bằng phẳng","Việc gì bạn càng vội càng hỏng vậy bạn ơi này nhé?"),
(463,"Nam Châm Đảo Ngược","LUẬT: Nam châm hút điều tốt, đẩy điều xấu ra xa khỏi nhà",
 "thanh nam châm đỏ trên bàn học","Nam cầm nam châm, đồ tốt trong nhà bay lại gần, đồ xấu bị đẩy văng ra sân, Linh và Mẹ ngạc nhiên, Ông Tư bảo nam châm Roloc hôm nay chỉ hút điều tử tế luôn rồi đấy các cháu ạ.",
 "Nam giấu đồ chơi hỏng và bài kiểm tra điểm kém, nam châm đẩy chúng ra trước mặt Mẹ luôn",
 "Nam thật thà nhận lỗi, sửa bài và dọn đồ hỏng, nam châm hút về những điều tốt đẹp nhất",
 "Linh tìm lại cây bút yêu quý","nam châm hút về hộp bút mất tích cùng lời khen của cô giáo, cả nhà cười vang luôn rồi",
 "điều tốt tự tìm đến người thật thà, điều xấu giấu kỹ cũng bị đẩy ra ánh sáng","Điều tốt nào bạn muốn nam châm hút về nhà mình vậy?"),
(464,"Phấn Vẽ Thành Vật Thật","LUẬT: Phấn vẽ gì thành vật thật nấy, vẽ ẩu thì vật cũng ẩu",
 "viên phấn trắng trên bảng đen","Linh vẽ bông hoa bằng phấn, hoa thật nở ngay trên bảng thơm ngát, Nam vẽ vội chiếc bánh méo mó thành bánh thật cứng như đá, Mẹ và Ông Tư cười nghiêng ngả luôn rồi đấy các con ạ.",
 "Nam vẽ bừa mọi thứ mình thích, nhà đầy đồ méo mó chắn lối đi của cả gia đình luôn",
 "Hai anh em vẽ cẩn thận thứ thật sự cần, chia sẻ cho hàng xóm và xóa bớt đồ thừa đi",
 "bà hàng xóm cần chiếc ghế mới","bức vẽ chiếc ghế thành ghế gỗ chắc chắn, bà cụ ngồi cười hiền, cả xóm vỗ tay luôn",
 "tưởng tượng là sức mạnh, vẽ cẩn thận điều cần thiết mới mang lại niềm vui thật sự","Bạn sẽ vẽ gì đầu tiên nếu phấn thành vật thật vậy?"),
(465,"Ngọn Nến Nghiêng Về Người Gần Nhất","LUẬT: Nến nghiêng về người cần ánh sáng và hơi ấm nhất",
 "ngọn nến nhỏ trên bàn ăn","Mất điện cả phố, ngọn nến nhà Nam tự nghiêng về phía Linh đang sợ tối, Mẹ và Ông Tư nhìn ánh lửa dịu dàng, ngọn nến Roloc hôm nay biết ai cần hơi ấm nhất luôn rồi đấy các con ạ.",
 "Nam giành ngọn nến cho riêng mình, lửa tắt phụt, cả nhà chìm trong bóng tối lạnh lẽo luôn",
 "Nam đặt nến giữa nhà chia ánh sáng cho mọi người, lửa cháy to và ấm hơn hẳn trước",
 "Ông Tư đọc sách trong đêm tối","ngọn nến nở thành chùm sáng ấm áp, cả nhà quây quần kể chuyện, đêm tối thành kỷ niệm đẹp",
 "ánh sáng chia sẻ không hề vơi đi, nó chỉ ấm áp và rực rỡ hơn cho mọi người","Ai là ngọn nến ấm áp trong nhà bạn vậy bạn ơi?"),
(466,"Bánh Mì Tự Phình To","LUẬT: Bánh mì phình to theo lòng tốt của người chia sẻ nó",
 "ổ bánh mì vàng trên bàn bếp","Mẹ cắt bánh mì chia cho hàng xóm, ổ bánh bỗng phình to gấp đôi thơm phức, Nam và Linh tròn mắt, Ông Tư bảo bánh mì Roloc hôm nay lớn lên nhờ lòng tốt luôn rồi đấy các cháu yêu quý ạ.",
 "Nam giấu bánh ăn một mình, ổ bánh teo lại cứng ngắc, cậu đói meo nhìn Mẹ cầu cứu luôn",
 "Nam mang bánh chia cho bạn bè trong xóm, bánh phình to mãi không hết, ai cũng no bụng",
 "các em nhỏ trong xóm đang đói","ổ bánh thành bữa tiệc nhỏ giữa sân, cả xóm ăn uống cười nói rộn ràng ấm áp luôn rồi",
 "chia sẻ làm miếng bánh nhỏ thành bữa tiệc lớn, giữ riêng chỉ còn lại sự cô đơn","Món ngon nào bạn thích chia sẻ nhất vậy bạn ơi này?"),
(467,"Chìa Khóa Chỉ Mở Ổ Xa Nhất","LUẬT: Chìa khóa chỉ mở ổ khóa ở xa nhất trong thị trấn",
 "chiếc chìa khóa đồng sáng bóng","Nam tra chìa vào cửa nhà, cửa không mở, xa xa nhà Ông Tư bật sáng đèn, Linh và Mẹ ngạc nhiên, Ông Tư bảo chìa khóa Roloc hôm nay chỉ mở ổ xa nhất luôn rồi đấy các cháu ạ.",
 "Nam chạy khắp phố thử mọi ổ khóa gần, chìa khóa im lìm không mở được cửa nào hết luôn",
 "Cả nhà đi bộ đến nơi xa nhất cần giúp đỡ, chìa khóa mở đúng cánh cửa đang chờ họ",
 "người gác cổng tháp đồng hồ bị khóa trong","cánh cửa tháp mở ra chuông ngân vang, cả thị trấn biết ơn gia đình Nam vô cùng luôn rồi",
 "đôi khi điều ta tìm ở gần lại nằm ở nơi xa, đi xa giúp người mới mở được cửa","Cánh cửa xa nào bạn muốn mở nhất vậy bạn ơi này?"),
(468,"Gió Luôn Quay Về Cửa Sổ","LUẬT: Gió thổi đi đâu cũng quay về cửa sổ nhà mình",
 "cơn gió nhẹ qua khung cửa sổ","Nam thả chiếc lá giấy qua cửa sổ, gió cuốn đi rồi quay lại đặt đúng bậu cửa, Linh và Mẹ ngạc nhiên, Ông Tư bảo gió Roloc hôm nay luôn nhớ đường về nhà luôn rồi đấy các cháu ạ.",
 "Nam viết lời giận dỗi thả theo gió, tờ giấy quay về dán ngay trước mặt cậu xấu hổ luôn",
 "Nam viết lời cảm ơn thả theo gió, gió mang thư đến bạn bè rồi mang về những lời đáp ấm áp",
 "Linh gửi thư cho bạn phương xa","gió mang về chùm hoa giấy và thư hồi âm, Linh cười rạng rỡ ôm Mẹ hạnh phúc luôn rồi",
 "điều ta gửi ra thế giới sẽ quay về, gửi yêu thương thì nhận lại yêu thương thôi","Bạn muốn gửi điều gì theo gió hôm nay vậy bạn ơi?"),
(469,"Sợi Dây Không Chịu Thắt Nút","LUẬT: Dây chỉ thắt được khi hai đầu cùng nhường nhau một chút",
 "sợi dây thừng dài trong sân","Nam kéo mạnh hai đầu dây, nút thắt tự tuột ra mãi không chặt được, Linh và Mẹ thử cũng vậy, Ông Tư bảo sợi dây Roloc hôm nay chỉ nghe người biết nhường nhau luôn rồi đấy các cháu ạ.",
 "Hai anh em giành kéo dây mỗi người một hướng, dây rối tung thành búi không gỡ nổi luôn rồi",
 "Nam và Linh cùng nới tay nhường nhau, nút thắt chặt đẹp ngay, dây buộc được mọi thứ cần thiết",
 "Mẹ buộc gói quà gửi bà ngoại","sợi dây tự thắt thành nơ hoa xinh xắn, gói quà đẹp nhất xóm, cả nhà vỗ tay luôn rồi",
 "nhường nhau một chút thì nút thắt nào cũng chặt, giành giật chỉ làm mọi thứ rối thêm","Khi nào bạn nên nhường người thân một chút vậy bạn ơi?"),
(470,"Ghế Tự Đổi Chỗ","LUẬT: Ghế tự đổi chỗ cho người cần ngồi nhất trong nhà",
 "những chiếc ghế quanh bàn ăn","Bữa cơm tối, ghế của Nam tự trượt sang chỗ Ông Tư đang mỏi chân, Linh và Mẹ ngạc nhiên, Ông Tư cười bảo ghế Roloc hôm nay biết ai cần ngồi nhất luôn rồi đấy các cháu yêu quý ạ.",
 "Nam giữ chặt ghế đẹp nhất cho mình, ghế biến mất, cậu ngồi bệt xuống sàn xấu hổ luôn rồi",
 "Nam nhường ghế cho Ông Tư và Mẹ trước, ghế êm nhất tự đến bên cậu như phần thưởng vậy",
 "Ông Tư mỏi chân sau ngày dài","cả nhà có ghế êm vừa vặn, bữa cơm ấm áp tiếng cười, ai cũng thấy mình được quan tâm",
 "nhường chỗ cho người cần hơn không làm ta mất gì, nó làm cả nhà ấm áp hơn","Bạn thường nhường ghế cho ai nhất vậy bạn ơi này nhé?"),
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
