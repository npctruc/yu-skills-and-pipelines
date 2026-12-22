#!/usr/bin/env python3
# Convert 381-390 Roloc (10 new rules, self-created)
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
(381,"Cầu Thang Chỉ Đi Lên","LUẬT: Cầu thang Roloc chỉ cho đi lên phía trước, ai quay đầu trốn tránh khó khăn sẽ kẹt giữa bậc, chỉ tiến thêm một bước nhỏ mới thoát được",
 "cầu thang đá sau nhà","Nam leo cầu thang đá, bậc sau lưng biến mất, cậu quay đầu liền kẹt cứng giữa chừng, Linh và Mẹ đứng dưới gọi lên lo lắng tột độ luôn rồi.",
 "Nam gặp bài khó là bỏ cuộc quay đầu, việc gì hơi mệt cũng trốn tránh ngay lập tức","Nam tiến thêm một bước nhỏ mỗi ngày, giải từng phần bài khó kiên nhẫn không bỏ cuộc",
 "bạn cùng lớp học yếu","cầu thang hiện bậc mới bằng ánh sáng vàng dẫn cả nhà lên sân thượng ngắm thị trấn","khó khăn chỉ qua khi tiến thêm một bước, quay đầu trốn tránh chỉ kẹt lại thôi","Khó khăn nào bạn đang muốn quay đầu trốn tránh vậy bạn ơi này?"),
(382,"Cánh Cửa Đổi Ký Ức","LUẬT: Cánh cửa gỗ đổi một ký ức buồn lấy một ký ức vui, nhưng quên mất bài học cũ cửa sẽ lấy thêm ký ức quý nhất của người bước qua nó",
 "cánh cửa gỗ cũ cuối hành lang","Linh bước qua cánh cửa gỗ, bỗng quên mất ngày buồn nhất nhưng cũng quên luôn nụ cười của Mẹ, Nam và Mẹ hoảng hốt kéo cô bé trở lại ngay.",
 "Linh muốn xóa sạch mọi ký ức buồn, không muốn nhớ những lần mình từng thất bại nữa","Linh giữ ký ức buồn làm bài học và tạo thêm nhiều ký ức vui mới cùng gia đình",
 "người bạn đang buồn","cánh cửa hiện những bức tranh ký ức đẹp của cả nhà lấp lánh trên mặt gỗ ấm áp","ký ức buồn cũng là thầy dạy mình, xóa hết sẽ mất cả điều quý giá nhất","Ký ức buồn nào đã dạy bạn bài học quý nhất vậy bạn ơi?"),
(383,"Cái Bóng Đi Trước","LUẬT: Bóng của ai đi trước người đó một bước, người ấy sẽ thấy trước hậu quả việc sắp làm, cố chạy nhanh hơn bóng sẽ vấp ngã đau thật đau",
 "cái bóng dài trên sân trường","Nam chạy ra sân, cái bóng của cậu bỗng đi trước một bước và vấp ngã, Nam đứng sững nhìn bóng mình đau đớn, Linh và Mẹ chạy đến đỡ cậu dậy ngay.",
 "Nam làm gì cũng vội vàng không nghĩ hậu quả, nói trước nghĩ sau làm bạn bè buồn lòng","Nam dừng lại nghĩ trước hậu quả rồi mới nói và làm mọi việc thật cẩn thận chu đáo",
 "bạn thân bị hiểu lầm","cái bóng quay về đúng vị trí, bước cùng Nam vững vàng dưới nắng chiều ấm áp rực rỡ","nghĩ trước hậu quả một bước thì tránh được bao lần vấp ngã đau đớn trong đời","Việc gì bạn cần dừng lại nghĩ kỹ trước khi làm vậy bạn ơi?"),
