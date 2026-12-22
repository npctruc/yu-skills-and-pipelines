#!/usr/bin/env python3
# Convert 421-430 Roloc (titles from ChatGPT batch)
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
(421,"Máy Ảnh Chụp Tương Lai","LUẬT: Máy ảnh cho thấy điều xảy ra mười phút sau khi bấm máy",
 "chiếc máy ảnh cũ ở sân ga","Nam đánh rơi máy ảnh khi thấy hình Linh nằm bất động trên sân ga, Mẹ khóc bên cạnh, còn Linh thật đang đứng khỏe mạnh ngay trước mặt anh trai mình lúc này.",
 "Nam cứ chụp và xóa hình để né tương lai, càng xóa người gặp nạn càng đổi sang người thân khác",
 "Nam giữ máy ảnh, cùng cả nhà đối mặt và chuẩn bị cứu nhau thay vì trốn chạy số phận",
 "Linh và Mẹ khỏi nguy hiểm ở sân ga","máy ảnh hiện hình cả nhà cười hạnh phúc mười phút sau, sân ga bừng sáng ấm áp vô cùng luôn",
 "biết trước tương lai không bằng cùng nhau thay đổi nó bằng lòng dũng cảm và tình thân","Nam nên xóa tiếp hình của Mẹ hay giữ máy ảnh tìm cách cứu tất cả vậy bạn?"),
(422,"Chiếc Ghế Không Ai Được Ngồi","LUẬT: Ngồi ghế số mười ba sẽ bị lấy đi một ký ức quan trọng",
 "chiếc ghế số mười ba trong hành lang","Mẹ ngồi xuống chiếc ghế trống rồi ôm ngực, Linh khóc gọi bác sĩ, Mẹ nhìn con gái xa lạ hỏi cô là người nhà bệnh nhân nào vậy cháu ơi này.",
 "cả nhà lần lượt ngồi ghế để đổi ký ức cho nhau, càng đổi càng có người quên mất gia đình mình",
 "cả nhà cùng nhắc lại kỷ niệm và không để ai một mình gánh hậu quả của chiếc ghế nữa",
 "Mẹ nhớ lại Linh và Nam","ký ức trở về, Mẹ ôm hai con gọi đúng tên, chiếc ghế lặng im không còn gọi ai nữa",
 "ký ức gia đình giữ bằng yêu thương mỗi ngày, không phải đánh đổi một mình trong im lặng","Gia đình nên phá chiếc ghế hay để Ông Tư ngồi nhận hậu quả vậy bạn ơi?"),
(423,"Người Đưa Thư Lúc Nửa Đêm","LUẬT: Thư từ tương lai chỉ thành thật khi mọi người tin vào nó",
 "phong bì trượt vào nhà lúc nửa đêm","Linh mở thư nửa đêm rồi ngã quỵ đọc tin Nam đã qua đời, dù anh đang đứng ngay trước mặt, chữ ký trong thư lại đúng là của chính Nam luôn rồi.",
 "cả nhà tin và làm theo từng lá thư, nỗi sợ chia rẽ mọi người đúng như thư đã viết sẵn",
 "cả nhà đọc thư cùng nhau và tuyên bố không làm theo, tin tưởng nhau hơn lời tiên tri lạnh lẽo",
 "Nam khỏi lá thư ngày mai","người đưa thư lùi vào bóng tối, phong bì tan thành tro, cả nhà ôm nhau bình yên trở lại",
 "nỗi sợ chỉ mạnh khi ta tin nó, đoàn kết mới phá được lời tiên tri xấu nhất","Gia đình nên mở thư của Ông Tư hay đốt nó ngay vậy bạn ơi này?"),
