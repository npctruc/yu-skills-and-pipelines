#!/usr/bin/env python3
# Convert 491-500 Roloc (10 new rules)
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
(491,"Mọi Tiếng Cười Đều Có Bóng","LUẬT: Tiếng cười thật lòng để lại cái bóng ấm, cười gượng thì bóng lạnh ngắt",
 "cái bóng của tiếng cười trên tường","Nam cười gượng khi Linh khoe điểm cao, cái bóng trên tường lạnh ngắt xám xịt, Mẹ và Ông Tư nhìn cậu, niềm vui của em gái bỗng tắt dần trong căn phòng nhỏ luôn rồi đấy.",
 "Nam ghen tị không vui nổi cho em, cười giả tạo làm Linh buồn tủi không dám khoe nữa",
 "Nam thật lòng chúc mừng em gái, chia sẻ niềm vui và học hỏi cách Linh cố gắng mỗi ngày",
 "niềm vui nhỏ bé của Linh em gái","cái bóng tiếng cười thành nắng vàng ấm áp, Linh ôm anh cười vang, cả nhà rộn ràng hạnh phúc",
 "tiếng cười thật lòng mới có bóng ấm, vui cho người khác lòng mình cũng sáng lên theo","Niềm vui của ai bạn muốn chúc mừng thật lòng hôm nay vậy bạn?"),
(492,"Ngày Mọi Chiếc Túi Đều Tự Mở","LUẬT: Túi giấu bí mật xấu sẽ tự mở, túi đựng điều tốt thì luôn kín",
 "chiếc cặp sách tự mở bung trên bàn","Cặp Nam tự bung mở, bài kiểm tra điểm kém giấu kỹ rơi ra trước mặt Mẹ, Linh và Ông Tư sững sờ, bí mật cậu giấu cả tuần nay lộ hết luôn rồi đấy các con ạ.",
 "Nam giấu điểm kém và nói dối Mẹ, càng giấu càng lo sợ bị phát hiện mỗi ngày trôi qua",
 "Nam thành thật thú nhận và xin Mẹ giúp học lại, sửa sai bằng nỗ lực thật sự mỗi ngày",
 "chính lòng tin của Mẹ dành cho Nam","chiếc cặp tự đóng kín thơm mùi sách mới, Mẹ ôm Nam động viên, điểm số dần cải thiện rõ rệt",
 "túi giấu bí mật xấu sẽ tự mở, thành thật từ đầu lòng mới nhẹ nhõm bình yên được","Bí mật nào bạn cần nói thật với gia đình vậy bạn ơi này nhé?"),
(493,"Bức Tường Chỉ Mềm Khi Nghe Lời Xin Lỗi","LUẬT: Tường ngăn cách chỉ mềm ra khi nghe lời xin lỗi thật lòng",
 "bức tường vô hình giữa hai anh em","Nam và Linh ngồi cạnh nhau mà như cách bức tường lạnh, Mẹ và Ông Tư nhìn hai anh em im lặng sau trận cãi nhau, không ai chịu mở lời trước luôn rồi đấy các con.",
 "Hai anh em giận nhau im lặng nhiều ngày, ai cũng chờ người kia xin lỗi trước mới chịu nói",
 "Nam chủ động xin lỗi em trước, Linh cũng nhận phần sai, hai anh em làm hòa thật lòng",
 "tình cảm anh em trong căn nhà nhỏ","bức tường vô hình tan thành hoa bay, hai anh em cười đùa như chưa từng giận nhau bao giờ",
 "tường ngăn cách chỉ mềm khi có lời xin lỗi, mở lời trước là người dũng cảm nhất nhà","Lời xin lỗi nào bạn đang giữ trong lòng vậy bạn ơi này nhé?"),
