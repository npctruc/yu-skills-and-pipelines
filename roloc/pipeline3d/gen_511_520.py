#!/usr/bin/env python3
# Convert 511-520 Roloc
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
(511,"Ngày Những Giọt Nước Biết Đứng Yên","LUẬT: Giọt nước chỉ rơi khi mọi người bình tĩnh, càng hoảng loạn nước càng đứng yên giữa trời",
 "những giọt nước đứng yên lấp lánh giữa sân","Mưa bỗng dừng giữa trời, từng giọt nước đứng yên lấp lánh trước mặt Nam, Linh hoảng hốt né tránh, Mẹ và Ông Tư nhìn lên trời không hiểu chuyện gì đang xảy ra luôn rồi đấy các con ạ.",
 "Nam chạy nhảy hoảng loạn làm giọt nước cứng lại như thủy tinh, cả sân đầy chướng ngại nguy hiểm cho mọi người",
 "Nam hít thở bình tĩnh, nắm tay Linh đi chậm rãi, giọt nước mềm ra rơi nhẹ nhàng xuống đất như mưa thường",
 "cả xóm nhỏ đang mắc kẹt giữa cơn mưa lạ","giọt nước tan thành mưa cầu vồng mát lành, cả xóm cười vang tắm mưa, bình tĩnh đã thắng hoảng loạn thật rồi",
 "giọt nước chỉ rơi khi lòng bình tĩnh, càng hoảng loạn mọi việc càng đứng yên không giải quyết được đâu","Khi hoảng loạn bạn làm gì để bình tĩnh lại vậy bạn ơi này nhé bạn?"),
(512,"Những Chiếc Bóng Biến Thành Cửa Sổ","LUẬT: Bóng của người giấu cảm xúc biến thành cửa sổ, ai cũng nhìn thấy nỗi lòng bên trong",
 "cái bóng cửa sổ trên mặt đất","Bóng Nam bỗng thành khung cửa sổ, bên trong hiện rõ cậu đang buồn vì điểm kém, Linh và Mẹ nhìn thấy hết, Ông Tư thở dài bảo giấu cảm xúc không được nữa đâu cháu yêu quý ạ.",
 "Nam giấu nỗi buồn cười gượng cả ngày, càng giấu bóng cửa sổ càng hiện rõ điều cậu không muốn ai biết",
 "Nam mở lòng chia sẻ nỗi buồn với gia đình, được Mẹ an ủi và Linh giúp học lại bài khó mỗi tối",
 "chính trái tim nặng trĩu của Nam nhỏ","bóng cửa sổ thành cánh cửa mở ra nắng ấm, Nam nhẹ lòng cười thật, gia đình ôm nhau thật chặt luôn rồi",
 "bóng giấu cảm xúc thành cửa sổ, mở lòng chia sẻ nỗi buồn mới nhẹ đi được một nửa đấy nhé","Nỗi lòng nào bạn muốn chia sẻ với gia đình vậy bạn ơi này nhé bạn?"),
(513,"Thang Máy Chỉ Đếm Những Người Đang Nói","LUẬT: Thang máy chỉ chạy khi mọi người im lặng lắng nghe, nói chen nhau thì đứng yên",
 "chiếc thang máy đứng yên giữa tầng mười ba","Thang máy chung cư đứng yên dù bấm nút liên tục, Nam và Linh nói chen nhau cãi vã, Mẹ và Ông Tư nhìn bảng số không nhúc nhích, cả nhà mắc kẹt giữa tầng luôn rồi đấy các con ạ.",
 "Hai anh em nói chen nhau không ai chịu nghe ai, thang máy càng đứng yên, mọi người trong cabin mệt mỏi chờ đợi",
 "Cả nhà im lặng lắng nghe nhau nói hết câu, thang máy chạy êm ru đưa mọi người xuống tầng trệt an toàn",
 "mọi người trong cabin thang máy nhỏ","thang máy mở cửa thơm mùi hoa, mọi người cảm ơn nhau vì đã lắng nghe, ai cũng nhẹ nhõm vui vẻ luôn",
 "thang máy chỉ đếm người đang nói, lắng nghe nhau mọi việc mới tiến lên được bạn nhé mọi người","Bạn có hay nói chen khi người khác nói vậy bạn ơi này nhé bạn ơi?"),
