#!/usr/bin/env python3
# Convert 411-420 Roloc (titles from ChatGPT batch)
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
(411,"Trọng Lực Của Âm Thanh","LUẬT: Âm thanh càng nặng khi lời nói càng làm tổn thương người nghe",
 "tiếng hét vang trong phòng khách","Nam hét lớn giận dữ, tiếng hét bỗng rơi xuống sàn làm nứt gạch, Linh và Mẹ bịt tai lùi lại, cả nhà sững sờ nhìn âm thanh nặng như đá tảng luôn rồi.",
 "Nam nói lời nặng nề lúc giận, không nghĩ lời mình làm em gái và Mẹ đau lòng",
 "Nam hạ giọng nói nhẹ nhàng tôn trọng, giận cũng chọn lời không làm tổn thương ai",
 "Linh đang buồn vì lời anh nói","tiếng cười nhẹ bay lên thành bong bóng sáng, cả nhà nhẹ nhõm cười vang ấm áp vô cùng",
 "lời nói nặng làm đau người nghe, lời nhẹ nhàng nâng đỡ trái tim mọi người quanh mình","Lời nói nặng nào bạn muốn rút lại ngay hôm nay vậy bạn ơi này?"),
(412,"Thành Phố Của Những Cái Bóng Phát Sáng","LUẬT: Bóng ai phát sáng khi người ấy làm việc tốt lặng lẽ",
 "những cái bóng sáng trên phố đêm","Đêm xuống phố Mười Ba, bóng của Linh bỗng phát sáng vàng rực sau lưng, Nam và Mẹ ngạc nhiên nhìn theo, bóng Nam lại tối đen lặng lẽ đứng yên một chỗ.",
 "Nam làm việc tốt chỉ để được khen, không ai thấy là cậu bỏ luôn không làm nữa",
 "Nam lặng lẽ giúp người khác không cần ai biết, việc tốt tự nó đã đủ ý nghĩa rồi",
 "bà cụ qua đường buổi tối","bóng Nam sáng rực như đèn lồng, cả phố bừng sáng ấm áp, ai cũng mỉm cười theo cậu",
 "việc tốt lặng lẽ mới làm bóng mình phát sáng thật sự trong đêm tối quanh mình","Việc tốt lặng lẽ nào bạn muốn làm ngay hôm nay vậy bạn ơi?"),
(413,"Những Nút Thắt Không Thể Giữ","LUẬT: Nút thắt giữ điều giấu kín càng kéo càng chặt thêm mãi",
 "sợi dây thắt nút trên bàn học","Linh thắt nút dây giữ bí mật, nút thắt bỗng siết chặt không gỡ nổi, Nam và Mẹ kéo phụ càng kéo càng chặt, sợi dây rung lên như đang giận dữ luôn rồi đấy.",
 "Linh giấu kín chuyện buồn một mình, càng giấu càng nặng lòng không dám chia sẻ cùng ai",
 "Linh mở lòng chia sẻ với Mẹ và anh, điều giấu kín nói ra nút thắt tự lỏng dần",
 "chính trái tim nặng nề của Linh","nút thắt tự mở thành hình bông hoa, Linh nhẹ nhõm ôm Mẹ khóc cười hạnh phúc vô cùng",
 "điều giấu kín càng giữ càng thắt chặt lòng mình, chia sẻ ra mới gỡ được nút","Điều gì bạn đang thắt chặt trong lòng chưa dám chia sẻ vậy bạn?"),
(414,"Những Vật Thể Đổi Chỗ","LUẬT: Đồ vật đổi chỗ khi chủ nhân không trân trọng vị trí của nó",
 "đồ vật trong phòng khách buổi sáng","Sáng dậy đồ đạc trong nhà đổi chỗ hết, ghế lên bàn, dép trên tủ, Nam và Linh chạy vòng quanh tìm đồ, Mẹ đứng giữa phòng ngạc nhiên không hiểu chuyện gì xảy ra.",
 "Nam quăng đồ đạc lung tung không cất đúng chỗ, sáng nào cũng cuống cuồng tìm đồ đi học",
 "Nam cất mọi thứ đúng vị trí của nó, dùng xong trả về chỗ cũ gọn gàng ngăn nắp",
 "Mẹ đỡ phải dọn dẹp mỗi ngày","đồ vật tự bay về đúng chỗ, căn nhà gọn gàng sáng sủa, cả nhà reo lên vui mừng luôn",
 "trân trọng vị trí của đồ vật cũng là trân trọng công sức người dọn dẹp trong nhà","Đồ vật nào trong phòng bạn hay bị quăng lung tung nhất vậy bạn?"),
(415,"Cuốn Sổ Xếp Lại Thế Giới","LUẬT: Viết điều ước vào sổ, thế giới xếp lại theo điều viết",
 "cuốn sổ cũ trong thư viện thị trấn","Nam viết ước nhà mình giàu nhất phố, cuốn sổ phát sáng, sáng hôm sau nhà thành biệt thự nhưng hàng xóm biến mất hết, Linh và Mẹ hoảng hốt nhìn con phố trống vắng lạnh lẽo.",
 "Nam chỉ ước điều tốt cho riêng mình, không nghĩ đến hậu quả cho mọi người xung quanh",
 "Nam viết điều ước tốt cho cả thị trấn, mọi người cùng vui mới là hạnh phúc thật",
 "cả thị trấn Mười Ba yên bình","cuốn sổ xếp lại phố phường ấm áp, nhà nào cũng sáng đèn, tiếng cười vang khắp nơi luôn",
 "điều ước chỉ cho mình làm thế giới trống vắng, ước cho mọi người mới đủ đầy","Nếu viết một điều ước vào cuốn sổ, bạn sẽ ước gì vậy bạn?"),
