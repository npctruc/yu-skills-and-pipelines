#!/usr/bin/env python3
# Convert 451-460 Roloc (titles from ChatGPT batch)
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
(451,"Nước Không Thể Hòa Lại","LUẬT: Nước đã đổ không hòa lại, lời đã nói không rút lại được",
 "ly nước đổ trên bàn ăn","Nam hất đổ ly nước đầy, nước tràn khắp bàn không sao gom lại vào ly được, Linh và Mẹ vội lau bàn, cậu vừa lỡ lời nặng với em gái mình luôn rồi đấy.",
 "Nam nói lời tổn thương lúc nóng giận, nghĩ xin lỗi xong là mọi chuyện như chưa từng xảy ra",
 "Nam cẩn thận lời nói trước khi thốt ra, lỡ sai thì chân thành sửa chữa bằng hành động thật",
 "Linh đang buồn vì lời anh nói","nước trên bàn tự chảy thành hình trái tim sáng, Linh mỉm cười tha thứ cho anh trai mình luôn",
 "nước đổ không hốt lại, lời nói cũng vậy, cẩn thận trước khi nói mới là khôn ngoan","Lời nói nào bạn ước chưa từng thốt ra vậy bạn ơi này nhé?"),
(452,"Giấy Không Thể Dán Lại","LUẬT: Giấy đã xé dán lại vẫn còn vết, niềm tin cũng vậy thôi",
 "tờ giấy vẽ bị xé đôi trên bàn học","Linh khóc nhìn bức tranh bị Nam xé đôi lúc giận, dán lại vẫn hằn vết rách rõ ràng, Mẹ và Ông Tư nhìn hai anh em buồn bã lắc đầu thở dài luôn rồi đấy.",
 "Nam phá hỏng đồ của em khi tức giận, nghĩ dán lại là xong không cần xin lỗi thật lòng",
 "Nam tôn trọng đồ đạc của người khác, lỡ làm hỏng thì đền bù và xin lỗi chân thành nhất",
 "bức tranh tâm huyết của Linh nhỏ","vết dán trên tranh biến thành đường hoa vàng, Linh ôm anh cười, bức tranh còn đẹp hơn trước nữa",
 "giấy xé dán lại vẫn còn vết, giữ gìn từ đầu mới không làm đau lòng người thân","Thứ gì của người thân bạn từng làm hỏng rồi hối hận vậy bạn?"),
(453,"Khăn Không Thể Gấp Lại","LUẬT: Khăn đã nhàu gấp lại vẫn nhăn, thời gian cũng vậy thôi",
 "chiếc khăn tay nhàu nát trên ghế","Mẹ vuốt mãi chiếc khăn nhàu vẫn không phẳng lại được, Nam và Linh nhìn nhau nhớ những ngày lười biếng bỏ phí, thời gian đã qua không quay lại được nữa rồi các con ạ.",
 "Hai anh em bỏ phí thời gian chơi game cả ngày, việc học việc nhà đều để mai tính sau",
 "Hai anh em quý trọng từng giờ, học chơi nghỉ ngơi cân bằng, hôm nay làm tốt việc hôm nay",
 "chính tương lai của hai anh em","chiếc khăn tự phẳng phiu thơm tho, cả nhà lên kế hoạch ngày mới tràn đầy năng lượng vui tươi luôn",
 "thời gian nhàu rồi không gấp lại được, dùng tốt hôm nay mới không tiếc nuối ngày mai","Giờ nào hôm nay bạn muốn dùng thật ý nghĩa vậy bạn ơi này?"),