(384,"Đồng Hồ Đếm Ngược Tuổi","LUẬT: Đồng hồ cát đếm ngược tuổi của người lãng phí thời gian, mỗi giờ trôi qua vô ích một hạt cát vàng biến mất, dùng giờ ý nghĩa cát sẽ đầy lại",
 "chiếc đồng hồ cát trong phòng khách","Nam xem điện thoại cả buổi chiều, đồng hồ cát bỗng chảy ngược hạt vàng biến mất dần, Linh và Mẹ nhìn cậu già đi trông thấy mà hoảng hốt vô cùng luôn.",
 "Nam lãng phí hàng giờ lướt điện thoại, bài tập để đến khuya mới làm vội vàng qua loa","Nam chia thời gian học chơi rõ ràng, mỗi giờ đều dùng vào việc ý nghĩa cho mình",
 "chính tương lai của Nam","đồng hồ cát đầy hạt vàng lấp lánh trở lại, Nam trẻ trung khỏe khoắn cười tươi cùng cả nhà","thời gian lãng phí không lấy lại được, dùng ý nghĩa mỗi giờ mới giữ được tuổi trẻ","Bạn đang lãng phí nhiều giờ nhất vào việc gì vậy bạn ơi này?"),
(385,"Tiếng Chuông Gọi Tên","LUẬT: Chuông tháp gọi tên người đang cần giúp đỡ nhất trong thị trấn, ai nghe thấy mà giả vờ không nghe, chuông sẽ gọi tên chính người ấy vào ngày mai",
 "tiếng chuông tháp đồng hồ","Chuông tháp bỗng gọi tên bà cụ hàng xóm đang ốm, Nam giả vờ không nghe đi tiếp, Linh và Mẹ kéo cậu quay lại, tiếng chuông vang vọng khắp thị trấn yên bình.",
 "Nam nghe bạn cần giúp cũng giả vờ bận, chỉ nghĩ đến việc của riêng mình mà thôi","Nam chạy đến giúp đỡ ngay khi nghe ai cần, không chờ người khác làm trước mình nữa",
 "bà cụ hàng xóm ốm yếu","tiếng chuông ngân vang dịu dàng, bà cụ khỏe lại mỉm cười cảm ơn cả nhà ấm áp vô cùng","giúp người hôm nay, ngày mai khi mình cần sẽ có người đến giúp lại mình thôi","Ai đang cần bạn giúp đỡ mà bạn giả vờ không nghe vậy bạn?"),
(386,"Gương Không Phản Chiếu Người","LUẬT: Gương Roloc không phản chiếu khuôn mặt mà phản chiếu việc tốt xấu đã làm, làm việc xấu gương mờ đen, làm việc tốt gương sáng trong như mặt hồ yên",
 "tấm gương lớn trong phòng Linh","Linh soi gương, không thấy mặt mình mà thấy cảnh cô bé nói dối Mẹ hôm qua mờ đen, Nam và Mẹ đứng sau nhìn tấm gương kỳ lạ đầy ngạc nhiên luôn.",
 "Linh nói dối nhỏ nhặt nhiều lần, nghĩ không ai biết nên cứ tiếp tục mãi không dừng","Linh thú nhận sự thật với Mẹ và sửa lỗi, từ nay nói thật dù khó nghe đến đâu",
 "Mẹ và lòng tin của bà","tấm gương sáng trong phản chiếu nụ cười thật của Linh rực rỡ như nắng sớm mai ấm áp","việc làm mới là khuôn mặt thật của mình, gương đời không giấu được điều gì đâu","Việc gì bạn làm mà gương sẽ phản chiếu mờ đen vậy bạn ơi?"),
(387,"Mưa Rơi Ngược","LUẬT: Mưa Roloc rơi ngược lên trời khi ai đó khóc một mình không ai an ủi, chỉ cần một người đến ngồi cạnh lắng nghe, mưa sẽ rơi xuôi trở lại dịu dàng",
 "cơn mưa ngược ngoài sân","Linh khóc một mình trong phòng, mưa ngoài sân bỗng rơi ngược lên trời kỳ lạ, Nam và Mẹ chạy ra nhìn những giọt nước bay lên mây đầy ngỡ ngàng khó hiểu.",
 "Nam thấy em khóc cũng bỏ đi chơi, nghĩ khóc một lúc rồi tự hết buồn thôi mà","Nam ngồi cạnh lắng nghe Linh khóc, không khuyên vội chỉ ở bên em thật lâu ấm áp",
 "người bạn đang khóc một mình","mưa rơi xuôi trở lại dịu dàng, cầu vồng hiện lên sau cơn mưa đẹp rực rỡ sắc màu tươi","nỗi buồn cần người ngồi cạnh lắng nghe, không cần lời khuyên vội vàng gì đâu bạn ạ","Ai đang khóc một mình cần bạn ngồi cạnh lắng nghe vậy bạn ơi?"),
