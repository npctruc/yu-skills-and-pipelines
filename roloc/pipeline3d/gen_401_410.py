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
(401,"Chiếc Khăn Chỉ Ấm Khi Quàng Cho Người Lạnh Hơn","LUẬT: Khăn Roloc chỉ ấm khi quàng cho người đang lạnh hơn mình, giữ khăn riêng khăn sẽ lạnh buốt, san sẻ hơi ấm khăn mới mềm mại ấm áp cả ngày dài",
 "chiếc khăn len trên ghế","Nam quàng chặt chiếc khăn len cho riêng mình, khăn bỗng lạnh buốt như băng, Linh run rẩy bên cạnh, Mẹ nhìn hai con lo lắng giữa buổi sáng mùa đông lạnh giá.",
 "Nam giữ khăn ấm cho riêng mình, mặc kệ Linh đang run vì lạnh bên cạnh","Nam tháo khăn quàng cho Linh trước, hai anh em cùng chia nhau hơi ấm nhỏ bé",
 "Linh hết run vì lạnh","chiếc khăn ấm áp mềm mại, hai anh em cùng quàng chung cười vui giữa sân nhà nắng sớm","san sẻ hơi ấm khăn mới ấm, giữ riêng cho mình khăn lạnh buốt như băng thôi","Bạn sẽ quàng khăn ấm cho ai hôm nay vậy bạn ơi này nhé mọi người?"),
(402,"Chiếc Chuông Chỉ Kêu Khi Có Người Cần Giúp","LUẬT: Chuông Roloc chỉ kêu khi có người thật sự cần giúp đỡ, rung chuông đùa nghịch chuông sẽ im lặng, lắng nghe tiếng chuông người tốt mới đến kịp lúc cần thiết",
 "chiếc chuông nhỏ trước cổng","Nam rung chuông đùa nghịch liên tục, chiếc chuông bỗng im lặng không kêu nữa, Linh và Mẹ ngạc nhiên, ngoài cổng có bà cụ đang cần giúp đỡ mà không ai hay biết.",
 "Nam hay rung chuông đùa, làm cả nhà mất cảnh giác khi có người cần giúp thật","Nam lắng nghe tiếng chuông và chạy ra cổng giúp bà cụ xách giỏ đồ nặng trĩu",
 "bà cụ được giúp đỡ kịp lúc","chiếc chuông kêu vang trong trẻo, hàng xóm chạy đến giúp nhau rộn ràng cả con phố nhỏ","lắng nghe tiếng chuông mới giúp kịp lúc, đùa nghịch chỉ làm chuông im lặng thôi nhé","Tiếng chuông nào bạn cần lắng nghe hôm nay vậy bạn ơi này nhé mọi người?"),
(403,"Con Diều Chỉ Bay Khi Buông Tay Đúng Lúc","LUẬT: Diều Roloc chỉ bay cao khi người thả biết buông tay đúng lúc, nắm chặt dây không thả diều sẽ rơi xuống, tin tưởng buông tay diều mới bay lên trời xanh",
 "con diều giấy trên sân","Nam nắm chặt dây diều không chịu buông, con diều giấy rơi xuống sân cỏ, Linh và Mẹ nhìn cậu tiếc nuối, gió chiều thổi mạnh mà diều vẫn nằm yên dưới đất.",
 "Nam sợ mất diều nên nắm chặt dây, không dám thả cho diều bay lên cao","Nam hít sâu rồi buông tay đúng lúc, tin tưởng để diều tự bay theo gió chiều",
 "Linh reo vui nhìn diều bay","con diều bay cao vút trời xanh, đuôi diều phấp phới rực rỡ trên thị trấn Mười Ba yên bình","tin tưởng buông tay diều mới bay cao, nắm chặt sợ hãi chỉ làm diều rơi thôi","Điều gì bạn cần buông tay đúng lúc vậy bạn ơi này nhé mọi người thân mến?"),