(454,"Bong Bóng Không Thể Ghép Lại","LUẬT: Bong bóng vỡ không ghép lại, cơ hội qua rồi khó tìm lại",
 "bong bóng xà phòng vỡ trong sân nhà","Bong bóng Linh thổi vỡ tan trong nắng, Nam cố ghép lại chỉ còn vệt nước trên tay, Mẹ và Ông Tư nhìn hai anh em tiếc nuối cơ hội vừa vụt qua mất rồi đấy.",
 "Nam chần chừ bỏ lỡ cơ hội thi tài năng, nghĩ lần sau còn nhiều nên không cần cố gắng ngay",
 "Nam nắm bắt cơ hội khi nó đến, chuẩn bị sẵn sàng và dũng cảm thử sức mình ngay hôm nay",
 "ước mơ biểu diễn của chính Nam","bong bóng mới bay lên thành chùm cầu vồng, Nam đăng ký thi tự tin, cả nhà vỗ tay cổ vũ",
 "bong bóng vỡ không ghép lại, cơ hội đến phải nắm lấy trước khi nó tan biến mất","Cơ hội nào bạn từng bỏ lỡ rồi tiếc mãi vậy bạn ơi này nhé?"),
(455,"Đĩa Không Thể Xếp Lại","LUẬT: Đĩa vỡ xếp lại vẫn nứt, lời hứa vỡ cũng vậy thôi",
 "chiếc đĩa sứ vỡ trên sàn bếp","Nam làm vỡ đĩa quý của Mẹ, xếp mảnh lại vẫn thấy đường nứt chạy dài, Linh và Ông Tư nhìn cậu cúi đầu, cậu vừa thất hứa với Mẹ lần thứ ba rồi đấy.",
 "Nam hứa rồi quên, thất hứa nhiều lần làm Mẹ và Linh dần không còn tin lời cậu nữa",
 "Nam giữ lời hứa bằng hành động cụ thể, hứa điều gì làm đúng điều ấy đến nơi đến chốn",
 "niềm tin của Mẹ dành cho Nam","đường nứt trên đĩa thành hoa văn vàng đẹp, Mẹ ôm Nam, niềm tin được hàn gắn ấm áp luôn",
 "đĩa vỡ xếp lại vẫn nứt, giữ lời hứa từ đầu mới giữ được niềm tin người thân","Lời hứa nào bạn cần giữ ngay tuần này vậy bạn ơi này nhé?"),
(456,"Sợi Chỉ Không Thể Nối Lại","LUẬT: Chỉ đứt nối lại vẫn có nút, tình bạn cũng vậy thôi",
 "sợi chỉ đỏ đứt trên tay Linh","Sợi chỉ tình bạn Linh buộc với bạn thân bỗng đứt đôi, nối lại vẫn còn nút thắt cộm lên, Nam và Mẹ nhìn cô bé buồn bã nhớ trận cãi nhau hôm qua luôn rồi đấy.",
 "Linh cãi nhau nói lời nặng với bạn thân, nghĩ làm hòa là mọi thứ nguyên vẹn như cũ ngay",
 "Linh xin lỗi chân thành và lắng nghe bạn, trân trọng tình bạn trước khi sợi chỉ đứt mất",
 "người bạn thân nhất của Linh nhỏ","nút thắt trên chỉ biến thành bông hoa đỏ nhỏ, hai bạn ôm nhau cười, tình bạn bền chặt hơn",
 "chỉ đứt nối lại vẫn có nút, giữ lời nhẹ nhàng mới giữ được tình bạn lâu dài","Người bạn nào bạn muốn làm hòa ngay hôm nay vậy bạn ơi này?"),
(457,"Màu Không Thể Trộn Lại","LUẬT: Màu đã trộn không tách lại, quyết định sai khó sửa lại",
 "bảng màu nước trộn lẫn trên bàn vẽ","Nam trộn hết màu vào nhau thành màu xám đục, không tách lại được nữa, Linh và Mẹ nhìn bức tranh hỏng, cậu vừa quyết định vội vàng làm cả nhóm mất điểm luôn rồi đấy.",
 "Nam quyết định vội vàng không suy nghĩ, trộn lẫn mọi việc làm hỏng kế hoạch của cả nhóm bạn",
 "Nam suy nghĩ kỹ trước quyết định quan trọng, hỏi ý kiến mọi người rồi mới bắt tay làm việc",
 "cả nhóm bạn của Nam ở lớp","màu xám bỗng tách thành cầu vồng rực rỡ, bức tranh nhóm đoạt giải, ai cũng vui mừng chúc nhau luôn",
 "màu trộn rồi không tách lại, quyết định kỹ từ đầu mới không hối hận về sau này","Quyết định nào bạn cần suy nghĩ kỹ hơn vậy bạn ơi này nhé?"),