(494,"Chiếc Chìa Khóa Chỉ Mở Cửa Nhà Mình","LUẬT: Chìa khóa chỉ mở cửa nhà mình, so sánh nhà người khác thì kẹt cứng",
 "chiếc chìa khóa kẹt cứng trong ổ khóa","Nam vặn mãi chìa khóa không mở được cửa, cậu vừa so bì nhà bạn giàu hơn nhà mình, Linh và Mẹ nhìn cậu, Ông Tư lắc đầu thở dài luôn rồi đấy các cháu yêu quý ạ.",
 "Nam luôn so sánh nhà mình với nhà bạn, chê bai mọi thứ Mẹ vất vả sắm sửa cho con",
 "Nam biết ơn những gì nhà mình có, chăm sóc tổ ấm nhỏ và phụ Mẹ việc nhà mỗi ngày",
 "tổ ấm nhỏ bé của cả gia đình mình","chìa khóa tự xoay mở cửa thơm mùi cơm Mẹ nấu, Nam ôm Mẹ cảm ơn, nhà nhỏ mà ấm vô cùng",
 "chìa khóa chỉ mở cửa nhà mình, biết ơn tổ ấm mới thấy hạnh phúc ở ngay đây thôi","Điều gì trong nhà bạn đáng biết ơn nhất vậy bạn ơi này nhé bạn?"),
(495,"Mưa Chỉ Rơi Trên Mái Nhà Có Người Chờ","LUẬT: Mưa Roloc chỉ rơi nơi có người chờ đợi nhau bằng cả tấm lòng",
 "cơn mưa nhỏ trên mái nhà số mười ba","Mưa rơi đúng trên mái nhà Nam trong khi phố khô ráo, Mẹ đứng chờ hai con về chưa thấy, Linh và Ông Tư nhìn trời lo lắng, bữa cơm nguội dần luôn rồi đấy các con ạ.",
 "Hai anh em mải chơi quên giờ về, để Mẹ chờ cơm lo lắng mỗi buổi chiều muộn như thế",
 "Hai anh em về nhà đúng giờ, báo trước khi về muộn để Mẹ yên tâm không phải chờ đợi",
 "người Mẹ luôn chờ cơm hai con nhỏ","mưa tan thành cầu vồng trên mái nhà, cả nhà ăn cơm nóng hổi cười vang, ấm áp vô cùng luôn",
 "mưa chỉ rơi nơi có người chờ, đừng để người thương phải chờ đợi lo lắng vì mình","Ai đang chờ bạn về nhà mỗi ngày vậy bạn ơi này nhé bạn ơi?"),
(496,"Chiếc Gương Chỉ Hiện Người Bên Cạnh","LUẬT: Gương Roloc không hiện mình, chỉ hiện người đang cần mình nhất",
 "chiếc gương hiện hình Mẹ mệt mỏi","Linh soi gương không thấy mình, chỉ thấy Mẹ mệt mỏi gục bên bàn bếp, Nam và Ông Tư sững sờ, cả nhà bấy lâu không nhận ra Mẹ kiệt sức luôn rồi đấy các con yêu ạ.",
 "Hai anh em chỉ lo việc của mình, không để ý Mẹ mệt mỏi gánh hết việc nhà một mình",
 "Hai anh em chia sẻ việc nhà với Mẹ, hỏi han chăm sóc Mẹ như Mẹ chăm sóc mình vậy",
 "người Mẹ tảo tần của cả gia đình nhỏ","gương hiện cả nhà cười rạng rỡ bên nhau, Mẹ được nghỉ ngơi uống trà, nhà ấm áp tiếng cười luôn",
 "gương chỉ hiện người cần mình nhất, nhìn quanh xem ai đang cần bạn giúp đỡ hôm nay","Người bên cạnh nào đang cần bạn nhất lúc này vậy bạn ơi này?"),
(497,"Cuốn Sổ Chỉ Ghi Điều Tốt Đẹp","LUẬT: Sổ Roloc chỉ ghi điều tốt, ghi điều xấu chữ sẽ tự biến mất",
 "cuốn sổ trắng xóa trên bàn học","Nam viết đầy trang lời than phiền, chữ bỗng biến mất sạch trơn, Linh và Mẹ ngạc nhiên, Ông Tư mỉm cười bảo cuốn sổ này chỉ giữ điều tốt đẹp thôi cháu yêu quý ạ luôn rồi đấy.",
 "Nam chỉ nhìn thấy điều xấu quanh mình, than phiền cả ngày làm ai cũng mệt mỏi theo cậu",
 "Nam ghi lại điều tốt mỗi ngày, biết ơn và lan tỏa năng lượng tích cực cho mọi người quanh mình",
 "tâm trạng của cả lớp học của Nam","cuốn sổ đầy chữ vàng lấp lánh điều tốt đẹp, Nam đọc cho cả nhà nghe, ai cũng mỉm cười hạnh phúc",
 "sổ chỉ ghi điều tốt đẹp, nhìn đời bằng mắt biết ơn ngày nào cũng đáng sống cả thôi","Điều tốt đẹp nào hôm nay bạn muốn ghi lại vậy bạn ơi này nhé?"),