(416,"Khu Vườn Chỉ Hướng Về Cái Lạnh","LUẬT: Hoa vườn quay về phía người lạnh lùng nhất trong thị trấn",
 "khu vườn hoa sau nhà Ông Tư","Hoa trong vườn bỗng quay hết về phía Nam, cậu lạnh lùng với bạn bè cả tuần nay, Linh và Mẹ nhìn những bông hoa nghiêng theo cậu mà lo lắng vô cùng luôn rồi.",
 "Nam lạnh lùng xa cách mọi người, bạn buồn cũng mặc kệ, em gái khóc cũng không hỏi han",
 "Nam mở lòng quan tâm mọi người quanh mình, hỏi han bạn bè và ôm em gái thật ấm",
 "người bạn đang bị xa lánh","hoa quay về phía mặt trời nở rực rỡ, khu vườn ấm áp hương thơm lan khắp thị trấn nhỏ",
 "sự lạnh lùng làm hoa cũng phải quay đi, ấm áp mới giữ được người bên cạnh mình","Ai đang chờ một lời hỏi han ấm áp từ bạn vậy bạn ơi này?"),
(417,"Con Đường Càng Đo Càng Xa","LUẬT: Đường càng đo càng xa khi người đi chỉ nghĩ đến đích",
 "con đường đất ra khỏi thị trấn","Nam đo đường về nhà bà, thước càng kéo đường càng dài thêm, Linh và Mẹ đi mãi không tới nơi, con đường trước mặt cứ xa dần như không có điểm cuối luôn.",
 "Nam chỉ chăm chăm đến đích nhanh nhất, bỏ qua mọi điều đẹp đẽ dọc đường đi của mình",
 "Nam tận hưởng từng bước đi, ngắm cảnh trò chuyện cùng gia đình trên suốt chặng đường dài",
 "chính hành trình của cả gia đình","con đường ngắn lại ấm áp, nhà bà hiện ra gần ngay trước mắt, cả nhà reo lên vui mừng",
 "chỉ nghĩ đến đích làm đường xa thêm, tận hưởng hành trình mới thấy đường ngắn lại","Hành trình nào bạn đang vội vàng bỏ qua điều đẹp vậy bạn ơi?"),
(418,"Bản Nhạc Dưới Mỗi Bước Chân","LUẬT: Mỗi bước chân phát nhạc theo tâm trạng người đang bước đi",
 "bước chân trên phố đá buổi chiều","Nam bước đi giận dữ, dưới chân vang tiếng trống dồn dập chói tai, Linh bước nhẹ nhàng nghe tiếng đàn dịu êm, Mẹ và cả phố quay lại nhìn hai anh em ngạc nhiên.",
 "Nam mang cơn giận đi khắp nơi, bước đến đâu không khí nặng nề đến đó làm mọi người sợ",
 "Nam hít thở sâu bình tĩnh lại trước khi bước tiếp, tâm trạng nhẹ nhàng nhạc cũng dịu êm",
 "mọi người xung quanh Nam mỗi ngày","bước chân cả nhà hòa thành bản nhạc vui, phố đá ngân vang tiếng cười ấm áp rộn ràng",
 "tâm trạng mình đi đến đâu cũng để lại âm thanh, bình tĩnh mới có nhạc hay","Bước chân của bạn hôm nay đang phát bản nhạc gì vậy bạn ơi?"),
(419,"Bữa Ăn Không Bao Giờ Nguội","LUẬT: Bữa ăn không nguội khi cả nhà cùng ngồi ăn với nhau",
 "bữa cơm tối trên bàn ăn gia đình","Mẹ nấu cơm xong, Nam và Linh mải chơi không về ăn, cơm nguội lạnh nhanh bất thường, Mẹ ngồi một mình nhìn mâm cơm buồn bã, Ông Tư gõ cửa bước vào nhà nhẹ nhàng.",
 "Hai anh em mải chơi quên giờ cơm, để Mẹ chờ một mình bên mâm cơm nguội lạnh dần",
 "Cả nhà hẹn giờ ăn cơm cùng nhau, gác điện thoại kể chuyện ngày hôm nay cho nhau nghe",
 "Mẹ và bữa cơm gia đình ấm áp","mâm cơm bốc khói thơm phức mãi không nguội, cả nhà quây quần cười nói ấm áp vô cùng luôn",
 "bữa ăn ngon nhất là bữa ăn có đủ người thân ngồi cùng nhau mỗi ngày bạn ạ","Bữa cơm nào gần nhất cả nhà bạn ngồi ăn cùng nhau vậy bạn?"),
(420,"Cây Cầu Biết Đếm Âm Tiết","LUẬT: Cầu đếm âm tiết lời hứa, hứa càng nhiều cầu càng dài",
 "cây cầu gỗ qua con suối nhỏ","Nam hứa giúp Linh qua cầu, cây cầu bỗng dài thêm mỗi lời hứa cậu nói, Linh và Mẹ đứng bờ bên kia chờ mãi, cầu cứ dài ra không thấy điểm cuối đâu nữa.",
 "Nam hứa thật nhiều nhưng làm chẳng bao nhiêu, lời hứa của cậu dần không ai tin nữa rồi",
 "Nam hứa ít thôi nhưng làm đến nơi đến chốn, lời nói đi đôi với việc làm cụ thể",
 "niềm tin của Linh dành cho anh","cây cầu ngắn lại vững chắc, hai anh em qua cầu an toàn ôm nhau cười hạnh phúc vô cùng",
 "hứa nhiều mà không làm chỉ làm cầu dài thêm, làm thật mới qua được bờ bên kia","Lời hứa nào bạn đã hứa nhiều mà chưa làm vậy bạn ơi này?"),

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
