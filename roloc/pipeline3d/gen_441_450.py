#!/usr/bin/env python3
# Convert 441-450 Roloc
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
(441,"Chiếc Cầu Không Có Bóng","LUẬT: Cầu Roloc mất bóng khi người qua cầu chỉ nghĩ cho mình, ai nhường đường và dìu người yếu qua trước, bóng cầu sẽ hiện lại che mát cả đoạn đường dài",
 "chiếc cầu đá qua sông nhỏ","Nam chạy qua cầu đá mà cầu không hề có bóng dưới nắng gắt, mặt cầu nóng bỏng chân, Linh và Mẹ đứng đầu cầu che mắt nhìn theo đầy lo lắng ngạc nhiên luôn rồi.",
 "Nam chen lên trước giành qua cầu một mình, không nhường ai và cũng không dìu người yếu","Nam nhường đường, dìu bà cụ và trẻ nhỏ qua cầu trước rồi mới đi sau cùng nhà",
 "bà cụ qua cầu giữa trưa nắng","bóng cầu hiện lại mát rượi che cả đoạn đường, mọi người qua cầu thong thả cười nói vui vẻ hạnh phúc","qua cầu chỉ nghĩ cho mình cầu mất bóng, nhường nhau bóng mát che cho tất cả mọi người","Bạn hay chen lên trước ở đâu nhất vậy bạn ơi này hả bạn?"),
(442,"Cánh Cửa Chỉ Mở Khi Im Lặng","LUẬT: Cửa Roloc chỉ mở khi mọi người cùng im lặng lắng nghe nhau, ai cãi nhau ồn ào cửa sẽ khóa chặt, biết lắng nghe cửa tự mở ra nhẹ nhàng ấm áp vô cùng",
 "cánh cửa gỗ lớn cuối hành lang","Cả nhà cãi nhau trước cửa gỗ lớn, cánh cửa bỗng khóa chặt không mở được nữa, Nam Linh và Mẹ gõ cửa mãi vẫn im lìm, ai cũng mệt mỏi lo lắng vô cùng luôn rồi đấy.",
 "Cả nhà tranh nhau nói không ai chịu nghe ai, tiếng cãi vã làm không khí nặng trĩu hẳn","Cả nhà cùng im lặng lắng nghe nhau nói hết, không ngắt lời ai dù chỉ một câu nhỏ",
 "chính những người thân trong nhà","cánh cửa tự mở ra nhẹ nhàng, ánh sáng ấm áp tràn vào hành lang, cả nhà ôm nhau cười hạnh phúc","cãi nhau ồn ào cửa khóa chặt, im lặng lắng nghe nhau cửa mới tự mở ra được thôi","Nhà bạn hay cãi nhau vì chuyện gì nhất vậy bạn ơi này hả?"),
(443,"Con Đường Không Được Nhìn Lại","LUẬT: Đường Roloc dài ra vô tận khi người đi cứ ngoái nhìn lại quá khứ, ai nhìn thẳng về phía trước và bước tiếp, đường sẽ ngắn lại đưa về nhà bình yên ấm áp",
 "con đường làng dài hun hút","Nam cứ ngoái nhìn lại phía sau, con đường làng bỗng dài ra vô tận không thấy nhà đâu, Linh và Mẹ đi mãi vẫn chưa tới, cả nhà mệt nhoài lo lắng vô cùng luôn rồi.",
 "Nam ngoái nhìn mãi chuyện cũ đã qua, bước chân chậm lại vì lòng còn nặng trĩu buồn","Nam nhìn thẳng về phía trước, bước tiếp vững vàng và giữ bài học cũ trong tim mình",
 "chính bước chân của Nam hôm nay","con đường ngắn lại đưa cả nhà về trước cổng nhà bình yên, nắng chiều vàng ấm áp khắp sân nhỏ","cứ ngoái nhìn quá khứ đường dài vô tận, nhìn về phía trước mới về được nhà thôi bạn","Điều gì phía sau làm bạn cứ ngoái nhìn lại vậy bạn ơi này?"),