(498,"Chiếc Đồng Hồ Đếm Ngược Lời Cảm Ơn","LUẬT: Đồng hồ đếm ngược, hết giờ chưa cảm ơn thì điều tốt biến mất",
 "chiếc đồng hồ cát đếm ngược trên bàn","Đồng hồ cát chảy ngược đếm từng giây, Ông Tư bảo hết giờ mà chưa cảm ơn người giúp mình thì điều tốt sẽ biến mất, Nam và Linh hoảng hốt nhớ bao người mình chưa cảm ơn luôn rồi.",
 "Hai anh em nhận giúp đỡ rồi quên cảm ơn, coi lòng tốt của người khác là điều hiển nhiên mãi",
 "Hai anh em cảm ơn kịp lúc và chân thành, trân trọng mọi lòng tốt mình nhận được mỗi ngày",
 "những người tốt quanh hai anh em nhỏ","đồng hồ cát thành pháo hoa vàng rực rỡ, mọi người được cảm ơn mỉm cười, thị trấn ấm áp vô cùng luôn",
 "đồng hồ đếm ngược lời cảm ơn, nói kịp lúc lòng tốt mới ở lại với mình lâu dài","Lời cảm ơn nào bạn cần nói ngay hôm nay vậy bạn ơi này nhé?"),
(499,"Hạt Giống Chỉ Nảy Mầm Khi Được Kể Chuyện","LUẬT: Hạt giống Roloc chỉ nảy mầm khi nghe kể chuyện bằng giọng yêu thương",
 "chậu hạt giống im lìm bên cửa sổ","Linh tưới nước mãi hạt giống không nảy mầm, Mẹ bảo cây cũng cần nghe chuyện yêu thương, Nam và Ông Tư ngồi quanh chậu cây nhỏ, cả nhà bắt đầu kể chuyện luôn rồi đấy các con ạ.",
 "Hai anh em chăm cây qua loa cho xong, không kiên nhẫn chờ đợi điều tốt đẹp lớn lên từng ngày",
 "Hai anh em kiên nhẫn chăm sóc và kể chuyện mỗi tối, chờ hạt giống nảy mầm bằng yêu thương thật",
 "chậu cây nhỏ bên cửa sổ nhà mình","hạt giống nảy mầm thành cây hoa phát sáng, cả nhà reo vui, kiên nhẫn đã được đền đáp xứng đáng luôn",
 "hạt giống chỉ nảy mầm khi được yêu thương, điều tốt cần thời gian và sự kiên nhẫn chờ","Điều tốt nào bạn đang kiên nhẫn chờ đợi vậy bạn ơi này nhé bạn?"),
(500,"Cây Cầu Chỉ Hiện Khi Hai Người Cùng Bước","LUẬT: Cầu Roloc chỉ hiện khi hai người cùng bước, đi một mình thì vực sâu",
 "vực sâu không cầu trước mặt hai anh em","Nam đứng trước vực sâu không thấy cầu đâu, Linh nắm tay anh cùng bước, cây cầu ánh sáng hiện ra dưới chân, Mẹ và Ông Tư vỗ tay phía sau luôn rồi đấy các cháu yêu quý ạ.",
 "Nam luôn muốn tự làm mọi thứ một mình, không chịu nhờ giúp đỡ dù việc quá sức mình",
 "Nam học cách cùng Linh và mọi người hợp tác, nắm tay nhau vượt qua khó khăn lớn nhất đời",
 "cả gia đình và bạn bè của Nam nhỏ","cây cầu ánh sáng rực rỡ bắc qua vực sâu, cả thị trấn nắm tay nhau đi qua, đoàn kết chiến thắng mọi khó khăn",
 "cầu chỉ hiện khi hai người cùng bước, đoàn kết nắm tay nhau việc khó nào cũng qua","Khó khăn nào bạn cần nắm tay ai cùng bước vậy bạn ơi này nhé?"),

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
