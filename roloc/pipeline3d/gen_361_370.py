#!/usr/bin/env python3
# Convert 361-370 Roloc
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
(361,"Chiếc Hộp Đổi Ruột","LUẬT: Hộp chỉ giữ đúng món bên trong khi nói thật mình đựng gì, nói dối hộp sẽ đổi ruột thành món mình sợ nhất",
 "chiếc hộp gỗ trên bàn","Nam mở hộp quà nói dối là sách vở, bên trong bỗng đầy sâu bọ đồ chơi, Linh và Mẹ giật mình lùi lại, cả nhà nhìn chiếc hộp rung lên kỳ lạ.",
 "Nam hay nói dối những chuyện nhỏ, giấu bài kiểm tra điểm kém trong cặp sách","Nam nói thật với Mẹ về điểm kém và hứa học lại bài chưa hiểu rõ ràng",
 "Mẹ hiểu lòng Nam","chiếc hộp mở ra đầy sách vở mới và lời động viên viết tay của Mẹ hiền","nói thật hộp lòng mới nhẹ, nói dối ruột hộp đổi thành nỗi sợ lớn","Chuyện nhỏ nào bạn đang nói dối mà nên nói thật hôm nay vậy bạn?"),
(362,"Nét Vẽ Thành Bức Tường","LUẬT: Nét vẽ trên giấy sẽ thành tường thật ngăn lối đi, chỉ khi vẽ thêm cánh cửa và lời xin lỗi tường mới mở ra lối",
 "bức vẽ trên bàn học","Linh vẽ một đường thẳng dài trên giấy, bức tường gạch bỗng mọc lên giữa phòng khách, Nam và Mẹ đứng hai phía gọi nhau qua khe hở nhỏ xíu.",
 "Nam và Linh cãi nhau rồi im lặng giận dỗi, không ai chịu nói lời xin lỗi trước","Linh vẽ cánh cửa lên tranh và Nam nói lời xin lỗi em gái thật lòng mình",
 "hai anh em làm hòa","bức tường biến thành cánh cửa hoa mở ra, hai anh em ôm nhau cười vui vẻ","vẽ thêm cửa và xin lỗi mới qua được tường giận dỗi trong lòng mình","Bức tường giận dỗi nào bạn cần vẽ cửa xin lỗi hôm nay vậy bạn?"),
(363,"Miếng Bánh Không Chịu Chia","LUẬT: Bánh chỉ ngon khi chia đều cho mọi người, giữ ăn một mình bánh sẽ cứng như đá, chia sẻ bánh lại mềm thơm gấp bội phần",
 "miếng bánh ngọt của Mẹ","Nam giấu miếng bánh ăn một mình, bánh bỗng cứng như đá cắn không nổi, Linh và Mẹ nhìn cậu lắc đầu, mùi bánh thơm cũng biến mất sạch trơn luôn.",
 "Nam hay giữ đồ ngon cho riêng mình, không chia sẻ với em gái và bạn bè","Nam chia miếng bánh thành bốn phần đều nhau mời cả nhà cùng ăn vui vẻ",
 "Linh và Ông Tư","miếng bánh mềm thơm trở lại, cả nhà ăn cùng nhau ngon hơn gấp nhiều lần","chia đều bánh mới ngon, giữ một mình chỉ còn đá cứng trong miệng thôi","Món ngon nào bạn nên chia sẻ với người thân hôm nay vậy bạn ơi?"),
(364,"Những Bậc Thang Xoay Chiều","LUẬT: Bậc thang sẽ xoay ngược chiều khi leo vội chen lấn, đi chậm nhường người xuống trước thang sẽ thẳng về đúng nhà mình",
 "cầu thang chung cư cũ","Nam chạy vội lên cầu thang chen qua hàng xóm, các bậc thang bỗng xoay ngược chiều, cậu leo mãi lại xuống tầng một, Linh và Mẹ đứng dưới gọi lên.",
 "Nam chen lấn cầu thang, thang máy, lúc nào cũng muốn đi trước mọi người khác","Nam đi chậm nhường người lớn tuổi xuống trước rồi mới bước lên từng bậc",
 "bà cụ hàng xóm","cầu thang thẳng lại êm ái, Nam về tới nhà nhanh hơn cả lúc chạy vội vàng","nhường đường thang mới thẳng, chen lấn chỉ xoay vòng tại chỗ mãi thôi","Chỗ nào bạn hay chen lấn mà nên nhường nhau từ hôm nay vậy bạn?"),
(365,"Chiếc Túi Chuyển Chủ","LUẬT: Túi đồ sẽ tự chuyển sang người cần nó hơn nếu chủ nhân ích kỷ giữ khư khư, cho đi đúng lúc túi sẽ quay về đầy hơn",
 "chiếc túi vải của Linh","Linh giữ khư khư túi đồ chơi cũ không dùng, chiếc túi bỗng bay sang tay bé hàng xóm nghèo, Nam và Mẹ ngỡ ngàng nhìn túi lơ lửng giữa sân nhà.",
 "Linh giữ đồ cũ chất đầy phòng, không cho ai dù mình không còn dùng nữa","Linh tặng đồ chơi cũ cho bé hàng xóm và giữ lại món mình thật sự cần",
 "bé hàng xóm nhỏ","chiếc túi quay về đầy sách truyện mới do hàng xóm tặng lại Linh yêu quý","cho đi đúng người túi mới đầy, giữ khư khư đồ cũ chỉ nặng phòng thôi","Món đồ cũ nào của bạn đang chờ một chủ nhân mới vậy bạn ơi?"),