(404,"Tấm Thảm Chỉ Mềm Khi Bỏ Giày Gọn Gàng","LUẬT: Thảm Roloc chỉ mềm khi mọi người bỏ giày gọn gàng ngoài cửa, giày dép lộn xộn thảm sẽ cứng như đá, ngăn nắp từ cửa vào nhà mới ấm êm dễ chịu",
 "tấm thảm trước cửa nhà","Nam đá giày lộn xộn giữa cửa, tấm thảm bỗng cứng như đá lạnh buốt, Linh và Mẹ bước vào đau chân, cả nhà nhìn đống giày dép ngổn ngang thở dài ngao ngán.",
 "Nam về nhà đá giày lung tung, không bao giờ xếp gọn gàng ngoài cửa như Mẹ dặn","Nam xếp giày dép cả nhà ngay ngắn thành hàng, quét sạch bụi trước cửa nhà mình",
 "Mẹ vui vì nhà gọn gàng","tấm thảm mềm mại êm ái trở lại, bước chân cả nhà nhẹ nhàng ấm áp khắp phòng khách nhỏ","ngăn nắp từ cửa nhà mới ấm êm, giày dép lộn xộn thảm cứng như đá thôi","Đôi giày nào bạn sẽ xếp gọn hôm nay vậy bạn ơi này nhé mọi người?"),
(405,"Ngọn Đèn Chỉ Sáng Khi Học Bài Cùng Nhau","LUẬT: Đèn Roloc chỉ sáng rõ khi anh em học bài cùng nhau, học một mình đèn sẽ mờ dần, cùng nhau giảng bài ánh sáng mới đủ đầy soi rõ trang sách",
 "ngọn đèn bàn học buổi tối","Nam học bài một mình, ngọn đèn bàn bỗng mờ dần không thấy chữ, Linh ngồi bàn bên cũng tối om, Mẹ bước vào ngạc nhiên nhìn hai con dụi mắt mỏi mệt.",
 "Nam không chịu giảng bài cho Linh, hai anh em học riêng ai nấy lo phần mình","Nam rủ Linh học cùng, giảng lại bài khó cho em, em đọc bài văn cho anh nghe",
 "Linh hiểu bài khó","ngọn đèn sáng rõ ấm áp, trang sách hiện rõ từng chữ, hai anh em học vui vẻ bên nhau","học cùng nhau đèn mới sáng rõ, học riêng một mình ánh sáng mờ dần thôi nhé","Bạn sẽ học bài cùng ai tối nay vậy bạn ơi này nhé mọi người thân mến?"),
(406,"Hộp Thư Chỉ Mở Khi Viết Lời Động Viên","LUẬT: Hộp thư Roloc chỉ mở khi có thư động viên gửi người đang buồn, thư chỉ trích hộp sẽ khóa chặt, lời động viên chân thành hộp mới mở ra điều bất ngờ",
 "chiếc hộp thư trước cổng","Chiếc hộp thư khóa chặt không mở được, Nam viết thư chê bai bạn cùng lớp, Linh và Mẹ nhìn hộp thư ngạc nhiên, bên trong như có điều gì đang chờ đợi ai đó.",
 "Nam hay viết lời chê bai bạn bè, không bao giờ động viên ai khi họ buồn bã","Nam viết thư động viên bạn đang buồn, kể những điều tốt đẹp bạn đã làm được",
 "người bạn được động viên","chiếc hộp thư mở ra đầy thư cảm ơn, bạn bè gửi lại những lời ấm áp khắp thị trấn nhỏ","lời động viên chân thành hộp mới mở, thư chỉ trích chỉ làm hộp khóa chặt thôi","Lời động viên nào bạn sẽ viết hôm nay vậy bạn ơi này nhé mọi người?"),
(407,"Đồng Hồ Cát Chỉ Chảy Khi Làm Việc Đúng Giờ","LUẬT: Đồng hồ cát Roloc chỉ chảy khi người dùng làm việc đúng giờ đã hẹn, trì hoãn việc đồng hồ sẽ đứng yên, bắt đầu đúng lúc cát mới chảy đều đặn êm đềm",
 "chiếc đồng hồ cát trên bàn","Chiếc đồng hồ cát đứng yên không chảy hạt nào, Nam trì hoãn bài tập mãi chưa làm, Linh và Mẹ nhìn cậu lo lắng, buổi tối trôi qua mà sách vở vẫn đóng kín.",
 "Nam hẹn giờ học bài rồi lại trì hoãn chơi game, việc gì cũng để đến phút cuối","Nam bắt đầu làm bài đúng giờ đã hẹn, tắt điện thoại và tập trung học thật chăm chỉ",
 "Linh học cùng anh đúng giờ","cát chảy đều đặn êm đềm, bài tập xong sớm, cả nhà có buổi tối thảnh thơi bên nhau vui vẻ","bắt đầu đúng lúc cát mới chảy đều, trì hoãn chỉ làm thời gian đứng yên thôi nhé","Việc gì bạn sẽ bắt đầu đúng giờ vậy bạn ơi này nhé mọi người thân mến?"),
