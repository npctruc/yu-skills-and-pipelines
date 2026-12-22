#!/usr/bin/env python3
# Convert 471-480 Roloc (471-476 titles ChatGPT, 477-480 tu tao)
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
(471,"Khi Bánh Xe Biến Thành Hình Vuông","LUẬT: Bánh xe gặp nắng gắt thành vuông, đi trong bóng râm mới tròn lại",
 "chiếc xe đạp bánh vuông giữa chợ nắng","Xe đạp của Nam nảy dựng giữa chợ vì hai bánh tròn bỗng biến thành hình vuông dưới nắng gắt, Linh và Mẹ vội đỡ hàng hóa văng khắp mặt đường nóng bỏng luôn rồi đấy.",
 "Nam cố đạp xe qua đoạn nắng gắt cho nhanh, bánh vuông nảy tưng tưng làm hàng hóa rơi vỡ khắp nơi",
 "Nam đi đường rợp bóng cây, tưới ẩm vệt bánh xe, chậm mà chắc đến nơi an toàn",
 "bà cụ bán rau giữa chợ nắng","bánh xe tròn lại lăn êm dưới bóng cây, xe cứu thương qua quảng trường an toàn, cả chợ vỗ tay",
 "bánh vuông không lăn được, chọn đường mát và đi chậm mới đến nơi an toàn được","Bánh xe thành vuông dưới nắng, bạn sẽ đi đường nào vậy bạn ơi?"),
(472,"Bậc Thang Lò Xo","LUẬT: Bậc thang bật như lò xo, bước nhẹ nắm tay nhau mới xuống được",
 "cầu thang lò xo trong chung cư cũ","Nam đặt chân lên bậc thang đầu tiên đã bị bật vọt lên trần nhà, Linh và Mẹ hoảng hốt đỡ cậu rơi xuống ghế sofa, Ông Tư nhìn cầu thang rung bần bật luôn rồi.",
 "Nam nhảy vội xuống cầu thang cho nhanh, bị bật tung lên cao suýt va vào lan can nguy hiểm",
 "Nam bước nhẹ từng bậc, trải ván làm đường dốc, nắm tay mọi người xuống chậm rãi an toàn",
 "cụ già mắc kẹt trên tầng ba","cả tòa nhà xuống đất an toàn không ai bị thương, cầu thang lò xo yên tĩnh trở lại như cũ",
 "thang lò xo càng vội càng bật cao, bước nhẹ và giúp nhau mới xuống được an toàn","Cầu thang nhà bạn thành lò xo, bạn sẽ xuống thế nào vậy bạn?"),
(473,"Khung Cửa Sổ Đổi Chiều","LUẬT: Nhìn qua cửa sổ chuyển động đảo ngược, nhắm mắt nghe hướng dẫn mới đúng",
 "khung cửa sổ kính lớn nhìn ra phố","Xe cứu hỏa lao ngược về phía đám đông dù tài xế đánh lái tránh, Nam và Linh vội kéo mọi người lùi lại, Mẹ và Ông Tư nhìn phố xá hỗn loạn luôn rồi đấy các con.",
 "Nam chạy sang trái tránh xe nhưng người lại lao sang phải, suýt va vào quầy hàng giữa phố đông",
 "Nam nhắm mắt nghe Linh hướng dẫn, che kín cửa sổ, đi theo vạch kẻ đường an toàn",
 "đoàn học sinh mắc kẹt giữa ngã tư","xe chở học sinh rời ngã tư an toàn, con phố trở lại bình thường, ai cũng thở phào nhẹ nhõm",
 "chuyển động đảo ngược càng hoảng càng sai, bình tĩnh nghe nhau mới đi đúng hướng được","Mọi chuyển động bị đảo ngược, bạn sẽ đi lại thế nào vậy bạn ơi?"),