(366,"Cánh Cửa Đòi Vé","LUẬT: Cửa nhà sẽ đòi vé là một việc tốt đã làm hôm nay, chưa giúp ai cửa không mở, giúp người khác cửa tự mở đón về",
 "cánh cửa nhà số mười ba","Nam về nhà cửa bỗng hiện khe vé lạ, màn hình ghi chưa có việc tốt hôm nay, Linh và Mẹ đứng trong nhà nhìn cậu qua ô kính nhỏ đầy lo lắng.",
 "Nam cả ngày chỉ chơi game, không giúp Mẹ việc nhà hay giúp bạn bè xung quanh","Nam giúp bà cụ xách đồ qua đường và quét sân giúp Mẹ thật sạch sẽ",
 "bà cụ qua đường","khe vé sáng xanh, cánh cửa tự mở ra, Mẹ ôm Nam khen con ngoan hôm nay","vé về nhà là việc tốt mỗi ngày, chưa giúp ai cửa lòng cũng đóng","Việc tốt nhỏ nào bạn sẽ làm hôm nay để mở cửa nhà vậy bạn?"),
(367,"Khu Vườn Biết Gập Lá","LUẬT: Lá cây sẽ gập lại che giấu điều xấu trong vườn, chăm sóc tử tế nói lời hay lá sẽ mở ra khoe hoa đẹp nhất vườn",
 "khu vườn sau nhà Ông Tư","Linh vào vườn thấy lá cây gập chặt che kín mọi thứ, hoa cũng úp xuống không nở, Nam và Mẹ tưới nước mãi lá vẫn không chịu mở ra chút nào.",
 "Nam hay nói lời cáu gắt với em gái, làm không khí nhà nặng nề khó chịu","Nam nói lời nhẹ nhàng cảm ơn Linh và chăm tưới từng gốc cây trong vườn",
 "khu vườn của Ông Tư","lá cây mở ra khoe những bông hoa rực rỡ nhất, hương thơm lan khắp sân nhà","lời hay chăm sóc lá mới mở hoa, cáu gắt chỉ gập chặt lòng người thôi","Lời hay nào bạn nên nói với người thân hôm nay vậy bạn ơi này?"),
(368,"Nút Thắt Càng Kéo Càng Chặt","LUẬT: Nút thắt dây sẽ càng kéo càng chặt khi nóng giận, bình tĩnh gỡ từng vòng chậm rãi nút sẽ tự lỏng ra dễ dàng",
 "sợi dây thừng buộc thuyền","Nam giận dữ kéo mạnh nút thắt dây thuyền, nút càng siết chặt cứng như đá, Linh và Mẹ khuyên cậu dừng lại hít thở sâu bình tĩnh gỡ từng vòng nhỏ.",
 "Nam gặp chuyện khó là nóng giận bỏ cuộc, càng cố càng rối tung mọi thứ lên","Nam bình tĩnh chia việc khó thành từng bước nhỏ gỡ dần mỗi ngày một ít",
 "chính Nam học toán","nút thắt tự lỏng ra, sợi dây mềm mại thẳng thớm trong tay Nam nhẹ nhàng","bình tĩnh gỡ từng vòng nút mới lỏng, nóng giận kéo chỉ chặt thêm thôi","Nút thắt nào trong đời bạn cần bình tĩnh gỡ chậm lại vậy bạn ơi?"),
(369,"Chiếc Ghế Không Chịu Đứng Yên","LUẬT: Ghế sẽ chạy trốn người ngồi ì lười vận động, đứng dậy đi bộ giúp việc nhà ghế sẽ ngoan ngoãn đứng yên chờ chủ",
 "chiếc ghế gỗ phòng khách","Nam ngồi ì xem điện thoại cả buổi, chiếc ghế bỗng tự chạy vòng quanh phòng trốn cậu, Linh và Mẹ cười nghiêng ngả nhìn Nam đuổi theo ghế khắp nhà mình.",
 "Nam lười vận động, ngồi một chỗ chơi game, Mẹ gọi giúp việc cũng giả vờ không nghe","Nam đứng dậy đi bộ, quét nhà, tưới cây và tập thể dục cùng Linh mỗi sáng",
 "sức khỏe của Nam","chiếc ghế đứng yên ngoan ngoãn, Nam ngồi xuống nghỉ ngơi sau buổi vận động vui vẻ","vận động giúp việc ghế mới yên, ngồi ì lười biếng ghế cũng bỏ chạy mất","Hôm nay bạn sẽ đứng dậy vận động giúp việc gì vậy bạn ơi này nhé?"),
(370,"Những Viên Đá Xếp Thành Lời Nhắn","LUẬT: Đá ven đường sẽ xếp thành lời nhắn cho người biết dừng lại lắng nghe, vội vã bỏ qua đá chỉ là đá thường bên đường",
 "những viên đá ven đường làng","Linh dừng lại bên đường làng, những viên đá bỗng tự xếp thành chữ cảm ơn, Nam và Mẹ cúi xuống đọc lời nhắn kỳ lạ giữa nắng chiều vàng ấm áp vô cùng.",
 "Nam lúc nào cũng vội vã, không lắng nghe Mẹ và Linh nói hết câu chuyện của họ","Nam dừng lại lắng nghe trọn vẹn lời Mẹ dặn và cảm ơn mọi người xung quanh",
 "Mẹ và Linh được lắng nghe","đá xếp thành hình trái tim lớn, cả nhà nắm tay nhau đi về trong hoàng hôn","dừng lại lắng nghe đá cũng nhắn lời hay, vội vã bỏ qua mất điều quý","Lời nhắn nào bạn đang bỏ qua vì quá vội vã vậy bạn ơi này?"),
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