(388,"Căn Phòng Không Có Lối Ra","LUẬT: Căn phòng Roloc không có cửa ra cho người giữ bí mật nặng lòng, nói thật điều giấu kín với người tin cậy, cánh cửa sẽ hiện ra sáng rực rỡ ngay",
 "căn phòng trống cuối nhà","Nam bước vào căn phòng trống, cánh cửa biến mất sau lưng, cậu gọi mãi không ai nghe, Linh và Mẹ gõ tường bên ngoài lo lắng tìm cách cứu cậu ra ngay.",
 "Nam giấu kín lỗi lầm làm vỡ đồ của Mẹ, càng giấu càng nặng lòng không dám nói thật","Nam nói thật lỗi lầm với Mẹ và xin lỗi, chấp nhận sửa sai bằng việc làm cụ thể",
 "chính lòng nhẹ nhõm của Nam","cánh cửa hiện ra sáng rực, Nam bước ra ôm Mẹ khóc nhẹ nhõm hạnh phúc vô cùng luôn rồi","bí mật nặng lòng nhốt mình trong phòng kín, nói thật mới mở được lối ra sáng","Điều gì bạn đang giấu kín nặng lòng chưa dám nói thật vậy bạn?"),
(389,"Chiếc Ghế Giữ Người","LUẬT: Ghế gỗ giữ chặt người ngồi lì không chịu đứng dậy giúp việc nhà, ai đứng lên làm việc chung ghế sẽ thành ghế êm nhất để nghỉ ngơi xứng đáng",
 "chiếc ghế gỗ phòng khách","Nam ngồi ghế chơi game, ghế bỗng giữ chặt cậu không đứng dậy được, Linh và Mẹ dọn nhà một mình mệt mỏi nhìn cậu ngồi lì đầy bất lực luôn rồi đấy.",
 "Nam ngồi lì chơi game mặc Mẹ và em dọn dẹp, việc nhà coi như không phải của mình","Nam đứng dậy chia việc nhà cùng Mẹ và Linh, làm xong mới ngồi nghỉ ngơi thoải mái",
 "Mẹ đỡ mệt mỏi việc nhà","chiếc ghế thành ghế êm ái nhất nhà, Nam ngồi nghỉ xứng đáng sau khi làm việc chung","nghỉ ngơi xứng đáng sau khi góp sức, ngồi lì chỉ bị ghế giữ chặt thêm thôi bạn","Việc nhà nào bạn hay ngồi lì trốn tránh nhất vậy bạn ơi này?"),
(390,"Ngôi Nhà Nhớ Mọi Thứ","LUẬT: Ngôi nhà Roloc nhớ mọi lời nói trong nhà, lời yêu thương làm nhà ấm sáng, lời giận dữ làm tường nứt lạnh, nói lời tử tế nhà sẽ tự sửa lành lại",
 "ngôi nhà nhỏ của cả gia đình","Nam giận dữ hét lớn trong nhà, bức tường bỗng nứt một vệt lạnh buốt, Linh và Mẹ ôm nhau nhìn ngôi nhà run lên như đang buồn bã đau đớn vô cùng luôn.",
 "Cả nhà hay nói lời giận dữ lúc mệt, quên mất lời nói làm người thân đau lòng thế nào","Cả nhà tập nói lời tử tế yêu thương mỗi ngày, giận cũng nói nhẹ nhàng tôn trọng nhau",
 "trái tim của mọi người trong nhà","bức tường lành lại sáng ấm, ngôi nhà rực rỡ ánh đèn vàng hạnh phúc như chưa từng nứt","nhà nhớ mọi lời mình nói, lời tử tế làm nhà ấm, lời giận làm nhà nứt lạnh","Lời tử tế nào bạn muốn nói với người nhà hôm nay vậy bạn?"),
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
