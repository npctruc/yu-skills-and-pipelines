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
(431,"Hoa Biến Mất Khỏi Khu Vườn","LUẬT: Hoa trong vườn Roloc biến mất khi ai đó hái hoa chỉ để khoe, ai chăm hoa cho người khác ngắm, hoa sẽ nở rực rỡ gấp đôi vào sáng hôm sau",
 "khu vườn hoa sau nhà","Nam hái hết hoa đẹp trong vườn đem khoe bạn, sáng hôm sau khu vườn trống trơn không còn một bông, Linh và Mẹ đứng nhìn đất trống buồn bã vô cùng luôn rồi.",
 "Nam hái hoa đẹp chỉ để khoe khoang, không nghĩ đến người khác cũng muốn ngắm hoa vườn","Nam chăm tưới hoa mỗi sáng và để hoa nở cho cả xóm cùng ngắm chung vui vẻ",
 "bà cụ hàng xóm yêu hoa","khu vườn nở hoa rực rỡ gấp đôi đủ màu sắc, ong bướm bay về rộn ràng khắp sân nhà","đẹp giữ riêng sẽ biến mất, đẹp chia sẻ cho mọi người mới nở rộ mãi thôi bạn","Bạn hay giữ riêng điều đẹp nào không chia sẻ vậy bạn ơi này?"),
(432,"Ai Giữ Chiếc Chìa Khóa Cuối Cùng","LUẬT: Chìa khóa cuối cùng của thị trấn chỉ mở cửa cho người giữ nó vì người khác, giữ vì tham lam chìa khóa sẽ nặng dần đến không nhấc nổi nữa luôn",
 "chiếc chìa khóa vàng cuối cùng","Nam nhặt được chìa khóa vàng cuối cùng của thị trấn, cậu giấu đi không cho ai biết, chìa khóa bỗng nặng dần, Linh và Mẹ nhìn cậu kéo lê nó đầy mệt mỏi.",
 "Nam giữ chìa khóa quý chỉ cho riêng mình, nghĩ có nó sẽ mở được mọi kho báu","Nam dùng chìa khóa mở cửa giúp hàng xóm bị kẹt, không giữ lợi riêng cho mình nữa",
 "gia đình hàng xóm bị kẹt cửa","chìa khóa nhẹ bẫng phát sáng vàng, mở ra cánh cửa kho chứa đồ cứu trợ cho cả xóm","giữ điều quý vì người khác mới nhẹ, giữ vì tham lam càng ngày càng nặng thêm","Điều quý nào bạn đang giữ riêng không chia sẻ vậy bạn ơi này?"),
(433,"Chuông Im Lặng","LUẬT: Chuông tháp Roloc im lặng khi cả thị trấn nói lời vô tâm, chỉ khi ai đó nói lời cảm ơn thật lòng, chuông mới ngân vang trở lại dịu dàng ấm áp",
 "chiếc chuông tháp đồng hồ im lặng","Chuông tháp bỗng im lặng cả ngày không ngân một tiếng, thị trấn yên ắng lạ thường, Nam Linh và Mẹ nhìn lên tháp đồng hồ lo lắng không hiểu chuyện gì xảy ra luôn.",
 "Cả nhà nhận giúp đỡ mà quên cảm ơn, coi lòng tốt của người khác là điều hiển nhiên","Nam nói lời cảm ơn thật lòng với mọi người đã giúp mình, dù là việc nhỏ nhất",
 "người quét đường thầm lặng","tiếng chuông ngân vang dịu dàng khắp thị trấn, ai nghe cũng mỉm cười ấm áp hạnh phúc vô cùng","lời cảm ơn thật lòng làm chuông ngân, vô tâm làm cả thị trấn im lặng lạnh lẽo","Ai bạn quên nói lời cảm ơn bấy lâu nay vậy bạn ơi này hả?"),
