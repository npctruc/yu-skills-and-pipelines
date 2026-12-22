#!/usr/bin/env python3
import json, os, re, unicodedata
SRC='/home/hatch/workspace/agents/7ad66488-982a-4024-8ce5-77a10ef9fcd8/subagent-output/06e943b8-b9c2-48f9-91f3-bb5fa63b8359-context-0e8c8e0de02e.txt'
ROOT=os.path.dirname(os.path.abspath(__file__))
POS=[(-1.5,-1.7,0.3),(0.0,-2.0,0.0),(1.5,-1.9,-0.3),(0.0,-3.8,0.0)]
ENV={'Nhà bếp':'living_room','Phòng khách':'living_room','Sân nhà':'house_front','Cổng nhà':'house_front',
'Chợ Roloc':'market','Tiệm tạp hóa':'supermarket','Bến xe Roloc':'bus_stop','Đường phố Roloc':'street_day',
'Công viên Roloc':'forest'}
WHO={'Nam':'nam','Linh':'linh','Mẹ':'me','Ông Tư':'ongTu'}
ALL=['nam','linh','me','ongTu']
EXPR=[('cười','laugh'),('hạnh phúc','love'),('ấm áp','love'),('lưu luyến','sad'),('buồn','sad'),
('lo lắng','scared'),('hoảng','scared'),('ngạc nhiên','shock'),('bối rối','shock'),('hụt hẫng','sad'),
('mệt','sad'),('ngượng','smug'),('tinh nghịch','grin'),('thông thái','smug'),('bình thản','neutral'),
('hiền hậu','smile'),('dịu dàng','smile'),('nghiêm túc','neutral'),('háo hức','grin'),('hào hứng','grin'),
('thích thú','laugh'),('vui','smile'),('tò mò','neutral'),('nhanh nhẹn','smile'),('quan tâm','smile')]
FILL=[
"Cả nhà nhìn nhau đầy ngạc nhiên trước luật kỳ lạ hôm nay.",
"Ai cũng tò mò muốn xem chuyện lạ này sẽ đi tới đâu.",
"Nam và Linh liếc nhau, vừa hồi hộp vừa thích thú vô cùng.",
"Cả góc phố xôn xao, người đi đường cũng dừng lại nhìn theo.",
"Ở Mười Ba, không có gì miễn phí, nhưng hôm nay thật ấm áp.",
"Tiếng cười vang lên, vì Roloc hôm nay chẳng giống ngày thường.",
"Cả nhà ngắm nhìn thật kỹ, sợ bỏ lỡ khoảnh khắc kỳ lạ này.",
"Ông Tư mỉm cười, hai đứa trẻ mắt sáng rực đầy háo hức.",
"Mẹ khẽ nhắc cẩn thận, nhưng cũng không giấu được nụ cười.",
"Khoảnh khắc ấy khiến cả nhà gần nhau hơn bao giờ hết.",
]
def slugify(s):
 s=unicodedata.normalize('NFD',s.lower().replace('đ','d'))
 s=''.join(c for c in s if unicodedata.category(c)!='Mn')
 return re.sub(r'[^a-z0-9]+','-',s).strip('-')
def expr_of(raw):
 for k,v in EXPR:
  if k in raw: return v
 return 'smile'