(514,"Những Chiếc Gương Đánh Cắp Màu Sắc","LUẬT: Gương đánh cắp màu của người chỉ nhìn vẻ ngoài, nhìn bằng trái tim màu mới trở lại",
 "chiếc gương xám xịt không màu sắc","Linh soi gương thấy tóc hồng thành xám xịt, Nam áo xanh cũng mất màu, Mẹ và Ông Tư sững sờ, cả nhà bỗng như bức tranh đen trắng luôn rồi đấy các con yêu quý của mẹ ạ.",
 "Hai anh em chê bai vẻ ngoài của nhau và bạn bè, càng chê gương càng đánh cắp thêm màu sắc rực rỡ",
 "Hai anh em khen ngợi điều tốt bên trong mỗi người, nhìn bạn bằng trái tim thay vì vẻ ngoài hào nhoáng",
 "những người bạn bị chê bai vẻ ngoài","màu sắc ùa về rực rỡ hơn trước, tóc Linh hồng tươi, áo Nam xanh biếc, cả nhà cười vang hạnh phúc luôn",
 "gương đánh cắp màu người chỉ nhìn vẻ ngoài, trái tim đẹp mới là màu sắc bền lâu nhất đời","Điều đẹp bên trong nào của bạn bè bạn quý nhất vậy bạn ơi này nhé?"),
(515,"Thành Phố Nơi Các Chiếc Ghế Tự Chọn Chủ","LUẬT: Ghế tự chọn người biết nhường chỗ, người giành ghế sẽ bị ghế tránh xa",
 "chiếc ghế tự chạy quanh phòng khách","Ghế trong nhà tự chạy tránh Nam khi cậu giành chỗ đẹp nhất, Linh nhường ghế cho Mẹ thì ghế tự đến bên, Ông Tư cười bảo ghế Roloc biết chọn chủ luôn rồi đấy các cháu ạ.",
 "Nam luôn giành chỗ đẹp nhất không nhường ai, ghế càng tránh xa cậu phải đứng mỏi chân cả buổi chiều dài",
 "Nam nhường chỗ cho Mẹ và Ông Tư trước, ghế tự chạy đến mời cậu ngồi êm ái nhất nhà luôn rồi đấy",
 "Mẹ và Ông Tư lớn tuổi trong nhà nhỏ","mọi chiếc ghế xếp thành vòng tròn ấm cúng, cả nhà ngồi quây quần kể chuyện, nhường nhịn làm nhà thêm ấm áp",
 "ghế tự chọn người biết nhường chỗ, nhường một chút lòng rộng thêm nhiều phần bạn nhé mọi người ơi","Chỗ ngồi nào bạn sẵn sàng nhường cho người khác vậy bạn ơi này nhé bạn?"),
(516,"Những Cánh Cửa Chỉ Mở Cho Người Đi Lùi","LUẬT: Cửa Roloc chỉ mở cho người biết lùi một bước nhường đường, xông lên giành thì khóa chặt",
 "cánh cửa khóa chặt trước mặt hai anh em","Nam xông lên đẩy cửa mãi không mở, Linh lùi lại nhường anh thì cửa tự mở hé, Mẹ và Ông Tư nhìn hai anh em, bài học nhường nhịn hiện rõ luôn rồi đấy các con yêu ạ.",
 "Nam luôn xông lên trước giành mọi thứ, cửa khóa chặt cậu đứng ngoài mưa lạnh run cầm cập cả buổi chiều hôm ấy",
 "Nam lùi một bước nhường Linh và mọi người đi trước, cửa mở rộng chào đón cậu vào nhà ấm áp luôn rồi",
 "Linh em gái và hàng xóm quanh nhà nhỏ","cánh cửa mở ra ánh sáng vàng ấm áp, mọi người vào nhà an toàn, nhường nhau một bước trời rộng thênh thang",
 "cửa chỉ mở cho người đi lùi nhường đường, lùi một bước không phải thua mà là khôn ngoan","Khi nào bạn nên lùi một bước nhường người khác vậy bạn ơi này nhé bạn?"),
(517,"Những Bức Ảnh Tự Đổi Vị Trí Người","LUẬT: Ảnh gia đình tự đổi vị trí, người ít quan tâm nhà nhất bị đẩy ra rìa ảnh",
 "bức ảnh gia đình trên tường phòng khách","Ảnh gia đình tự đổi vị trí, Nam bị đẩy ra rìa ảnh mờ dần, Linh và Mẹ ở giữa rạng rỡ, Ông Tư chỉ vào ảnh bảo ai ít quan tâm nhà sẽ mờ đi luôn rồi đấy cháu ạ.",
 "Nam mải điện thoại quên cả nhà, bữa cơm cũng cúi mặt xem màn hình không nói chuyện với ai câu nào cả",
 "Nam cất điện thoại ăn cơm cùng nhà, hỏi han Mẹ và chơi với Linh mỗi tối trước khi đi ngủ thật ngoan",
 "bữa cơm gia đình ấm áp mỗi tối nhỏ","Nam trở lại giữa bức ảnh rạng rỡ nhất, cả nhà ôm nhau cười, ảnh gia đình sáng lên ấm áp vô cùng luôn",
 "ảnh tự đổi vị trí người ít quan tâm nhà, hiện diện thật lòng mới ở giữa trái tim gia đình","Bữa cơm nhà bạn có ai mải điện thoại vậy bạn ơi này nhé bạn ơi?"),