(474,"Sợi Dây Thanh Sắt","LUẬT: Dây cứng như thanh sắt, nhiều người cùng thổi hơi ấm mới mềm lại",
 "sợi dây neo thuyền cứng như sắt","Thuyền neo ở bến bị sợi dây cứng như thanh sắt kéo nghiêng hẳn một bên, Nam và Linh giữ chặt lan can, Mẹ và Ông Tư nhìn dây điện dây thừng thẳng cứng khắp phố.",
 "Nam cố kéo sợi dây cứng một mình, dây bật ngược suýt quật trúng người đi đường gần đó luôn",
 "Cả xóm đứng dọc sợi dây cùng thổi hơi ấm một nhịp, dây mềm dần cong xuống như cũ",
 "hành khách trên chiếc thuyền ở bến","thuyền cập bến an toàn trong tiếng reo hò, mọi sợi dây trong phố mềm mại trở lại như xưa",
 "dây sắt một người không bẻ nổi, nhiều người cùng góp hơi ấm mới mềm lại được","Mọi sợi dây cứng như sắt, bạn sẽ xử lý thế nào vậy bạn ơi?"),
(475,"Mặt Sàn Mất Ma Sát","LUẬT: Sàn trơn như băng mất ma sát, rắc cát trải thảm thô mới bám được",
 "mặt sàn siêu thị trơn như băng","Nam bước vào siêu thị đã trượt dài va vào quầy hàng, Linh và Mẹ loạng choạng không đứng vững, Ông Tư rắc cát xuống sàn mới thấy giày bám chắc lại được luôn rồi đấy.",
 "Nam chạy vội trên sàn trơn, ngã nhào làm hàng hóa rơi vỡ, xe đẩy trượt khắp lối đi luôn",
 "Nam rắc cát thành vệt dài, trải thảm thô làm lối đi, dìu mọi người ra ngoài chậm rãi",
 "cụ già và em bé trong siêu thị","mọi khách hàng rời siêu thị an toàn, mặt sàn có ma sát trở lại, ai cũng nhẹ nhõm",
 "sàn trơn càng chạy càng ngã, đi chậm trên đường cát mới đứng vững được an toàn","Mọi mặt sàn trơn như băng, bạn sẽ đi lại thế nào vậy bạn?"),
(476,"Gương Tương Lai","LUẬT: Gương cho thấy mười giây sau, đổi quyết định thì tương lai đổi theo",
 "chiếc gương lớn trong phòng khách","Chiếc bình quý vỡ tung trước mắt Nam, nhưng trong gương hình ảnh ấy đã hiện từ mười giây trước, Linh và Mẹ sững sờ nhìn gương phản chiếu điều chưa hề xảy ra luôn rồi đấy.",
 "Nam hoảng loạn làm theo đúng hình trong gương, càng cố tránh càng gây ra va chạm nguy hiểm hơn",
 "Nam bình tĩnh đổi quyết định, dùng gương cảnh báo nguy hiểm cho mọi người kịp tránh xa an toàn",
 "em bé sắp chạy ra lòng đường","em bé được giữ lại kịp lúc, ngã tư an toàn, gương hiện cảnh mọi người mỉm cười nhẹ nhõm",
 "gương thấy trước mười giây, bình tĩnh đổi lựa chọn thì tương lai cũng đổi theo mình","Gương cho thấy mười giây sau, bạn có dám nhìn không vậy bạn ơi?"),
(477,"Hạt Giống Chỉ Nảy Khi Được Chờ Đợi","LUẬT: Hạt giống chỉ nảy mầm khi được chờ đợi kiên nhẫn mỗi ngày",
 "chậu hạt giống nhỏ bên cửa sổ","Linh gieo hạt giống lạ bên cửa sổ, ngày nào cũng đào lên xem đã nảy chưa, Nam và Mẹ nhìn chậu đất trống trơn, Ông Tư lắc đầu bảo cháu nóng vội quá rồi đấy.",
 "Linh đào hạt lên kiểm tra mỗi ngày, tưới nước quá nhiều làm hạt giống úng hỏng dần mất",
 "Linh tưới vừa đủ, để chậu nơi nắng ấm, kiên nhẫn chờ đợi và ghi nhật ký mỗi ngày",
 "chậu cây nhỏ của chính Linh","mầm xanh đội đất vươn lên nở hoa vàng rực, Linh reo vui, cả nhà chụp ảnh kỷ niệm luôn",
 "hạt giống không nảy vì nóng vội, kiên nhẫn chăm sóc mỗi ngày mới thấy mầm xanh","Điều gì bạn đang nóng vội chờ đợi kết quả vậy bạn ơi này nhé?"),
