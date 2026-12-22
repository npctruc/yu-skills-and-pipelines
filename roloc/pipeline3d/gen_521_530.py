#!/usr/bin/env python3
# Convert 521-530 Roloc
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
(521,"Chân Không Chạm Đất","LUẬT: Chân chỉ chạm đất khi đi chậm rãi biết ơn, càng vội vàng hấp tấp người càng lơ lửng bay lên",
 "đôi chân lơ lửng trên mặt sân nhà","Nam bỗng lơ lửng không chạm được đất, càng vùng vẫy càng bay cao, Linh hoảng hốt nắm chân anh kéo xuống, Mẹ và Ông Tư ngước nhìn lo lắng vô cùng luôn rồi đấy các con yêu quý ạ.",
 "Nam vội vàng chạy hấp tấp làm mọi việc, chân càng rời đất bay lên cao suýt vướng vào cành cây trước sân nhà",
 "Nam hít thở đi chậm rãi từng bước biết ơn mặt đất, chân hạ xuống nhẹ nhàng vững chãi như chưa từng bay lên",
 "Linh em gái cũng đang lơ lửng sợ hãi","chân chạm đất êm ái, hoa nở dưới mỗi bước chân chậm rãi, cả nhà đi dạo thong thả cười vang hạnh phúc luôn",
 "chân không chạm đất khi vội vàng hấp tấp, đi chậm biết ơn mới vững vàng trên đường đời mình nhé bạn","Lúc vội vàng bạn có hay làm hỏng việc vậy bạn ơi này nhé bạn ơi?"),
(522,"Giọng Nói Không Miệng","LUẬT: Giọng nói không miệng chỉ vang khi nói điều thật lòng, nói dối giọng sẽ biến mất lặng im",
 "giọng nói vang vọng khắp phòng khách nhỏ","Giọng Nam vang khắp nhà dù miệng cậu không hề mở, Linh và Mẹ sững sờ nhìn quanh, Ông Tư bảo đây là giọng nói thật lòng của Roloc luôn rồi đấy các cháu yêu quý của ông ạ.",
 "Nam nói dối quanh co che giấu lỗi lầm, giọng nói thật lòng càng vang to tố cáo cậu trước cả nhà mình luôn rồi",
 "Nam thú nhận lỗi lầm thật lòng xin lỗi mọi người, giọng nói không miệng dịu lại thành tiếng cười ấm áp trong nhà",
 "chính lương tâm nặng trĩu của Nam nhỏ","giọng nói thành bản nhạc du dương, cả nhà tha thứ ôm nhau, thật lòng hóa ra nhẹ nhõm biết bao nhiêu rồi đấy",
 "giọng không miệng chỉ vang khi thật lòng, nói dối chỉ làm lương tâm càng nặng thêm thôi bạn nhé mọi người","Điều thật lòng nào bạn chưa dám nói ra vậy bạn ơi này nhé bạn ơi?"),
(523,"Bóng Không Theo Người","LUẬT: Bóng không theo người sống hai mặt, sống thật với chính mình bóng mới quay về bên cạnh",
 "cái bóng đứng yên ở góc sân nhà","Bóng Nam đứng yên góc sân không chịu theo cậu nữa, Linh và Mẹ nhìn bóng rồi nhìn Nam sững sờ, Ông Tư thở dài bảo sống hai mặt bóng sẽ bỏ đi luôn rồi đấy cháu ạ.",
 "Nam trước mặt ngoan ngoãn sau lưng quậy phá, càng hai mặt bóng càng xa cậu, ai cũng dần mất niềm tin vào cậu",
 "Nam sống thật nhất quán trước sau như một, nhận lỗi và sửa đổi thật lòng, bóng dần quay về bên chân cậu nhỏ",
 "niềm tin của gia đình và bạn bè thân","bóng quay về nhảy múa dưới nắng vàng, Nam cười thật lòng, mọi người lại tin tưởng yêu quý cậu như xưa luôn rồi",
 "bóng không theo người sống hai mặt, sống thật với mình mới không lạc mất chính mình đâu bạn nhé","Bạn có từng sống khác với lòng mình vậy bạn ơi này nhé bạn ơi này?"),