(518,"Những Chiếc Đồng Hồ Chỉ Chạy Khi Không Ai Nhìn","LUẬT: Đồng hồ chỉ chạy khi không ai nhìn chằm chằm, càng sốt ruột chờ thời gian càng đứng yên",
 "chiếc đồng hồ treo tường đứng yên kim","Kim đồng hồ đứng yên khi Nam nhìn chằm chằm chờ đến giờ chơi, Linh và Mẹ làm việc của mình, Ông Tư cười bảo thời gian ghét bị thúc giục luôn rồi đấy các cháu yêu quý ạ.",
 "Nam sốt ruột chờ đợi không làm gì khác, thời gian như đứng yên, cậu càng bực bội khó chịu cả buổi chiều dài",
 "Nam tranh thủ làm bài và giúp Mẹ trong lúc chờ, thời gian trôi nhanh lúc nào không hay biết luôn rồi đấy nhé",
 "chính khoảng thời gian chờ đợi của Nam","đồng hồ chạy êm ru điểm giờ chơi, Nam vừa xong bài vừa được chơi, chờ đợi hóa ra không hề lãng phí",
 "đồng hồ chỉ chạy khi không ai nhìn, bận rộn làm việc tốt thời gian sẽ trôi nhanh hơn nhiều","Lúc chờ đợi bạn thường làm gì cho đỡ sốt ruột vậy bạn ơi này nhé?"),
(519,"Những Chiếc Hộp Chỉ Chứa Thứ Bị Quên Lãng","LUẬT: Hộp Roloc chỉ chứa thứ bị quên lãng, nhớ đến và trân trọng thì hộp tự mở quà",
 "chiếc hộp gỗ cũ trên gác xép nhà","Hộp gỗ trên gác tự rung lên, bên trong toàn đồ chơi cũ bị quên lãng, Nam và Linh sững sờ, Mẹ và Ông Tư nhớ bao kỷ niệm xưa ùa về luôn rồi đấy các con yêu quý ạ.",
 "Hai anh em bỏ quên đồ chơi và kỷ niệm cũ, chạy theo đồ mới rồi cũng chán nhanh như mọi lần trước đây",
 "Hai anh em lau sạch đồ chơi cũ, chơi lại và trân trọng kỷ niệm, tặng bớt cho bạn nhỏ khó khăn hơn mình",
 "những kỷ niệm tuổi thơ của cả gia đình","chiếc hộp mở ra ánh sáng vàng ấm áp, đồ chơi cũ như mới, cả nhà kể chuyện xưa cười vang hạnh phúc luôn",
 "hộp chỉ chứa thứ bị quên lãng, trân trọng điều cũ mới thấy mình giàu có biết bao nhiêu rồi","Món đồ cũ nào bạn muốn tìm lại trân trọng vậy bạn ơi này nhé bạn?"),
(520,"Ngày Cả Thành Phố Mất Phương Hướng","LUẬT: Thành phố mất phương hướng khi mọi người chỉ nghĩ cho mình, giúp nhau chỉ đường mới tìm lại hướng",
 "ngã tư thị trấn quay vòng không lối ra","Cả thị trấn đi vòng vòng không tìm được đường về, Nam và Linh lạc giữa ngã tư quen thuộc, Mẹ và Ông Tư nhìn biển chỉ đường quay tít luôn rồi đấy các con yêu quý của mẹ ạ.",
 "Mọi người chỉ lo đường của mình, chen lấn không ai chỉ đường cho ai, cả thành phố càng lạc lối hỗn loạn hơn",
 "Mọi người dừng lại giúp nhau chỉ đường, nắm tay người già trẻ nhỏ qua ngã tư, phương hướng dần trở lại rõ ràng",
 "cả thị trấn Mười Ba thân yêu của mình","biển chỉ đường đứng yên sáng rõ, mọi người về nhà an toàn, thành phố đoàn kết tìm lại phương hướng thật rồi",
 "thành phố mất hướng khi ai cũng nghĩ cho mình, giúp nhau chỉ đường mọi người đều về được nhà","Bạn đã từng giúp ai tìm đường về nhà vậy bạn ơi này nhé bạn ơi?"),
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