(434,"Dòng Sông Chảy Ngược","LUẬT: Dòng sông Roloc chảy ngược khi ai đó cố níu kéo quá khứ không buông, học cách buông điều đã qua, sông sẽ chảy xuôi êm đềm trở lại như cũ ngay",
 "dòng sông nhỏ cuối thị trấn","Dòng sông cuối thị trấn bỗng chảy ngược lên núi kỳ lạ, thuyền giấy của Linh trôi ngược dòng, Nam và Mẹ đứng bờ sông nhìn nước chảy ngược đầy ngỡ ngàng khó hiểu.",
 "Nam níu kéo mãi chuyện buồn đã qua, ngày nào cũng nghĩ lại không chịu buông bỏ xuống","Nam học cách buông điều đã qua, giữ bài học và sống trọn vẹn cho hôm nay này",
 "chính lòng nhẹ nhõm của Nam","dòng sông chảy xuôi êm đềm trở lại, thuyền giấy trôi xuôi mang theo điều ước của Linh đi xa","níu kéo quá khứ làm sông chảy ngược, buông bỏ mới trôi xuôi về phía trước được thôi","Điều đã qua nào bạn còn níu kéo mãi vậy bạn ơi này hả?"),
(435,"Bóng Không Theo Người","LUẬT: Bóng Roloc không theo người sống giả tạo hai mặt, ai sống thật với chính mình bóng sẽ quay về, sống giả dối bóng sẽ bỏ đi không quay lại nữa đâu",
 "cái bóng của Nam trên sân","Nam ra sân nắng mà không thấy bóng của mình đâu cả, cậu hoảng hốt nhảy lên tìm bóng, Linh và Mẹ nhìn sân trống không bóng đầy lo lắng ngạc nhiên luôn rồi.",
 "Nam sống hai mặt, trước mặt bạn thì tốt sau lưng lại nói xấu bạn bè mình hoài","Nam sống thật lòng với mọi người, nghĩ sao nói vậy tử tế không giả tạo nữa đâu",
 "bạn thân bị nói xấu sau lưng","cái bóng quay về dưới chân Nam vững vàng, cậu mỉm cười nhẹ nhõm dưới nắng chiều ấm áp","sống giả tạo bóng cũng bỏ đi, sống thật lòng mới là chính mình trọn vẹn nhất thôi","Lúc nào bạn thấy mình sống chưa thật lòng vậy bạn ơi này hả?"),
(436,"Lời Hứa Không Tên","LUẬT: Lời hứa không ghi tên người hứa sẽ tự tìm đến người nói ra nó, hứa mà không giữ lời hứa sẽ nặng dần trên vai đến khi thực hiện xong mới nhẹ",
 "tờ giấy lời hứa không tên","Một tờ giấy lời hứa không tên bay vào nhà, Nam đọc xong vai bỗng nặng trĩu, Linh và Mẹ đỡ cậu ngồi xuống, tờ giấy phát sáng kỳ lạ trên bàn gỗ cũ kỹ.",
 "Nam hứa nhiều điều với bạn bè rồi quên sạch, coi lời hứa như gió thoảng qua tai","Nam ghi lại từng lời hứa và thực hiện hết, hứa ít thôi nhưng giữ lời thật chắc",
 "bạn bè chờ lời hứa của Nam","vai Nam nhẹ bẫng, tờ giấy hóa thành cánh bướm vàng bay ra cửa sổ rực rỡ nắng mai","lời hứa không tên vẫn tìm đúng người, hứa là phải giữ dù không ai nhắc mình","Lời hứa nào bạn đã hứa mà chưa thực hiện vậy bạn ơi này?"),
(437,"Cầu Thang Đếm Bước","LUẬT: Cầu thang Roloc đếm từng bước chân tử tế của người leo, bước vội vàng xô đẩy bậc thang biến mất, bước chậm rãi nhường nhau bậc thang hiện thêm sáng rực rỡ",
 "cầu thang đá lên tháp đồng hồ","Nam xô đẩy leo cầu thang tháp, bậc thang dưới chân bỗng biến mất, cậu chới với suýt ngã, Linh và Mẹ kéo cậu lại kịp lúc tim đập thình thịch luôn rồi đấy.",
 "Nam chen lấn xô đẩy mọi nơi, chỉ muốn mình đến trước không nhường ai bao giờ cả","Nam bước chậm rãi nhường người già trẻ nhỏ, đi đến nơi vẫn kịp mà ai cũng vui",
 "bà cụ leo thang chậm chạp","bậc thang hiện thêm sáng rực rỡ dẫn cả nhà lên đỉnh tháp ngắm thị trấn đẹp tuyệt vời","bước tử tế bậc thang hiện thêm, xô đẩy vội vàng chỉ làm đường biến mất thôi bạn","Bạn hay chen lấn vội vàng ở đâu nhất vậy bạn ơi này hả?"),
