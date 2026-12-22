#!/usr/bin/env python3
# Convert 501-510 Roloc (501-508 titles, 509-510 tu tao)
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
(501,"Bóng Đuổi Người Ở Roloc","LUẬT: Bóng không bao giờ được chạm vào chủ, đứng yên nhắm mắt mới thoát",
 "cái bóng đen trườn dài trên quảng trường","Bóng của Nam tự trườn dài đuổi theo cậu khắp quảng trường, Linh và Mẹ hoảng hốt kéo cậu chạy, Ông Tư nhìn hàng trăm chiếc bóng bò lên tường luôn rồi đấy các con.",
 "Nam chạy vòng quanh đài phun nước trốn bóng, bóng đổi hướng lao thẳng vào gót giày làm cậu ngã",
 "Nam đứng yên nhắm mắt nghe Linh hướng dẫn, bóng khựng lại rồi bò ngược về phía ánh sáng",
 "người bán hàng bị bóng chạm chân đứng sững","mặt trời khuất hẳn mọi chiếc bóng biến mất, Nam cử động trở lại, cả quảng trường thở phào nhẹ nhõm",
 "bóng càng chạy càng đuổi sát, bình tĩnh đứng yên mới thoát khỏi nỗi sợ của chính mình","Nếu bóng đuổi theo bạn, bạn sẽ chạy hay đứng yên vậy bạn ơi?"),
(502,"Tiếng Chuông Không Được Nghe","LUẬT: Không ai được nghe tiếng chuông thứ mười ba, nghe là mất ký ức",
 "quả chuông lớn trên tháp đồng hồ","Tiếng chuông thứ mười ba vang lên từ tháp đồng hồ, Nam ôm đầu ngã xuống quên mất tên Linh, Mẹ và Ông Tư hoảng hốt nhìn kim giờ quay ngược luôn rồi đấy các con.",
 "Nam cố bịt tai chạy trốn tiếng chuông, âm thanh vẫn len vào đầu làm ký ức mờ dần",
 "Cả nhà leo tháp chuông chèn bánh răng, gọi tên nhau kể kỷ niệm giữ ký ức cho Nam",
 "người dân ôm đầu ngã khắp quảng trường","tiếng chuông biến mất, Nam dần nhớ lại mọi người, cả nhà ôm nhau khóc vì hạnh phúc quá",
 "chuông mười ba xóa ký ức, tình thân gọi tên nhau mới giữ được điều quý giá nhất","Tiếng chuông xóa ký ức, bạn muốn quên điều gì nhất vậy bạn ơi này?"),
(503,"Chiếc Ghế Luôn Có Người Ngồi","LUẬT: Chiếc ghế đỏ luôn phải có người ngồi, ngồi vào là không đứng dậy được",
 "chiếc ghế đỏ trong rạp hát tối","Chiếc ghế đỏ trong rạp hát tự trượt về phía Nam dù không ai đẩy, Linh và Mẹ kéo cậu lùi lại, Ông Tư thấy dấu tay ướt trên tay vịn luôn rồi đấy.",
 "Nam tò mò chạm vào ghế đỏ, bị kéo ngồi xuống cứng đờ không thể đứng dậy được nữa",
 "Linh đọc đoạn kết vở diễn còn thiếu, đặt hình nộm thay thế, cả nhà cùng kéo Nam dậy",
 "khán giả vô hình trong rạp hát trống","Nam đứng dậy được, ghế đỏ im lặng trở lại, rạp hát sáng đèn ấm áp như chưa có chuyện",
 "ghế đỏ giữ người vì vở diễn chưa kết thúc, đọc hết đoạn kết mới được tự do","Bạn có dám ngồi ghế luôn có người vô hình không vậy bạn ơi?"),
