#!/usr/bin/env python3
# Convert 331-340 Roloc (10 new rules, self-created)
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
(331,"Chiếc Thang Chỉ Đếm Bước Tử Tế","LUẬT: Thang chỉ ngắn lại khi bước lên bằng việc tử tế, bước vội vàng ích kỷ thang sẽ dài ra vô tận không bao giờ tới nơi",
 "chiếc thang gỗ sau nhà","Nam bước lên thang hái xoài, thang bỗng dài ra gấp đôi, bậc thang chạy xa mãi không tới tán cây, Linh và Mẹ ngước nhìn sững sờ.",
 "Nam chen lấn bạn ở cầu thang trường, vội vàng ích kỷ chỉ nghĩ cho mình","Nam nhường đường và dìu bà cụ lên từng bậc thang chậm rãi",
 "bà cụ hàng xóm","quả xoài chín vàng thơm ngọt nhất vườn","bước tử tế đưa người ta tới nơi nhanh hơn bước vội vàng ích kỷ","Bạn sẽ làm việc tử tế nào để bước thang của mình ngắn lại hôm nay?"),
(332,"Giếng Nước Trả Lời Thật Lòng","LUẬT: Giếng chỉ vọng lại rõ ràng khi nói thật lòng, nói dối tiếng vọng sẽ méo mó và làm nước giếng đục ngầu không soi được mặt mình",
 "giếng nước cuối xóm","Linh cúi xuống giếng gọi tên mình, tiếng vọng méo mó lạ lùng vang lên, mặt nước đục ngầu, Nam và Mẹ lùi lại hoảng hốt nhìn nhau không nói nên lời.",
 "Linh nói dối Mẹ là đã làm xong bài tập trong khi chưa hề mở sách vở ra học","Linh thú thật với Mẹ và ngồi học bài chăm chỉ suốt buổi tối hôm ấy",
 "chính Linh","mặt nước trong veo soi rõ nụ cười của cả nhà","nói thật lòng làm mọi thứ trong trẻo rõ ràng như nước giếng mùa thu","Điều thật lòng nào bạn chưa dám nói ra với người thân của mình vậy?"),
(333,"Chiếc Dù Che Người Khác Trước","LUẬT: Dù chỉ nở to khi che cho người khác trước, che cho mình trước dù sẽ co lại nhỏ xíu, ướt hết cả người cầm dù ích kỷ ấy",
 "chiếc dù đỏ của Mẹ","Mưa bất ngờ đổ xuống chợ, Nam mở dù che cho mình trước, dù co lại nhỏ xíu như lá sen, Linh và Mẹ đứng cạnh ướt sũng nhìn cậu sững sờ.",
 "Nam giành chiếc dù lớn nhất chỉ che cho riêng mình giữa cơn mưa rào bất chợt","Nam che dù cho Linh và bà bán rau trước, mình đứng ngoài rìa mưa ướt vai áo",
 "bà bán rau ở chợ","chiếc dù nở to như tán cây che được cả năm người","che cho người khác trước thì mình cũng được che chở ấm áp hơn nhiều","Lần tới trời mưa bạn sẽ che dù cho ai trước tiên vậy bạn ơi?"),
(334,"Bức Tường Nở Hoa Khi Cảm Ơn","LUẬT: Tường nhà nở hoa khi nghe lời cảm ơn thật lòng, nghe lời phàn nàn trách móc tường sẽ nứt ra lạnh lẽo, nhà mất hết hơi ấm yêu thương",
 "bức tường phòng khách","Nam phàn nàn cơm tối không ngon, bức tường phòng khách bỗng nứt một vệt dài lạnh lẽo, Linh và Mẹ giật mình nhìn vết nứt lan dần trên tường trắng.",
 "Nam chê bai mọi thứ trong nhà, từ bữa cơm đến căn phòng nhỏ của mình","Nam cảm ơn Mẹ nấu cơm ngon và cảm ơn Linh đã dọn phòng giúp anh trai",
 "Mẹ và Linh","những bông hoa nhỏ nở rực rỡ khắp bức tường phòng khách ấm áp","lời cảm ơn làm ngôi nhà nở hoa, lời phàn nàn làm nhà lạnh lẽo nứt nẻ","Hôm nay bạn sẽ cảm ơn ai trong nhà mình đầu tiên vậy bạn ơi?"),
(335,"Chiếc Balo Chứa Điều Chưa Nói","LUẬT: Balo nặng thêm theo mỗi điều chưa dám nói, nói ra thật lòng balo sẽ nhẹ bẫng, giấu mãi balo nặng đến mức không nhấc nổi lên vai nữa",
 "chiếc balo đi học của Nam","Nam nhấc balo đi học, balo nặng như chứa đầy đá tảng, cậu ngã ngồi xuống sân, Linh và Mẹ chạy đến đỡ mà không hiểu chuyện gì đang xảy ra vậy.",
 "Nam giấu chuyện điểm kém và chuyện cãi nhau với bạn thân trong lòng nhiều ngày","Nam kể hết với Mẹ và làm hòa với bạn thân ngay buổi chiều hôm ấy",
 "bạn thân của Nam","chiếc balo nhẹ bẫng bay phấp phới như chiếc lá trên vai cậu","điều chưa nói càng giấu càng nặng, nói ra rồi lòng nhẹ nhõm biết bao nhiêu","Điều chưa nói nào đang làm balo của bạn nặng thêm mỗi ngày vậy?"),