(444,"Chiếc Ghế Không Được Đổi Chỗ","LUẬT: Ghế Roloc không được đổi chỗ khi ai đó giành chỗ đẹp của người khác, biết nhường chỗ cho người cần hơn, mọi chiếc ghế đều trở nên êm ái dễ chịu vô cùng luôn",
 "hàng ghế gỗ trong lớp học","Nam giành chiếc ghế đẹp nhất lớp, hàng ghế bỗng cứng ngắc không ai ngồi yên được, Linh và Mẹ đến thăm lớp nhìn cảnh tượng kỳ lạ đầy ngạc nhiên lo lắng vô cùng luôn rồi đấy.",
 "Nam giành chỗ đẹp chỉ cho mình, đẩy bạn khác ra chỗ xấu mà không thấy áy náy gì","Nam nhường chỗ đẹp cho bạn mắt kém và bà cụ, mình ngồi chỗ thường vẫn vui vẻ",
 "bạn học mắt kém trong lớp","mọi chiếc ghế đều êm ái dễ chịu, cả lớp ngồi học thoải mái cười nói rộn ràng vui vẻ hạnh phúc","giành chỗ đẹp ghế cứng ngắc, nhường chỗ cho người cần hơn ai cũng êm ái thôi bạn","Bạn đã nhường chỗ cho ai gần đây chưa vậy bạn ơi này hả?"),
(445,"Cơn Mưa Không Được Che Ô","LUẬT: Mưa Roloc nặng hạt hơn khi ai đó che ô chỉ cho riêng mình, ai chia ô che cho người bên cạnh, mưa sẽ nhẹ hạt và tạnh dần ấm áp dịu dàng vô cùng",
 "cơn mưa bất chợt trên phố nhỏ","Mưa bất chợt đổ xuống phố, Nam che ô một mình bỏ Linh ướt sũng bên cạnh, mưa bỗng nặng hạt hơn nữa, Mẹ chạy đến nhìn hai con đầy lo lắng xót xa vô cùng luôn rồi.",
 "Nam giữ ô che riêng mình khô ráo, mặc em gái và người qua đường ướt mưa lạnh lẽo","Nam chia ô che cho Linh và bà cụ bên cạnh, mình ướt một chút cũng không sao cả",
 "Linh và bà cụ qua đường","mưa nhẹ hạt rồi tạnh dần, cầu vồng hiện lên rực rỡ trên phố, mọi người cười nói vui vẻ hạnh phúc","che ô riêng mình mưa nặng hạt, chia ô cho người bên cạnh mưa mới tạnh dần thôi","Bạn có sẵn sàng chia ô cho người lạ không vậy bạn ơi này?"),
(446,"Chiếc Đồng Hồ Chạy Ngược","LUẬT: Đồng hồ Roloc chạy ngược khi ai đó lãng phí thời gian vào việc vô ích, biết dùng thời gian cho điều quan trọng, kim đồng hồ sẽ chạy xuôi đúng nhịp trở lại ngay",
 "chiếc đồng hồ treo tường cũ kỹ","Kim đồng hồ treo tường bỗng chạy ngược kỳ lạ, Nam nhìn giờ giấc đảo lộn hoảng hốt, Linh và Mẹ đứng xem đồng hồ quay ngược đầy ngạc nhiên không hiểu chuyện gì xảy ra luôn rồi đấy.",
 "Nam lãng phí cả ngày vào việc vô ích, việc quan trọng thì để mai tính mãi không làm","Nam dùng thời gian cho học tập và gia đình trước, việc vô ích để sau cùng ít thôi",
 "chính tương lai của Nam sau này","kim đồng hồ chạy xuôi đúng nhịp trở lại, cả nhà sinh hoạt thong thả đúng giờ cười nói vui vẻ hạnh phúc","lãng phí thời gian đồng hồ chạy ngược, dùng đúng việc quan trọng thời gian mới xuôi thôi bạn","Bạn hay lãng phí thời gian vào việc gì nhất vậy bạn ơi này?"),
(447,"Cái Bóng Đi Trước Chủ Nhân","LUẬT: Bóng Roloc đi trước chủ nhân khi người ấy sống vội vàng hấp tấp, ai sống chậm rãi cẩn thận từng bước, bóng sẽ quay về đi đúng bên cạnh mình bình yên ấm áp",
 "cái bóng của Linh trên phố","Bóng của Linh bỗng đi trước cô bé cả đoạn phố kỳ lạ, Linh chạy theo bóng của mình mệt nhoài, Nam và Mẹ nhìn cảnh tượng khó hiểu đầy lo lắng ngạc nhiên vô cùng luôn rồi đấy.",
 "Linh sống vội vàng hấp tấp mọi việc, làm gì cũng cuống cuồng sai sót liên tục không ngừng nghỉ","Linh sống chậm rãi cẩn thận từng bước, làm việc nào chắc việc ấy thong thả bình tĩnh hơn",
 "chính sự bình yên của Linh","cái bóng quay về đi đúng bên cạnh Linh, cô bé bước thong thả dưới nắng chiều cười tươi hạnh phúc","sống hấp tấp bóng đi trước chủ, chậm rãi cẩn thận bóng mới ở bên mình thôi bạn","Việc gì bạn hay làm hấp tấp nhất vậy bạn ơi này hả bạn?"),