(424,"Thang Máy Đi Xuống Tầng Âm","LUẬT: Thang máy tầng âm giữ những điều chưa từng xảy ra",
 "nút tầng âm trong thang máy chung cư","Nam bước ra thang máy thấy Linh khóc trước căn hộ cháy rụi, dù nhà họ vẫn nguyên vẹn, tiếng chuông thang máy lại vang lên dù không ai bấm gọi cả đâu nhé.",
 "Nam và Linh xuống tầng âm một mình, càng đi sâu càng gặp phiên bản khác của chính gia đình mình",
 "cả nhà nắm tay nhau, nhớ kỷ niệm thật để phân biệt người thân thật giữa bao phiên bản giả",
 "Linh thoát khỏi tầng âm sâu nhất","thang máy mở ra hành lang sáng, cả nhà trở về căn hộ nguyên vẹn ôm nhau mừng rỡ vô cùng",
 "người thân thật nhận ra bằng kỷ niệm chung, không phải khuôn mặt giống hệt nhau đâu bạn ạ","Linh nên quay xuống cứu Nam hay khóa thang máy bảo vệ mọi người vậy bạn?"),
(425,"Chiếc Đồng Hồ Đếm Ngược","LUẬT: Đồng hồ đếm về không, chủ nhân mất một ngày tuổi thọ",
 "chiếc đồng hồ cũ trên tay Ông Tư","Ông Tư ngã xuống giữa chợ khi đồng hồ đếm về số không, Linh khóc gọi người giúp, ông tỉnh lại nói thời gian của mình vừa bị lấy mất một ngày rồi.",
 "Linh giành lấy đồng hồ nhận hậu quả thay ông, kim đếm ngược lại chạy nhanh hơn trước rất nhiều",
 "cả nhà cùng tìm chủ nhân ban đầu bên sông và trả lại món nợ thời gian bằng lòng biết ơn",
 "Ông Tư khỏi món nợ thời gian cũ","đồng hồ dừng hẳn, tóc Ông Tư khỏe lại, cả nhà quây quần bên bờ sông cười nhẹ nhõm luôn",
 "thời gian đánh đổi vì người thân quý giá, nhưng không ai nên gánh nợ một mình mãi","Linh nên giữ đồng hồ cứu Ông Tư hay trả lại người bên sông vậy bạn?"),
(426,"Cửa Hàng Bán Ký Ức","LUẬT: Mua một ký ức sẽ quên đi người thân yêu nhất của mình",
 "những chiếc lọ ký ức trong cửa hàng lạ","Linh bước vào cửa hàng thấy ký ức thơ ấu của mình bày bán trong lọ thủy tinh, Nam cầm một lọ lên, khuôn mặt Linh trong ký ức bỗng biến mất luôn rồi.",
 "Mẹ muốn mua giọng nói của chồng, dù biết mình có thể quên mất một trong hai đứa con",
 "cả nhà giữ kỷ niệm bằng cách kể lại cho nhau nghe, không đánh đổi người thân lấy quá khứ",
 "ký ức năm mười tuổi của Linh","chiếc lọ vỡ sáng, Linh nhớ người cứu mình là Ông Tư, cả nhà ôm nhau khóc cười hạnh phúc",
 "ký ức quý nhất là người thân còn bên cạnh, đừng đổi hiện tại lấy quá khứ đã qua","Gia đình nên mua lại ký ức cho Ông Tư hay rời cửa hàng mãi mãi vậy bạn?"),
(427,"Chiếc Cầu Không Có Bờ Bên Kia","LUẬT: Cầu chỉ cho qua khi bỏ lại điều quý giá nhất của mình",
 "cây cầu gỗ dài trong sương mù","Nam chạy qua cầu cứu Linh giữa dòng nước, càng chạy cầu càng dài vô tận, Linh gọi anh quay lại vì phía sau cô chỉ còn sương mù dày đặc lạnh lẽo.",
 "Nam ném đồ kỷ niệm xuống sông và suýt quên hình ảnh Linh, cây cầu vẫn không ngắn lại chút nào",
 "Nam giữ hình ảnh em gái trong tim, Linh chọn chạy về phía anh thật bằng trái tim mình",
 "Linh qua cầu an toàn về nhà","cây cầu ngắn lại vững chắc, hai anh em lên bờ ôm nhau, sương mù tan biến hết luôn rồi",
 "điều quý giá nhất là người thân trong tim, giữ chặt tình thân mới qua được bờ bên kia","Nam nên quay lại cầu cứu Mẹ hay tìm cách phá cây cầu vậy bạn ơi?"),