(438,"Trái Cây Đổi Màu","LUẬT: Trái cây Roloc đổi màu theo tâm trạng người cầm, giận dữ trái đen sạm đắng ngắt, vui vẻ tử tế trái chín đỏ ngọt lịm thơm ngon vô cùng luôn rồi đấy",
 "giỏ trái cây trong chợ sáng","Linh cầm quả táo đang giận anh, quả táo bỗng đen sạm đắng ngắt kỳ lạ, Nam và Mẹ nhìn giỏ trái cây đổi màu theo cảm xúc đầy ngạc nhiên khó hiểu vô cùng luôn.",
 "Cả nhà mang giận dữ vào bữa ăn, nói lời nặng nhẹ làm bữa cơm mất ngon hẳn luôn","Cả nhà bình tĩnh lại, nói lời tử tế với nhau trước khi ngồi vào bữa cơm chung",
 "bữa cơm gia đình ấm áp","giỏ trái cây chín đỏ ngọt lịm thơm ngon, cả nhà ăn trái cây cười nói vui vẻ hạnh phúc","giận dữ làm trái đắng đen sạm, tử tế vui vẻ làm mọi thứ ngọt lành trở lại thôi","Cảm xúc nào hay làm bữa ăn nhà bạn mất ngon vậy bạn ơi?"),
(439,"Gương Không Phản Chiếu","LUẬT: Gương Roloc không phản chiếu người chỉ nhìn thấy lỗi của người khác, học nhìn lại lỗi của mình trước, gương sẽ sáng rõ phản chiếu nụ cười thật đẹp nhất",
 "tấm gương lớn cuối hành lang","Nam soi gương mà gương trống trơn không phản chiếu gì cả, cậu vẫy tay mãi vẫn không thấy mình, Linh và Mẹ đứng sau nhìn tấm gương kỳ lạ đầy lo lắng luôn.",
 "Nam chỉ nhìn thấy lỗi của bạn bè, lỗi của mình thì không bao giờ chịu nhận sai","Nam nhìn lại lỗi của mình trước và sửa, không đổ lỗi cho người khác nữa đâu nhé",
 "bạn bè bị Nam đổ lỗi oan","tấm gương sáng rõ phản chiếu nụ cười thật của Nam rực rỡ như nắng sớm mai ấm áp","chỉ thấy lỗi người khác gương sẽ trống, nhìn lại mình gương mới sáng rõ được thôi","Lỗi nào của mình bạn khó nhận nhất vậy bạn ơi này hả bạn?"),
(440,"Thành Phố Giữ Lời Hứa","LUẬT: Thành phố Roloc giữ mọi lời hứa của cư dân trong tháp đồng hồ, ai giữ lời hứa thành phố sáng thêm một ngọn đèn, thất hứa một ngọn đèn sẽ tắt tối om",
 "tháp đồng hồ giữ lời hứa","Một ngọn đèn trên tháp đồng hồ bỗng tắt tối om giữa đêm, Nam nhớ ra lời hứa mình vừa thất hứa, Linh và Mẹ nhìn tháp tối dần đầy lo lắng bất an luôn.",
 "Nam thất hứa với em gái chuyện nhỏ, nghĩ chuyện nhỏ không ai để ý làm gì đâu mà","Nam giữ lời hứa dù là chuyện nhỏ nhất, hứa với ai cũng thực hiện đến cùng luôn",
 "Linh và lòng tin của em gái","tháp đồng hồ sáng thêm ngọn đèn vàng rực rỡ, cả thị trấn lung linh hạnh phúc ấm áp vô cùng","giữ lời hứa thành phố sáng đèn, thất hứa dù nhỏ cũng làm một góc tối đi thôi","Lời hứa nhỏ nào bạn sẽ giữ ngay hôm nay vậy bạn ơi này?"),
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