(448,"Chợ Không Có Giá Tiền","LUẬT: Chợ Roloc mất hết giá tiền khi người bán chỉ nghĩ đến lợi nhuận, ai buôn bán thật thà công bằng với khách, bảng giá sẽ hiện lại rõ ràng minh bạch ấm áp vô cùng",
 "khu chợ sáng đông đúc nhộn nhịp","Bảng giá khắp chợ bỗng biến mất sạch, người mua người bán cãi nhau không biết giá cả, Nam Linh và Mẹ đứng giữa chợ đông đúc đầy bối rối lo lắng vô cùng luôn rồi đấy nhé.",
 "Người bán nâng giá chặt chém khách lạ, chỉ nghĩ lợi nhuận không nghĩ đến người mua khó khăn","Mẹ bán hàng thật thà công bằng, giá rõ ràng cho mọi khách dù quen hay lạ đều như nhau",
 "những người mua hàng nghèo khó","bảng giá hiện lại rõ ràng khắp chợ, mua bán vui vẻ minh bạch, ai cũng cười nói hạnh phúc ấm áp","tham lợi nhuận chợ mất giá tiền, buôn bán thật thà công bằng mới bền lâu được thôi bạn","Bạn từng bị chặt chém giá ở đâu chưa vậy bạn ơi này hả?"),
(449,"Ngôi Nhà Chỉ Có Bốn Góc","LUẬT: Nhà Roloc chỉ còn bốn góc trống khi gia đình thiếu yêu thương quan tâm nhau, ai chăm sóc nhau bằng việc nhỏ mỗi ngày, ngôi nhà sẽ ấm áp đầy đủ tiện nghi trở lại",
 "ngôi nhà nhỏ của cả gia đình","Ngôi nhà bỗng trống trơn chỉ còn bốn góc tường lạnh lẽo, đồ đạc biến mất sạch kỳ lạ, Nam Linh và Mẹ đứng giữa nhà trống đầy hoảng hốt không hiểu chuyện gì xảy ra luôn rồi.",
 "Cả nhà ai cũng bận việc riêng, không ai quan tâm hỏi han chăm sóc nhau nữa cả đâu","Cả nhà chăm sóc nhau bằng việc nhỏ mỗi ngày, hỏi han và giúp đỡ nhau thật lòng ấm áp",
 "chính tổ ấm của cả gia đình","ngôi nhà ấm áp đầy đủ trở lại, đèn vàng sáng rực, bữa cơm sum vầy cười nói hạnh phúc vô cùng luôn","thiếu yêu thương nhà chỉ còn bốn góc, chăm sóc nhau nhà mới thành tổ ấm thôi bạn","Việc nhỏ nào bạn sẽ làm cho gia đình hôm nay vậy bạn ơi?"),
(450,"Ngày Thành Phố Không Có Tiếng Nói","LUẬT: Thành phố Roloc mất tiếng nói khi mọi người nói lời làm tổn thương nhau, ai nói lời tử tế động viên người khác, tiếng nói sẽ quay về rộn ràng ấm áp khắp phố phường",
 "thị trấn Mười Ba yên ắng lạ thường","Cả thị trấn bỗng im lặng không ai nói được tiếng nào, Nam mở miệng mà không ra tiếng, Linh và Mẹ ra hiệu cho nhau đầy hoảng hốt lo lắng vô cùng luôn rồi đấy nhé mọi người.",
 "Mọi người nói lời nặng nề làm tổn thương nhau, cãi vã chê bai nhau suốt ngày không ngừng nghỉ","Cả nhà nói lời tử tế động viên nhau, khen ngợi và cảm ơn nhau bằng cả tấm lòng mình",
 "những người hàng xóm quanh phố","tiếng nói quay về rộn ràng khắp thị trấn, ai cũng chào hỏi cười nói ấm áp hạnh phúc vô cùng luôn rồi","lời tổn thương làm thành phố im lặng, lời tử tế mới mang tiếng nói quay về thôi bạn","Lời tử tế nào bạn sẽ nói hôm nay vậy bạn ơi này hả?"),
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