(428,"Người Hàng Xóm Không Có Bóng","LUẬT: Người không có bóng đã đánh mất linh hồn cho giao kèo cũ",
 "người hàng xóm đứng dưới nắng sân nhà","Mẹ đánh rơi chậu hoa khi thấy hàng xóm mới đứng dưới nắng mà không có bóng, bóng mọi người rõ ràng, chỉ riêng người đàn ông kia trống không trên mặt đất.",
 "cả nhà tránh né và lắp đèn khắp sân, bóng của Linh vẫn mờ dần mỗi ngày không sao ngăn nổi",
 "Mẹ và Ông Tư đối mặt giao kèo cũ, nói thật và cùng nhau trả món nợ linh hồn năm xưa",
 "bóng của Linh và Ông Tư","bóng Ông Tư trở về dưới nắng, người hàng xóm mỉm cười tan biến, sân nhà sáng ấm trở lại",
 "món nợ cũ chỉ hết khi người trong cuộc dám đối mặt, trốn tránh chỉ làm bóng mờ thêm","Mẹ nên trả lại giao kèo hay tìm cách lấy bóng cho Ông Tư vậy bạn?"),
(429,"Chiếc Radio Phát Tin Ngày Mai","LUẬT: Radio phát tin ngày mai và nỗi sợ tạo ra tương lai ấy",
 "chiếc radio cũ phát tin chưa xảy ra","Linh nghe radio báo cháy nhà mình vào ngày mai rồi hoảng loạn gọi Nam, anh kiểm tra ổ điện khắp nhà, radio vẫn phát bản tin chưa hề xảy ra luôn rồi.",
 "cả nhà càng cố tránh bản tin càng hoảng loạn, khói bắt đầu bốc lên đúng như radio đã báo trước",
 "cả nhà bình tĩnh kiểm tra an toàn cùng nhau, không để nỗi sợ điều khiển mọi quyết định của mình",
 "cả nhà khỏi vụ cháy ngày mai","radio im bặt, khói tan hết, cả nhà ngồi bên nhau bình yên nghe tiếng đêm yên tĩnh trở lại",
 "tin xấu chỉ thành thật khi nỗi sợ dẫn đường, bình tĩnh đoàn kết mới đổi được ngày mai","Gia đình nên tìm chiếc radio mới hay rời Roloc ngay lập tức vậy bạn ơi?"),
(430,"Hộp Nhạc Gọi Tên Người Chết","LUẬT: Nghe hộp nhạc gọi đủ ba lần sẽ phải đi theo người chết",
 "chiếc hộp nhạc cũ trên bàn của Mẹ","Mẹ mở hộp nhạc nghe giọng chồng gọi tên mình dù ông mất nhiều năm, Nam đóng hộp lại, giai điệu vẫn vang và giọng nói càng lúc càng rõ hơn nữa rồi.",
 "Mẹ giữ hộp nhạc và muốn nghe lần thứ ba, nỗi nhớ kéo bà xa dần khỏi hai đứa con mình",
 "cả nhà giúp Mẹ nói lời tạm biệt, đặt lá thư và chiếc vòng cạnh hộp nhạc với yêu thương",
 "Mẹ buông nỗi nhớ để sống tiếp","hộp nhạc khép lại dịu dàng, ánh sáng lạ tan đi, Mẹ ôm hai con mỉm cười nhẹ nhõm vô cùng",
 "nhớ người đã mất bằng yêu thương, nhưng đừng để nỗi nhớ kéo mình khỏi người còn sống","Gia đình nên phá hộp nhạc hay tìm người đã tạo ra nó vậy bạn ơi?"),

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