(458,"Cánh Hoa Không Thể Ghép Lại","LUẬT: Hoa rụng ghép lại vẫn héo, tuổi thơ qua không trở lại",
 "cánh hoa hồng rụng dưới gốc cây","Linh nhặt cánh hoa rụng ghép lại vào bông hoa, cánh hoa vẫn héo úa không tươi lại được, Nam và Mẹ nhìn cô bé tiếc nuối những ngày hè vừa qua mất rồi đấy các con.",
 "Hai anh em chỉ mải điện thoại, bỏ qua những khoảnh khắc đẹp bên gia đình mỗi ngày trôi qua",
 "Hai anh em trân trọng khoảnh khắc hiện tại, chơi cùng nhau và ghi nhớ kỷ niệm đẹp mỗi ngày",
 "kỷ niệm tuổi thơ của cả nhà","cánh hoa rụng bay thành đàn bướm hồng, cả nhà chụp ảnh kỷ niệm cười vang dưới nắng chiều ấm",
 "hoa rụng không ghép lại, khoảnh khắc đẹp phải trân trọng khi nó còn đang ở đây","Khoảnh khắc nào bên gia đình bạn muốn giữ mãi vậy bạn ơi này?"),
(459,"Kem Không Thể Đóng Lại","LUẬT: Kem tan đóng lại mất vị, nhiệt tình nguội khó hâm lại",
 "ly kem tan chảy trên bàn nắng","Kem Linh để quên tan thành nước ngọt, bỏ tủ đá đóng lại ăn mất hết vị ngon, Nam và Mẹ nhìn cô bé tiếc, nhiệt tình học vẽ của cô cũng nguội dần rồi đấy.",
 "Linh bỏ dở đam mê vẽ tranh giữa chừng, nhiệt tình nguội lạnh rồi muốn bắt đầu lại thật khó khăn",
 "Linh kiên trì luyện tập mỗi ngày một ít, giữ lửa đam mê không để nó tan chảy mất đi",
 "ước mơ họa sĩ của chính Linh","ly kem mới hiện ra vị cầu vồng, Linh vẽ bức tranh đẹp nhất, cả nhà trầm trồ khen ngợi luôn",
 "kem tan đóng lại mất vị, đam mê phải giữ lửa mỗi ngày mới còn ngon ngọt","Đam mê nào bạn đang để nguội dần vậy bạn ơi này nhé bạn?"),
(460,"Vết Nứt Không Thể Hàn Lại","LUẬT: Vết nứt hàn lại vẫn thấy dấu, sửa sai thật lòng mới lành",
 "vết nứt trên tường nhà cũ kỹ","Vết nứt trên tường nhà hàn lại vẫn hằn dấu dài, Nam và Linh nhìn Mẹ lo lắng, chuyện cãi nhau tuần trước vẫn để lại khoảng cách trong nhà mình luôn rồi đấy các con ạ.",
 "Cả nhà cãi nhau rồi im lặng né tránh, không ai chịu nói lời xin lỗi trước với nhau cả",
 "Cả nhà ngồi lại nói chuyện thẳng thắn, xin lỗi và tha thứ, cùng sửa vết nứt trong lòng nhau",
 "sự ấm áp của cả gia đình nhỏ","vết nứt trên tường thành dây leo hoa nở, căn nhà ấm áp tiếng cười, ai cũng nhẹ lòng luôn",
 "vết nứt hàn lại vẫn thấy dấu, nhưng sửa sai thật lòng thì nhà vẫn ấm như xưa","Vết nứt nào trong nhà bạn cần hàn gắn vậy bạn ơi này nhé?"),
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