(478,"Chiếc Cầu Chỉ Vững Khi Đi Chậm Lại","LUẬT: Cầu chỉ vững khi đi chậm, chạy vội cầu sẽ rung lắc dữ dội",
 "chiếc cầu gỗ nhỏ qua con suối","Nam chạy vội qua cầu gỗ, cả cây cầu rung lắc dữ dội suýt hất cậu xuống suối, Linh và Mẹ hoảng hốt gọi cậu dừng lại, Ông Tư đứng đầu cầu nghiêm nghị nhìn cháu.",
 "Nam chạy đua qua cầu cho nhanh, cầu rung mạnh làm đồ đạc trên tay rơi xuống suối hết",
 "Nam đi chậm từng bước, nắm lan can, nhường người già qua trước rồi mới bước tiếp",
 "bà cụ gánh rau qua cầu nhỏ","cầu gỗ vững chãi như đá, mọi người qua suối an toàn, nước suối trong veo cá bơi tung tăng",
 "cầu rung vì bước vội, đi chậm và nhường nhau mới qua được bờ bên kia","Việc gì bạn cần đi chậm lại để vững vàng hơn vậy bạn ơi này?"),
(479,"Bức Tường Chỉ Mở Khi Nói Lời Thật","LUẬT: Tường chỉ mở lối khi nói lời thật lòng, nói dối tường càng dày",
 "bức tường gạch chặn cuối hành lang","Hành lang nhà bỗng bị bức tường gạch chặn kín lối ra, Nam nói dối là mình không sợ, tường càng dày thêm, Linh và Mẹ nhìn nhau lo lắng vô cùng luôn rồi đấy.",
 "Nam giấu lỗi làm vỡ đồ, nói dối quanh co làm bức tường dày thêm chặn kín cả nhà",
 "Nam thú nhận lỗi thật lòng, xin lỗi Mẹ và Linh, bức tường nứt ra mở lối sáng",
 "sự tin tưởng của cả gia đình nhỏ","bức tường tan thành cánh cửa hoa, cả nhà bước ra sân nắng ấm ôm nhau cười vui",
 "tường dày vì lời nói dối, nói thật lòng mới mở được lối đi cho cả nhà","Lời thật nào bạn cần nói ra ngay hôm nay vậy bạn ơi này nhé?"),
(480,"Ngày Thành Phố Học Cách Lắng Nghe","LUẬT: Thành phố chỉ yên bình khi mọi người thật sự lắng nghe nhau",
 "quảng trường tháp đồng hồ giữa phố","Quảng trường Roloc ồn ào tiếng cãi nhau, chuông tháp đồng hồ gõ loạn nhịp không ngừng, Nam và Linh bịt tai, Mẹ và Ông Tư nhìn mọi người nói mà không ai nghe ai.",
 "Nam cắt lời Linh liên tục, cả nhà ai cũng nói to hơn, chuyện nhỏ thành cãi nhau lớn",
 "Cả nhà ngồi vòng tròn lắng nghe từng người nói hết, không cắt lời, hiểu nhau thật lòng",
 "hàng xóm đang giận nhau ở quảng trường","chuông tháp gõ nhịp êm dịu, quảng trường yên bình tiếng cười, mọi người bắt tay làm hòa nhau",
 "thành phố ồn vì không ai lắng nghe, nghe nhau thật lòng mới yên bình trở lại được","Người nào bạn cần lắng nghe thật kỹ hôm nay vậy bạn ơi này nhé?"),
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