(336,"Con Đường Chỉ Hiện Khi Đi Chậm","LUẬT: Đường tắt chỉ hiện ra khi đi chậm và ngắm nhìn xung quanh, chạy vội vàng đường sẽ biến mất, càng chạy càng lạc xa khỏi nhà mình hơn nữa",
 "con đường tắt qua rừng","Nam chạy vội qua rừng cho kịp giờ học, con đường tắt bỗng biến mất sau lưng, cây cối khép lại, Linh và Mẹ gọi mãi không thấy cậu đâu nữa rồi.",
 "Nam lúc nào cũng chạy vội, không nhìn đường, không chào hỏi ai trên phố","Nam đi chậm lại, ngắm hoa ven đường và chào hỏi mọi người xung quanh mình",
 "một chú chó lạc đường","con đường tắt hiện ra sáng rõ dẫn thẳng về nhà nhanh hơn bao giờ hết","đi chậm lại mới thấy đường, vội vàng chỉ làm mình lạc lối xa hơn thôi","Bạn có đang chạy vội quá mà bỏ lỡ điều đẹp đẽ nào ven đường không?"),
(337,"Đồng Hồ Cát Đổi Buồn Thành Bài Học","LUẬT: Đồng hồ cát lật ngược sẽ đổi nỗi buồn thành bài học quý giá, ai chỉ than khóc không chịu lật, cát buồn sẽ đầy mãi không bao giờ vơi đi được",
 "chiếc đồng hồ cát của Ông Tư","Linh khóc vì thua cuộc thi vẽ, chiếc đồng hồ cát trên bàn tự chảy ngược lên trên, cát đen đầy một nửa, Nam và Mẹ nhìn đồng hồ mà sững sờ không hiểu.",
 "Linh chỉ than khóc trách mình vẽ xấu, không chịu xem lại bài thi của mình","Linh lật đồng hồ cát và ghi lại ba điều học được từ cuộc thi vẽ ấy",
 "chính Linh","hạt cát đen biến thành cát vàng lấp lánh trong chiếc đồng hồ nhỏ xinh","nỗi buồn lật ngược lại thành bài học sẽ hóa thành vàng quý giá nhất đời","Nỗi buồn nào của bạn có thể lật thành bài học quý giá vậy bạn ơi?"),
(338,"Khu Chợ Bán Lời Động Viên","LUẬT: Chợ chỉ bán lời động viên đổi bằng việc tốt, ai muốn mua lời hay mà không làm việc tốt, sạp hàng sẽ đóng cửa không bán cho người ấy nữa",
 "sạp hàng kỳ lạ ở chợ","Sạp hàng mới ở chợ chỉ treo bảng bán lời động viên, Nam đưa tiền mua mà chủ sạp lắc đầu, Linh và Mẹ tò mò đứng xem chuyện lạ lùng này.",
 "Nam muốn nghe lời khen ngợi mà chẳng giúp đỡ ai việc gì trong xóm cả","Nam phụ chủ sạp dọn hàng và giúp bà cụ xách giỏ đi chợ về nhà",
 "bà cụ đi chợ","một câu động viên ấm áp làm Nam vui suốt cả tuần lễ dài sau đó","lời động viên quý nhất phải đổi bằng việc tốt thật lòng của mình thôi","Bạn sẽ làm việc tốt nào để đổi lấy lời động viên hôm nay vậy?"),
(339,"Cánh Diều Mang Điều Ước Lên Trời","LUẬT: Diều chỉ bay cao khi điều ước viết kèm việc tốt sẽ làm, ước suông không làm gì diều sẽ rơi xuống đất, ước mơ mãi nằm dưới mặt đất lạnh lẽo",
 "cánh diều giấy của Linh","Linh thả diều viết điều ước học giỏi, diều rơi thẳng xuống đất không bay nổi, Nam và Mẹ nhìn cánh diều nằm im trên cỏ mà thương cô bé vô cùng.",
 "Linh chỉ ước học giỏi mà không chịu ôn bài, ước có bạn tốt mà không giúp ai","Linh viết kèm lời hứa học bài mỗi tối và giúp bạn cùng lớp học nhóm",
 "bạn cùng lớp của Linh","cánh diều bay cao vút lên trời xanh mang theo điều ước lấp lánh nắng vàng","điều ước kèm hành động mới bay cao được như cánh diều gặp gió lớn vậy","Điều ước của bạn kèm việc tốt nào bạn sẽ làm ngay hôm nay vậy?"),
(340,"Chiếc Cầu Nối Hai Lời Xin Lỗi","LUẬT: Cầu qua suối chỉ hiện khi hai bên cùng xin lỗi nhau, một bên cứng đầu cầu sẽ gãy đôi, hai bờ mãi xa nhau không qua lại được nữa đâu",
 "chiếc cầu gỗ qua suối","Nam và Linh cãi nhau bên bờ suối, chiếc cầu gỗ bỗng gãy đôi chìm xuống nước, Mẹ và Ông Tư đứng bờ bên kia gọi mãi hai cháu không qua được.",
 "Nam cứng đầu không xin lỗi em gái, Linh cũng giận dỗi quay mặt đi chỗ khác","cả Nam và Linh cùng nói lời xin lỗi nhau thật lòng bên bờ suối nhỏ",
 "cả hai anh em","chiếc cầu gỗ hiện lại nguyên vẹn bắc qua dòng suối trong veo mát lành","hai lời xin lỗi gặp nhau sẽ bắc được cây cầu nối mọi khoảng cách xa xôi","Bạn đang giận ai mà chỉ cần một lời xin lỗi là cầu sẽ nối lại?"),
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
