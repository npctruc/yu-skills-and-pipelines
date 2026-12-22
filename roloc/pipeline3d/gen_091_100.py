#!/usr/bin/env python3
import json, os, re, unicodedata
SRC='/home/hatch/workspace/agents/7ad66488-982a-4024-8ce5-77a10ef9fcd8/subagent-output/7f2e3add-54fc-4165-b47a-1c31ff111978-context-728f9c8409b3.txt'
ROOT=os.path.dirname(os.path.abspath(__file__))
POS=[(-1.5,-1.7,0.3),(0.0,-2.0,0.0),(1.5,-1.9,-0.3),(0.0,-3.8,0.0)]
ENV={'phòng khách':'living_room','hành lang':'hallway','cửa nhà':'house_front','lớp học':'classroom','phố':'street_day','chợ':'market','bến xe':'bus_stop','phòng ngủ':'bedroom','siêu thị':'supermarket','tháp đồng hồ':'clock_tower','rừng':'forest'}
WHO={'Nam':'nam','Linh':'linh','Mẹ':'me','Ông Tư':'ongTu'}
FILL=["Ở thị trấn Mười Ba, không có gì miễn phí.","Tiếng chuông xa xa vang lên, lạnh đến rợn người.","Cả nhà nhìn nhau, không ai dám nói trước.","Một cơn gió lạ thổi qua, mang theo mùi ký ức cũ.","Đồng hồ vẫn chạy, từng giây nặng như đá.","Không ai biết ngày mai luật sẽ đòi thêm điều gì.","Nhưng lần này, họ quyết không bỏ nhau lại phía sau.","Ánh đèn chập chờn, bóng người kéo dài trên nền nhà.","Trong lòng mỗi người đều có một nỗi sợ không gọi thành tên.","Và câu chuyện của gia đình này vẫn chưa dừng lại ở đó."]
def slugify(s):
 s=unicodedata.normalize('NFD',s.lower().replace('đ','d'))
 s=''.join(c for c in s if unicodedata.category(c)!='Mn')
 return re.sub(r'[^a-z0-9]+','-',s).strip('-')
text=open(SRC).read()
eps=re.split(r'\n## TẬP (\d+): ([^\n]+)\n',text)[1:]
assert len(eps)==30, len(eps)
for k in range(0,30,3):
 eid,title,body=eps[k],eps[k+1].title(),eps[k+2]
 slug=f"{eid}_{slugify(title)}"
 rm=re.search(r'\*\*(?:Luật mới|Luật mở rộng|Luật siết chặt|Hậu quả|Bước ngoặt|Cao trào dâng|Kết mạch):\*\* ([^\n]+)',body)
 rule='LUẬT: '+(rm.group(1).strip()[:80] if rm else 'LUẬT NGƯỜI THÂN')
 scenes=[]
 for m in re.finditer(r'- \*\*Cảnh (\d+) – ([^–]+?) – (.+?) – \d+s:\*\* ([^\n]+)',body):
  idx=int(m.group(1)); loc=m.group(2).strip(); chars_raw=m.group(3).strip(); narr=m.group(4).strip()
  env=ENV.get(loc,'street_day')
  chars=[]
  for cm in re.finditer(r'(Ông Tư|Nam|Linh|Mẹ) \((\w+)\)',chars_raw):
   who=WHO[cm.group(1)]; expr=cm.group(2); i=len(chars)
   x,z,ry=POS[i%4]
   act='point' if idx%4==1 and i==0 else 'wave' if idx%7==0 and i==0 else 'idle'
   c={"who":who,"x":x,"z":z,"ry":ry,"expr":expr,"action":act}
   if act in ("point","wave"): c.update(at=0.25,span=0.5)
   chars.append(c)
  if not chars: chars=[{"who":"nam","x":-1.15,"z":-1.7,"ry":0.3,"expr":"neutral","action":"idle"}]
  if len(narr)<92: narr=narr.rstrip()+ ' ' + FILL[(idx+int(eid))%len(FILL)]
  sub=re.split(r'[.:]',narr)[0][:42].strip()
  sc={"id":f"s{idx:02d}","env":env,"narration":narr,"subtitle":sub.title(),
      "chars":chars,"autoShots":True,"shotLen":1.6,"pad":0.6,
      "sfx":[{"name":'sting' if idx in (1,3,17,18) else 'whoosh' if idx%3==0 else 'ding',"at_frac":0.55}]}
  if env in ('market','street_day','supermarket','bus_stop'): sc["props"]={"crowd":6}
  if env=='forest': sc["props"]={"weather":"fog","dusk":True}
  if env=='clock_tower': sc["props"]={"time":"19:00"}
  if idx==1: sc["ruleCard"]=rule
  scenes.append(sc)
 assert len(scenes)==20,(eid,len(scenes))
 ep={"id":eid,"slug":slug,"title":title,"hook":scenes[0]["subtitle"].upper(),"rule":rule,"scenes":scenes}
 json.dump(ep,open(os.path.join(ROOT,'episodes',f'{eid}.json'),'w'),ensure_ascii=False,indent=1)
 md=[f"# {eid} — {title}\n\n- Slug: `{slug}`\n- Hook: {ep['hook']}\n- Luật: {rule}\n- Số cảnh: 20\n"]
 for i,sc in enumerate(scenes,1):
  md.append(f"\n## Cảnh {i} — {sc['env']}\n- Nhân vật: "+", ".join(f"{c['who']}({c['expr']}/{c['action']})" for c in sc['chars'])+f"\n- Thoại: {sc['narration']}\n- Phụ đề: {sc['subtitle']}\n")
 os.makedirs("/home/hatch/workspace/youtube-roblox/Scripts_Archive",exist_ok=True)
 open(f"/home/hatch/workspace/youtube-roblox/Scripts_Archive/{slug}.md",'w').write(''.join(md))
 print(eid,slug,sum(len(s['narration']) for s in scenes))