(524,"Tên Không Ai Gọi","LUẬT: Tên không ai gọi khi người ta quên quan tâm nhau, gọi tên bằng yêu thương tên sẽ sáng lên",
 "cái tên mờ dần trên bảng tên trước cửa","Tên Nam trên bảng trước cửa mờ dần không ai gọi nữa, Linh và Mẹ bỗng quên mất gọi cậu là gì, Ông Tư lo lắng bảo bị lãng quên là điều buồn nhất luôn rồi đấy các cháu ạ.",
 "Cả nhà mải điện thoại quên gọi tên nhau, bữa cơm lặng im ai cũng cúi mặt vào màn hình nhỏ của riêng mình thôi",
 "Cả nhà cất điện thoại gọi tên nhau bằng yêu thương, hỏi han từng người, tên trên bảng sáng lên rực rỡ trở lại",
 "bữa cơm gia đình ấm áp mỗi tối nhỏ","mọi cái tên trong nhà sáng vàng ấm áp, tiếng gọi nhau rộn ràng khắp nhà, yêu thương trở về thật rồi đấy nhé",
 "tên không ai gọi khi quên quan tâm nhau, gọi tên bằng yêu thương là món quà quý nhất đời người","Hôm nay bạn đã gọi tên người thân chưa vậy bạn ơi này nhé bạn ơi?"),
(525,"Mùi Không Có Nguồn","LUẬT: Mùi không nguồn là mùi của kỷ niệm bị quên, nhớ lại và trân trọng mùi thơm sẽ quay về",
 "mùi thơm lạ lan khắp căn bếp nhỏ","Mùi bánh thơm lan khắp bếp dù không ai nấu nướng gì, Nam và Linh hít hà tìm nguồn mãi không thấy, Mẹ và Ông Tư rưng rưng nhớ món bánh của bà ngày xưa luôn rồi đấy các con ạ.",
 "Hai anh em quên mất món ăn của bà, chỉ thích đồ ăn nhanh bên ngoài, mùi thơm kỷ niệm càng nhạt dần đi mất",
 "Cả nhà cùng nhau nấu lại món bánh của bà theo công thức cũ, kể chuyện xưa và trân trọng hương vị gia đình mình",
 "kỷ niệm về bà và căn bếp xưa cũ","mùi bánh thơm nồng nàn khắp nhà, cả nhà ăn bánh cười nói rộn ràng, kỷ niệm sống lại ấm áp vô cùng luôn rồi",
 "mùi không nguồn là kỷ niệm bị quên, nấu lại món xưa là giữ lại yêu thương của gia đình mình","Món ăn nào gợi nhớ kỷ niệm nhà bạn nhất vậy bạn ơi này nhé bạn?"),
(526,"Ánh Mắt Không Nháy","LUẬT: Mắt không nháy khi nhìn điều giả dối, nhìn bằng sự thật mắt mới dịu lại chớp nhẹ nhàng",
 "đôi mắt mở to không chớp của Nam","Mắt Nam mở to không chớp nổi, nhìn đâu cũng thấy điều giả dối quanh mình, Linh và Mẹ lo lắng đưa cậu đi khám, Ông Tư bảo mắt Roloc chỉ dịu khi thấy sự thật luôn rồi cháu ạ.",
 "Nam tin lời quảng cáo giả dối trên mạng, càng tin mắt càng khô rát, suýt mất tiền oan vì món đồ vô dụng kia",
 "Nam kiểm chứng sự thật cẩn thận, hỏi người lớn và tìm hiểu kỹ càng, mắt dịu lại chớp nhẹ nhàng thoải mái trở lại",
 "chính đôi mắt và túi tiền của Nam","mắt sáng trong nhìn rõ sự thật, Nam tỉnh táo không bị lừa nữa, cả nhà yên tâm cười vang hạnh phúc luôn rồi",
 "mắt không nháy khi nhìn điều giả dối, kiểm chứng sự thật trước khi tin bất cứ điều gì bạn nhé","Bạn có từng tin điều giả trên mạng vậy bạn ơi này nhé bạn ơi này?"),
(527,"Bàn Tay Không Hơi Ấm","LUẬT: Tay mất hơi ấm khi chỉ nhận không cho, trao đi yêu thương tay sẽ ấm lại hồng hào",
 "đôi bàn tay lạnh ngắt của Nam nhỏ","Tay Nam lạnh ngắt dù trời nắng ấm, Linh nắm tay anh giật mình vì lạnh như đá, Mẹ và Ông Tư lo lắng bảo tay chỉ ấm khi biết trao đi yêu thương luôn rồi đấy các cháu ạ.",
 "Nam chỉ nhận quà và sự giúp đỡ, không bao giờ cho đi hay giúp ai, tay càng lạnh ngắt tê cứng khó chịu vô cùng",
 "Nam trao đi đồ chơi và giúp đỡ hàng xóm thật lòng, tay ấm dần hồng hào trở lại, lòng cũng ấm theo luôn rồi",
 "những người hàng xóm cần giúp đỡ quanh nhà","bàn tay ấm áp nắm tay mọi người, hơi ấm lan tỏa khắp xóm nhỏ, cho đi hóa ra nhận lại nhiều hơn thế",
 "tay không hơi ấm khi chỉ nhận không cho, trao đi yêu thương lòng mình ấm trước tiên bạn nhé mọi người","Hôm nay bạn đã trao đi điều gì vậy bạn ơi này nhé bạn ơi này nhé?"),
