#!/usr/bin/env python3
import json, os, re, unicodedata
SRC='/home/hatch/workspace/agents/7ad66488-982a-4024-8ce5-77a10ef9fcd8/subagent-output/910d16ec-206f-4184-8c0f-2812ca563043-context-08b09fc0845f.txt'
ROOT=os.path.dirname(os.path.abspath(__file__))
POS=[(-1.5,-1.7,0.3),(0.0,-2.0,0.0),(1.5,-1.9,-0.3),(0.0,-3.8,0.0)]
ENV={'phòng khách':'living_room','hành lang':'hallway','cửa nhà':'house_front','lớp học':'classroom','phố':'street_day','chợ':'market','bến xe':'bus_stop','phòng ngủ':'bedroom','siêu thị':'supermarket','tháp đồng hồ':'clock_tower','rừng':'forest'}
WHO={'Nam':'nam','Linh':'linh','Mẹ':'me','Ông Tư':'ongTu'}
FILL=["Ở Mười Ba, không có gì miễn phí.","Tiếng chuông xa vang lên lạnh lẽo.","Cả nhà nhìn nhau, lặng đi.","Gió lạ thổi qua thị trấn.","Đồng hồ vẫn chạy từng giây.","Không ai dám nói trước.","Họ quyết không bỏ nhau lại.","Bóng người kéo dài trên nền.","Nỗi sợ không gọi thành tên.","Câu chuyện chưa dừng ở đó."]
def slugify(s):
 s=unicodedata.normalize('NFD',s.lower().replace('đ','d'))
 s=''.join(c for c in s if unicodedata.category(c)!='Mn')
 return re.sub(r'[^a-z0-9]+','-',s).strip('-')
text=open(SRC).read()
eps=re.split(r'\n# TẬP (\d+): ([^\n]+)\n',text)[1:]
assert len(eps)==30, len(eps)
for k in range(0,30,3):
 eid,title,body=eps[k],eps[k+1].title(),eps[k+2]
 slug=f"{eid}_{slugify(title)}"
 rm=re.search(r'Luật mới: ([^\n]+)',body)
 rule='LUẬT: '+(rm.group(1).strip()[:80] if rm else title)
 scenes=[]
 for m in re.finditer(r'^Cảnh (\d+) \| \d+s \| ([^|]+?) \| ([^|]+?) \| ([^\n]+)',body,re.M):
  idx=int(m.group(1)); loc=m.group(2).strip(); chars_raw=m.group(3).strip(); narr=m.group(4).strip()
  env=ENV.get(loc.lower(),'street_day')
  chars=[]
  for cm in re.finditer(r'(Ông Tư|Nam|Linh|Mẹ) \((\w+)\)',chars_raw):
   who=WHO[cm.group(1)]; expr=cm.group(2); i=len(chars)
   x,z,ry=POS[i%4]
   act='point' if idx%4==1 and i==0 else 'wave' if idx%7==0 and i==0 else 'idle'
   c={"who":who,"x":x,"z":z,"ry":ry,"expr":expr,"action":act}
   if act in ("point","wave"): c.update(at=0.25,span=0.5)
   chars.append(c)
  if not chars: chars=[{"who":"nam","x":-1.15,"z":-1.7,"ry":0.3,"expr":"neutral","action":"idle"}]
  if len(narr)<105: narr=narr.rstrip()+ ' ' + FILL[(idx+int(eid))%len(FILL)]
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
