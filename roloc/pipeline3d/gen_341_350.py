#!/usr/bin/env python3
# Convert 341-350 Roloc (10 new rules, self-created)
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
(341,"Hàng Đồ Vật Lộn Xộn","LUẬT: Đồ vật chỉ nằm yên khi mỗi món có một chỗ riêng, để lộn xộn đồ sẽ tự đổi chỗ và giấu mất món quan trọng nhất của nhà",
 "hàng đồ vật trong kho nhà","Nam mở cửa kho, đồ đạc tự nhảy đổi chỗ lộn xộn, chiếc chìa khóa nhà biến mất giữa đống hộp, Linh và Mẹ đứng nhìn sững sờ không hiểu chuyện gì.",
 "Nam ném mọi thứ vào kho không sắp xếp, giày dép sách vở lẫn lộn khắp nơi","Nam và Linh xếp mỗi món đồ vào một chỗ riêng có dán nhãn rõ ràng",
 "Mẹ dọn kho","chiếc chìa khóa tự hiện ra sáng bóng trên chiếc hộp được xếp ngay ngắn nhất","mỗi món đồ một chỗ riêng thì nhà cửa và đầu óc đều gọn gàng nhẹ nhõm","Góc lộn xộn nào trong nhà bạn cần được xếp lại đầu tiên vậy bạn ơi?"),
(342,"Chiếc Chum Khó Chiều","LUẬT: Chum chỉ đầy nước khi múc từng gáo chậm rãi kiên nhẫn, đổ vội một lúc chum sẽ cạn khô, nước biến mất không còn giọt nào nữa đâu",
 "chiếc chum nước sau nhà","Linh đổ cả xô nước vào chum, nước biến mất sạch trong chớp mắt, chum khô cong, Nam và Mẹ ngơ ngác nhìn đáy chum nứt nẻ dưới nắng trưa gay gắt.",
 "Nam lúc nào cũng làm mọi việc vội vàng hấp tấp, học bài cũng qua loa cho xong","Nam múc từng gáo nước chậm rãi và học bài từng phần nhỏ kiên nhẫn mỗi tối",
 "ông Tư tưới cây","chiếc chum đầy nước trong veo mát lạnh đủ dùng cho cả nhà suốt tuần","việc lớn làm từng bước nhỏ kiên nhẫn mới đầy được như chum nước này","Việc gì bạn đang làm vội vàng mà cần chậm lại từng bước vậy bạn?"),
(343,"Con Thuyền Giấy Bí Ẩn","LUẬT: Thuyền giấy chỉ trôi tới nơi khi viết điều ước kèm tên người mình muốn giúp, ước chỉ cho mình thuyền sẽ quay vòng mãi không đi đâu được",
 "con thuyền giấy trên suối","Linh thả thuyền giấy ước cho riêng mình, thuyền quay vòng tại chỗ rồi chìm dần, Nam và Mẹ đứng bờ suối nhìn theo đầy tiếc nuối và khó hiểu vô cùng.",
 "Linh chỉ ước mình được điểm cao nhất lớp mà không nghĩ đến bạn bè xung quanh","Linh viết điều ước giúp bạn cùng lớp học tốt hơn lên cánh thuyền giấy nhỏ",
 "bạn cùng lớp của Linh","con thuyền giấy trôi thẳng tới bờ bên kia lấp lánh ánh nắng vàng ấm áp","điều ước nghĩ cho người khác mới đưa mình đi xa được như thuyền giấy","Bạn sẽ viết tên ai lên con thuyền giấy điều ước của mình vậy bạn?"),