(528,"Nụ Cười Không Tiếng","LUẬT: Nụ cười không tiếng khi cười gượng ép, cười thật lòng từ trái tim tiếng cười sẽ vang lên",
 "nụ cười lặng im trên khuôn mặt Linh","Linh cười mà không phát ra tiếng nào, Nam và Mẹ nhìn cô bé lo lắng, Ông Tư bảo cười gượng ép giấu nỗi buồn thì tiếng cười sẽ biến mất luôn rồi đấy các cháu yêu quý của ông ạ.",
 "Linh giấu nỗi buồn cười gượng cả ngày, càng gượng nụ cười càng lặng im, bạn bè cũng dần xa cách cô bé nhỏ",
 "Linh mở lòng chia sẻ nỗi buồn và cười thật lòng khi vui, tiếng cười trong trẻo vang lên khắp nhà mình luôn rồi đấy",
 "chính trái tim nặng trĩu của Linh nhỏ","tiếng cười vang giòn tan khắp sân nhà, cả nhà cười theo hạnh phúc, thật lòng hóa ra chữa lành mọi nỗi buồn",
 "nụ cười không tiếng khi cười gượng ép, buồn cứ nói ra vui cứ cười thật lòng bạn nhé mọi người","Lần cuối bạn cười thật lòng là khi nào vậy bạn ơi này nhé bạn ơi?"),
(529,"Đêm Không Có Sao","LUẬT: Đêm mất sao khi mọi người quên ước mơ, thắp lại hy vọng sao sẽ sáng khắp bầu trời đêm",
 "bầu trời đêm đen kịt không ngôi sao","Đêm Roloc đen kịt không một ngôi sao nào, Nam và Linh ngước nhìn bầu trời trống rỗng buồn bã, Mẹ và Ông Tư bảo quên ước mơ thì sao cũng tắt luôn rồi đấy các con yêu quý của mẹ ạ.",
 "Cả nhà quên mất ước mơ của mình, sống qua ngày lặng lẽ không hy vọng, bầu trời đêm càng đen tối lạnh lẽo hơn",
 "Cả nhà viết lại ước mơ và thắp đèn hy vọng cùng nhau, từng ngôi sao sáng lên trở lại khắp bầu trời đêm Roloc",
 "ước mơ của cả gia đình nhỏ thân yêu","sao sáng rực rỡ đầy trời đêm, cả nhà ngắm sao ước nguyện, hy vọng thắp sáng mọi con đường phía trước mình luôn",
 "đêm không sao khi quên ước mơ, thắp lại hy vọng bầu trời đời mình sẽ sáng trở lại bạn nhé","Ước mơ nào bạn muốn thắp lại hôm nay vậy bạn ơi này nhé bạn ơi?"),
(530,"Người Không Có Tên","LUẬT: Người không tên khi chưa sống cho ai, sống tử tế vì mọi người tên sẽ được khắc ghi mãi",
 "người lạ không tên đứng cuối phố nhỏ","Người lạ cuối phố không ai biết tên là gì, Nam và Linh tò mò hỏi mãi không được, Mẹ và Ông Tư bảo sống cho mọi người tên mới được khắc ghi luôn rồi đấy các cháu yêu ạ.",
 "Nam sống chỉ nghĩ cho riêng mình, không ai nhớ đến cậu khi cần giúp đỡ, tên cậu mờ dần trong lòng mọi người",
 "Nam sống tử tế giúp đỡ mọi người thật lòng mỗi ngày, ai cũng nhớ tên và quý mến cậu khắp thị trấn Mười Ba này",
 "cả thị trấn Mười Ba thân yêu của mình","tên Nam được khắc vàng trên bảng vinh danh thị trấn, mọi người vỗ tay chúc mừng, sống tử tế tên sáng mãi luôn rồi",
 "người không tên khi chưa sống cho ai, tử tế vì mọi người là cách khắc tên mình đẹp nhất","Bạn muốn mọi người nhớ tên mình vì điều gì vậy bạn ơi này nhé bạn?"),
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