text=open(SRC).read()
parts=re.split(r'\nTập (\d+): ([^\n]+)\n',text)[1:]
assert len(parts)==30, len(parts)
for k in range(0,30,3):
 eid,title,body=parts[k],parts[k+1].strip(),parts[k+2]
 slug=f"{eid}_{slugify(title)}"
 rm=re.search(r'Luật mới: ([^\n]+)',body)
 rule='LUẬT: '+(rm.group(1).strip()[:80] if rm else title)
 scenes=[]; orig=[]
 for m in re.finditer(r'^Cảnh (\d+) \| [^|]+\| (.+?) — (.+?) \(([^)]+)\): (.+?) Thoại: "([^"]*)"',body,re.M):
  idx=int(m.group(1)); loc=m.group(2).strip(); speaker=m.group(3).strip()
  expr=expr_of(m.group(4)); desc=m.group(5).strip(); dial=m.group(6).strip()
  env=ENV.get(loc,'street_day')
  # main char = speaker if in cast, else first cast member mentioned in desc, else Nam
  main=WHO.get(speaker)
  if not main:
   for name,who in WHO.items():
    if name in desc: main=who; break
   else: main='nam'
  # companions: other cast mentioned in desc/dialogue, up to 2; scene 19-20 full family feel
  others=[]
  for name,who in WHO.items():
   if who!=main and name in desc+' '+dial and who not in others: others.append(who)
  if idx>=19:
   for who in ALL:
    if who!=main and who not in others: others.append(who)
  chars=[]
  for i,who in enumerate([main]+others[:3]):
   x,z,ry=POS[i%4]
   act='point' if idx%4==1 and i==0 else 'wave' if idx in (20,) and i==0 else 'idle'
   c={"who":who,"x":x,"z":z,"ry":ry,"expr":expr if i==0 else 'smile',"action":act}
   if act in ("point","wave"): c.update(at=0.25,span=0.5)
   chars.append(c)
  spk_name=speaker if speaker in WHO else 'Giọng lạ'
  narr=f"{desc} {spk_name} nói: {dial}"
  if not narr.endswith(('.', '!', '?')): narr+='.'
  # target ~25-27 words/scene for 140-160s total
  fill=FILL[(idx+int(eid))%len(FILL)]
  if len(narr.split())<23:
   need=25-len(narr.split())
   narr=narr+' '+' '.join(fill.split()[:need]).rstrip('.,')+'.'
  if len(narr.split())>27:
   tail=f"{spk_name} nói: {dial}"
   if not tail.endswith(('.', '!', '?')): tail+='.'
   room=27-len(tail.split())
   head=' '.join(desc.split()[:max(room,6)]).rstrip('.,;')+'.'
   narr=head+' '+tail
  sub=re.split(r'[.:]',desc)[0][:42].strip()
  sc={"id":f"s{idx:02d}","env":env,"narration":narr,"subtitle":sub.title(),
      "chars":chars,"autoShots":True,"shotLen":1.6,"pad":0.5,
      "sfx":[{"name":'sting' if idx in (1,3,17,18) else 'whoosh' if idx%3==0 else 'ding',"at_frac":0.55}]}
  if env in ('market','street_day','supermarket','bus_stop'): sc["props"]={"crowd":6}
  if env=='forest': sc["props"]={"dusk":True}
  if idx==1: sc["ruleCard"]=rule
  scenes.append(sc); orig.append(f"{loc} — {speaker} ({m.group(4)}): {desc} Thoại: \"{dial}\"")
 assert len(scenes)==20,(eid,len(scenes))
 ep={"id":eid,"slug":slug,"title":title,"hook":scenes[0]["subtitle"].upper(),"rule":rule,"scenes":scenes}
 json.dump(ep,open(os.path.join(ROOT,'episodes',f'{eid}.json'),'w'),ensure_ascii=False,indent=1)
 md=[f"# {eid} — {title}\n\n- Slug: `{slug}`\n- Hook: {ep['hook']}\n- Luật: {rule}\n- Số cảnh: 20\n"]
 for i,(sc,o) in enumerate(zip(scenes,orig),1):
  md.append(f"\n## Cảnh {i} — {sc['env']}\n- Nhân vật: "+", ".join(f"{c['who']}({c['expr']}/{c['action']})" for c in sc['chars'])+f"\n- Thoại gốc: {o}\n- Thoại TTS: {sc['narration']}\n- Phụ đề: {sc['subtitle']}\n")
 os.makedirs("/home/hatch/workspace/youtube-roblox/Scripts_Archive",exist_ok=True)
 open(f"/home/hatch/workspace/youtube-roblox/Scripts_Archive/{slug}.md",'w').write(''.join(md))
 words=[len(s['narration'].split()) for s in scenes]
 print(eid,slug,'words/scene',min(words),'-',max(words),'avg',round(sum(words)/20,1))