(504,"Mưa Rơi Ngược Lên Trời","LUẬT: Mưa không bao giờ được rơi xuống đất, nước bị hút ngược lên trời",
 "cơn mưa ngược bay lên bầu trời đen","Mưa ở bến sông bay ngược lên trời, nước sông bị hút thành cột xoáy khổng lồ, Nam và Linh giữ chặt bình nước, Mẹ và Ông Tư nhìn cây cối khô héo luôn rồi.",
 "Nam mở bình nước uống, dòng nước uốn cong bay thẳng lên mây làm cậu ngã xuống đất",
 "Cả nhà úp thùng giữ nước cuối, tắt máy tạo mưa cũ, che chắn cho nhau an toàn",
 "người dân chợ mất hết nguồn nước sạch","mưa ngừng rơi ngược, mặt sông đầy trở lại, cây cối xanh tươi, ai cũng reo vui mừng",
 "mưa ngược cuốn hết nước đi, giữ gìn nguồn nước chung mới cứu được cả thị trấn","Mưa bay ngược lên trời, bạn sẽ giữ nước bằng cách nào vậy bạn?"),
(505,"Người Không Có Phản Chiếu","LUẬT: Ai mất phản chiếu sẽ bị gương giữ lại trong thế giới kính",
 "tấm gương lớn trong tiệm gương cũ","Nam nhìn vào gương nhưng không thấy hình mình, Linh đứng cạnh phản chiếu vẫn rõ, Mẹ và Ông Tư thấy khuôn mặt xa lạ nhìn ra từ sau lớp kính mờ luôn rồi.",
 "Nam chạm tay vào mặt gương, cánh tay bị kéo vào trong suýt nữa cả người bị nuốt mất",
 "Linh tìm tấm gương đầu tiên, cả nhà nắm tay nhau kéo Nam ra, đập vỡ gương gốc",
 "những người bị gương giữ nhiều năm","phản chiếu của Nam trở lại trong mọi tấm gương, cả nhà ôm nhau nhẹ nhõm vô cùng luôn",
 "gương giữ người mất phản chiếu, nắm chặt tay người thân mới kéo nhau về được","Gương giữ mất phản chiếu, bạn có dám nhìn nữa không vậy bạn ơi?"),
(506,"Bưu Kiện Gửi Từ Ngày Mai","LUẬT: Không ai được mở bưu kiện gửi từ ngày mai trước thời gian",
 "chiếc hộp giấy ghi ngày hôm sau","Bưu kiện ghi tên Nam và ngày mai xuất hiện trước cửa nhà, Linh nghe tiếng đồng hồ đếm ngược trong hộp, Mẹ và Ông Tư nhìn hộp tự rung bần bật luôn rồi đấy.",
 "Nam cố mở hộp xem trước tương lai, điện giật qua tay làm cậu ngã xuống sàn nhà đau",
 "Cả nhà đọc cảnh báo, kiểm tra bếp ga rò rỉ, khóa van mở cửa sổ kịp thời an toàn",
 "cả gia đình thoát khỏi vụ cháy nhà","chiếc hộp biến mất khi ngày mới bắt đầu, căn nhà an toàn, cả nhà biết ơn lời cảnh báo",
 "bưu kiện ngày mai là lời cảnh báo, bình tĩnh kiểm tra mới tránh được thảm họa lớn","Nhận bưu kiện từ ngày mai, bạn có dám mở không vậy bạn ơi này?"),
(507,"Thang Máy Đi Xuống Tầng Âm","LUẬT: Thang máy không bao giờ được xuống dưới tầng một của chung cư",
 "thang máy chung cư hiện tầng âm ba","Thang máy lao xuống tầng âm ba đỏ rực dù Linh bấm nút khẩn cấp, Nam và Mẹ ôm chặt tay vịn, Ông Tư nhìn bản đồ tòa nhà không có tầng hầm nào.",
 "Nam hoảng loạn bấm mọi nút, thang càng lao nhanh qua khoảng tối lạnh lẽo đáng sợ vô cùng",
 "Cả nhà giữ chặt nhau, Linh kéo cần gạt đưa thang quay lên, đối diện nỗi sợ cũ",
 "người bảo trì mắc kẹt trong tầng âm","thang máy trở lại tầng một, bảng số tắt hẳn, cả nhà bước ra sảnh sáng thở phào",
 "tầng âm xuất hiện từ ký ức đau buồn, đối diện nỗi sợ mới quay lên được mặt đất","Thang máy xuống tầng âm, bạn bấm nút nào đầu tiên vậy bạn ơi này?"),