(408,"Vườn Hoa Chỉ Nở Khi Tưới Bằng Nước Để Dành","LUẬT: Hoa Roloc chỉ nở khi tưới bằng nước mưa để dành tiết kiệm, lãng phí nước hoa sẽ héo úa, biết dành dụm cho ngày khô hạn vườn mới rực rỡ sắc màu",
 "khu vườn nhỏ sau nhà","Nam xả nước lãng phí tưới sân, khu vườn hoa bỗng héo úa khô cằn, Linh và Mẹ nhìn những bông hoa rũ xuống buồn bã, nắng chiều gay gắt trên sân nhà nhỏ bé.",
 "Nam dùng nước thoải mái không tiết kiệm, không bao giờ để dành nước mưa cho vườn","Nam hứng nước mưa để dành, tưới hoa vừa đủ mỗi sáng, dạy Linh cách tiết kiệm nước",
 "khu vườn được tưới vừa đủ","vườn hoa nở rực rỡ sắc màu, ong bướm bay về rộn ràng khắp sân nhà nhỏ yên bình","biết dành dụm vườn mới rực rỡ, lãng phí nước hoa héo úa khô cằn thôi nhé mọi người","Bạn sẽ tiết kiệm nước bằng cách nào vậy bạn ơi này nhé mọi người thân mến?"),
(409,"Chiếc Ba Lô Chỉ Nhẹ Khi Bỏ Bớt Giận Dỗi","LUẬT: Ba lô Roloc càng chứa nhiều giận dỗi càng nặng, tha thứ và bỏ bớt giận hờn ba lô sẽ nhẹ dần, lòng nhẹ nhõm bước chân mới thanh thản trên đường dài",
 "chiếc ba lô đi học của Nam","Chiếc ba lô của Nam bỗng nặng trĩu không đeo nổi, cậu giận dỗi bạn cùng lớp cả ngày, Linh và Mẹ giúp cậu đỡ ba lô giữa sân trường đông học sinh qua lại.",
 "Nam giữ mãi giận dỗi trong lòng, không chịu tha thứ cho bạn dù bạn đã xin lỗi","Nam tha thứ cho bạn và nói chuyện lại vui vẻ, bỏ bớt giận hờn trong lòng mình",
 "người bạn được tha thứ","chiếc ba lô nhẹ bẫng trên vai, Nam chạy nhảy vui vẻ khắp sân trường cùng bạn bè thân thiết","tha thứ lòng mới nhẹ nhõm thanh thản, giữ giận dỗi chỉ làm ba lô nặng trĩu thôi","Giận dỗi nào bạn sẽ bỏ bớt hôm nay vậy bạn ơi này nhé mọi người?"),
(410,"Chiếc Ghế Chỉ Êm Khi Mời Người Mệt Ngồi Trước","LUẬT: Ghế Roloc chỉ êm khi mời người mệt ngồi trước mình, tranh ghế ngồi trước ghế sẽ cứng lạnh, nhường chỗ cho người cần ghế mới êm ái ấm áp dễ chịu",
 "chiếc ghế gỗ trong phòng khách","Nam tranh ngồi chiếc ghế êm nhất, ghế bỗng cứng lạnh khó chịu, Ông Tư đứng mệt mỏi bên cạnh, Linh và Mẹ nhìn cậu lắc đầu buồn bã trong phòng khách nhỏ yên tĩnh.",
 "Nam lúc nào cũng tranh chỗ ngồi tốt nhất, không để ý Ông Tư đang mệt cần ngồi nghỉ","Nam đứng dậy mời Ông Tư ngồi ghế êm trước, mình ngồi ghế nhỏ bên cạnh ông trò chuyện",
 "Ông Tư được ngồi nghỉ ngơi","chiếc ghế êm ái ấm áp trở lại, Ông Tư mỉm cười kể chuyện xưa cho hai cháu nghe vui vẻ","nhường chỗ người cần ghế mới êm ái, tranh ngồi trước chỉ cứng lạnh khó chịu thôi","Bạn sẽ nhường ghế cho ai hôm nay vậy bạn ơi này nhé mọi người thân mến?"),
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