(344,"Vòng Tròn Đổi Chỗ","LUẬT: Ai đứng trong vòng tròn phấn sẽ đổi chỗ với người mình đang ghen tị, chỉ khi thật lòng chúc mừng họ vòng tròn mới tan biến hoàn toàn được",
 "vòng tròn phấn giữa sân","Nam bước vào vòng tròn phấn, bỗng thấy mình đứng ở sân nhà bạn thân, còn bạn đứng trong sân nhà mình, Linh và Mẹ chạy ra hoảng hốt gọi cậu.",
 "Nam ghen tị với bạn thân vì bạn được khen ngợi nhiều hơn mình ở trường học","Nam thật lòng chúc mừng bạn thân và học theo cách bạn chăm chỉ mỗi ngày",
 "bạn thân của Nam","vòng tròn phấn tan thành những hạt sáng bay lên trời chiều rực rỡ sắc màu","ghen tị đổi chỗ cho nhau mới hiểu ai cũng có nỗi khó riêng của mình","Bạn đang ghen tị với ai mà chưa dám chúc mừng họ vậy bạn ơi?"),
(345,"Cánh Cửa Không Chịu Mở","LUẬT: Cửa chỉ mở khi gõ nhẹ và chờ đợi lịch sự, đập cửa ầm ĩ cửa sẽ khóa chặt thêm, càng nóng vội càng không vào được nhà mình nữa đâu",
 "cánh cửa gỗ nhà Ông Tư","Nam đập cửa nhà Ông Tư ầm ĩ gọi lớn, cánh cửa bỗng khóa chặt cứng không nhúc nhích, Linh và Mẹ đứng sau khuyên cậu bình tĩnh lại ngay đi thôi.",
 "Nam nóng vội đập cửa, chen hàng, lúc nào cũng muốn được ưu tiên trước mọi người","Nam gõ cửa nhẹ nhàng chờ đợi và nhường người lớn tuổi đi trước mình",
 "Ông Tư mở cửa","cánh cửa gỗ tự mở ra êm ái, mùi trà nóng thơm lan tỏa khắp hiên nhà","lịch sự chờ đợi mở được mọi cánh cửa, nóng vội chỉ khóa chặt thêm thôi","Cánh cửa nào trong đời bạn đang cần gõ nhẹ thay vì đập mạnh vậy?"),
(346,"Chiếc Ly Không Được Đổ","LUẬT: Ly nước chỉ đầy khi rót chậm và nhìn thẳng vào ly, vừa rót vừa nhìn điện thoại nước sẽ tràn hết, ly mãi không đầy được dù rót bao nhiêu",
 "chiếc ly thủy tinh trên bàn","Nam vừa rót nước vừa xem điện thoại, nước tràn lênh láng khắp bàn mà ly vẫn trống rỗng, Linh và Mẹ vội lấy khăn lau trong sự ngỡ ngàng khó hiểu.",
 "Nam làm bài tập vừa xem điện thoại, ăn cơm cũng dán mắt vào màn hình nhỏ","Nam cất điện thoại, tập trung làm một việc cho xong rồi mới nghỉ ngơi vui chơi",
 "chính Nam học bài","chiếc ly đầy nước trong veo không tràn một giọt nào ra ngoài bàn ăn nữa","tập trung một việc mới đầy được như ly nước, chia trí chỉ tràn hết thôi","Việc gì bạn hay vừa làm vừa xem điện thoại nhất vậy bạn ơi này?"),
(347,"Chiếc Rổ Phân Loại","LUẬT: Rổ chỉ giữ đồ khi phân loại đúng ngăn, bỏ lẫn lộn rổ sẽ tự đổ hết ra sàn, việc quan trọng lẫn việc vặt sẽ rối tung không làm được gì",
 "chiếc rổ tre của Mẹ","Mẹ bỏ rau thịt trái cây lẫn vào một rổ, chiếc rổ tự đổ hết xuống sàn bếp, Nam và Linh nhặt từng món trong lúc Mẹ đứng nhìn đầy ngạc nhiên.",
 "Nam để bài tập quan trọng lẫn với trò chơi, việc nào cũng dở dang không xong","Nam phân loại việc quan trọng làm trước, việc vặt để sau theo thứ tự rõ ràng",
 "Mẹ đi chợ","chiếc rổ tre sáng lên, mỗi ngăn đầy ắp đồ tươi ngon xếp ngay ngắn đẹp mắt","phân loại đúng thứ tự thì việc khó cũng nhẹ nhàng như rổ rau gọn gàng","Việc quan trọng nào của bạn đang lẫn lộn với việc vặt vậy bạn ơi?"),