(508,"Khu Vườn Ăn Ký Ức","LUẬT: Không ai được hái hoa trong vườn ký ức, hái là mất kỷ niệm",
 "bông hoa phát sáng trong khu vườn","Bông hoa trong vườn hiện khuôn mặt Nam phát sáng, dây leo trườn tới phát giọng nói quá khứ, Linh và Mẹ kéo cậu lùi lại, Ông Tư nghiêm nghị cảnh báo luôn rồi đấy các con.",
 "Nam chạm vào bông hoa chứa ký ức gia đình, đầu đau nhói quên mất buổi chiều hạnh phúc",
 "Cả nhà không hái hoa, kể lại kỷ niệm cho nhau nghe, rời vườn trước khi trời tối",
 "ký ức của người dân thị trấn nhỏ","khu vườn yên tĩnh hoa nở dịu dàng, ký ức gia đình nguyên vẹn, cả nhà nắm tay về",
 "hoa vườn ăn ký ức người hái, giữ kỷ niệm bằng cách kể cho nhau nghe mỗi ngày","Kỷ niệm nào bạn muốn giữ mãi không quên vậy bạn ơi này nhé mọi người?"),
(509,"Chiếc Đồng Hồ Chỉ Chạy Khi Nhớ Ơn","LUẬT: Đồng hồ chỉ chạy khi nhớ ơn người đã giúp mình hôm nay",
 "chiếc đồng hồ treo tường đứng yên","Đồng hồ nhà Nam đứng yên cả buổi sáng dù pin còn đầy, Linh và Mẹ đi học đi làm đều trễ, Ông Tư nhìn kim giây bất động lắc đầu luôn rồi đấy các con.",
 "Nam trách đồng hồ hỏng, đập mạnh vào vỏ làm kim rơi xuống, cả nhà càng thêm rối loạn",
 "Nam nhớ ơn Mẹ nấu cơm, Linh nhắc bài, Ông Tư sửa xe, nói lời cảm ơn thật lòng",
 "bác hàng xóm giúp sửa mái nhà dột","đồng hồ chạy lại tích tắc vui tai, cả nhà đúng giờ, bữa cơm ấm áp tiếng cười",
 "đồng hồ đứng vì quên ơn, nhớ điều tốt người khác làm mới thấy thời gian quý","Hôm nay bạn cần cảm ơn ai nhất vậy bạn ơi này nhé mọi người thân?"),
(510,"Cánh Cửa Chỉ Mở Khi Nhường Nhau","LUẬT: Cửa chỉ mở khi nhường nhau đi trước, chen lấn cửa càng khép chặt",
 "cánh cửa gỗ lớn ở cổng trường","Cổng trường khép chặt khi học sinh chen lấn xô đẩy nhau, Nam và Linh bị kẹt giữa đám đông, Mẹ và Ông Tư nhìn cánh cửa gỗ rung lên luôn rồi đấy các con.",
 "Nam chen lên trước giành đường, cửa khép chặt hơn làm mọi người ngã dúi dụi vào nhau",
 "Nam nhường bạn nhỏ đi trước, Linh xếp hàng ngay ngắn, cửa mở rộng đón mọi người vào",
 "em học sinh nhỏ bị kẹt sau cổng","cổng trường mở toang nắng ấm tràn vào, học sinh vào lớp vui vẻ không ai bị ngã",
 "cửa khép vì chen lấn giành trước, nhường nhau một bước mới cùng qua được hết","Việc gì bạn sẵn sàng nhường người khác hôm nay vậy bạn ơi này nhé?"),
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