(348,"Sợi Dây Và Vạch Giới Hạn","LUẬT: Ai bước qua vạch giới hạn của người khác sợi dây sẽ quấn chặt chân, tôn trọng khoảng riêng của nhau sợi dây sẽ biến thành cầu nối thân thiết",
 "sợi dây đỏ trước cửa phòng Linh","Nam tự ý vào phòng Linh lấy đồ, sợi dây đỏ bỗng quấn chặt chân cậu ngay ngưỡng cửa, Linh và Mẹ chạy đến gỡ mãi không ra trong lo lắng tột độ.",
 "Nam tự ý đọc nhật ký và lấy đồ của em gái mà không hề xin phép trước","Nam gõ cửa xin phép và tôn trọng góc riêng của Linh mỗi ngày luôn nhé",
 "Linh và góc riêng của cô bé","sợi dây đỏ biến thành chiếc cầu nhỏ nối hai căn phòng đầy hoa thơm ngát","tôn trọng giới hạn của nhau thì khoảng cách hóa thành cầu nối thân thiết nhất","Giới hạn nào của người thân bạn cần tôn trọng hơn từ hôm nay vậy?"),
(349,"Chậu Cây Bốn Góc","LUẬT: Cây chỉ lớn khi cả bốn góc chậu đều được tưới đều, chăm một góc bỏ ba góc cây sẽ nghiêng đổ, tình bạn cũng vậy phải chăm sóc mọi phía",
 "chậu cây bốn góc sân","Linh chỉ tưới một góc chậu cây, cây bỗng nghiêng đổ về phía khô héo, đất nứt nẻ ba góc còn lại, Nam và Mẹ vội đỡ chậu cây trong ngỡ ngàng.",
 "Linh chỉ chơi với một người bạn thân, bỏ quên những người bạn khác trong lớp học","Linh quan tâm hỏi han tất cả bạn bè, ai buồn cô bé cũng đến an ủi động viên",
 "những người bạn trong lớp","chậu cây vươn thẳng xanh mướt, bốn góc nở bốn bông hoa rực rỡ sắc màu tươi","chăm sóc đều mọi phía cây mới thẳng, tình bạn cũng cần quan tâm mọi người","Góc nào trong tình bạn của bạn đang bị bỏ quên khô héo vậy bạn?"),
(350,"Bậc Thang Cuối Cùng","LUẬT: Bậc thang cuối chỉ hiện khi giúp người đi sau lên cùng, leo một mình bỏ mặc người khác bậc cuối sẽ biến mất, mãi đứng lưng chừng không tới đỉnh",
 "cầu thang tháp đồng hồ","Nam leo gần tới đỉnh tháp đồng hồ, bậc thang cuối bỗng biến mất dưới chân, Linh và Mẹ còn ở phía dưới gọi lên lo lắng nhìn cậu đứng lưng chừng.",
 "Nam chỉ nghĩ tới đích của mình, bỏ mặc bạn bè yếu hơn ở phía sau lưng cậu","Nam quay lại dìu Linh và bạn bè cùng leo lên từng bậc thang cuối cùng",
 "Linh và các bạn","bậc thang cuối hiện ra bằng ánh sáng vàng, cả nhà cùng đứng trên đỉnh tháp ngắm thị trấn","tới đỉnh cùng nhau mới trọn vẹn, bỏ mặc người sau mãi đứng lưng chừng thôi","Ai đang ở phía sau cần bạn quay lại dìu lên cùng vậy bạn ơi?"),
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
