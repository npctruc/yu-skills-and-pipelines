#!/usr/bin/env python3
import json, os, re, unicodedata
SRC='/home/hatch/workspace/agents/7ad66488-982a-4024-8ce5-77a10ef9fcd8/subagent-output/ee5e1521-ba61-4f11-93d9-7ceaa1c1a3f9-context-736539c00996.txt'
ROOT=os.path.dirname(os.path.abspath(__file__))
POS=[(-1.15,-1.7,0.3),(1.2,-1.9,-0.3),(0.0,-3.6,0.0)]
ENV={'bến xe':'bus_stop','phố':'street_day','chợ':'market','cửa nhà':'house_front','hành lang':'hallway','phòng khách':'living_room','phòng ngủ':'bedroom','tháp đồng hồ':'clock_tower','lớp học':'classroom','siêu thị':'supermarket','rừng':'forest'}
WHO={'nam':'nam','linh':'linh','mẹ':'me','ông tư':'ongTu'}
EXPRS={'shock','cry','laugh','love','smile','scared','grin','blank','sad','angry','smug','neutral'}
def slugify(s):
 s=unicodedata.normalize('NFD',s.lower().replace('đ','d'))
 s=''.join(c for c in s if unicodedata.category(c)!='Mn')
 return re.sub(r'[^a-z0-9]+','-',s).strip('-')
def clean(t): return re.sub(r'\s+',' ',t).strip(' “”"')
def char(who,expr,action,i):
 x,z,ry=POS[i%3]; c={"who":who,"x":x,"z":z,"ry":ry,"expr":expr if expr in EXPRS else 'neutral',"action":action}
 if action in ("point","wave","knock"): c.update(at=0.25,span=0.5)
 return c
text=open(SRC).read()
eps=re.split(r'\nTẬP (0\d\d) — ([^—\n]+)— 150s\n',text)[1:]
assert len(eps)==30, len(eps)
for k in range(0,30,3):
 eid,title,body=eps[k],clean(eps[k+1]).title(),eps[k+2]
 slug=f"{eid}_{slugify(title)}"; scenes=[]
 rule_m=re.search(r'Luật mới: ([^\n]+)',body)
 rule='LUẬT: '+(rule_m.group(1).strip()[:70] if rule_m else 'LUẬT KỲ LẠ Ở MƯỜI BA')
 lines=[l for l in body.splitlines() if re.match(r'Cảnh \d+ \|',l)]
 assert len(lines)==20,(eid,len(lines))
 for line in lines:
  idx=int(re.match(r'Cảnh (\d+) \|',line).group(1))
  parts={}
  for seg in line.split(' | ')[1:]:
   if ': ' in seg:
    key,val=seg.split(': ',1); parts[key.strip()]=val.strip()
  loc=clean(parts.get('Địa điểm','phố')).lower()
  env=ENV.get(loc,'street_day')
  thoai=clean(parts.get('Thoại','')); action_raw=clean(parts.get('Hành động',''))
  screen=clean(parts.get('Chữ màn hình','')); fx=clean(parts.get('Hiệu ứng',''))
  narr=f"{thoai} {action_raw}".strip()
  if not narr.endswith(('.','!','?','”')): narr+='.'
  if len(narr)<105 and fx:
   narr+=f" {fx[0].upper()+fx[1:]}" + ('' if fx.endswith('.') else '.')
  # expr map by name
  expr_map={}
  for name,expr in re.findall(r'([^,=]+)=([a-z]+)',parts.get('Biểu cảm','')):
   expr_map[clean(name).lower()]=expr
  names=[clean(n) for n in parts.get('Nhân vật','Nam tóc xanh, Linh tóc hồng').split(',')]
  chars=[]; seen=set()
  for n in names:
   key='ông tư' if 'ông tư' in n.lower() else 'mẹ' if n.lower().startswith('mẹ') else 'nam' if n.lower().startswith('nam') else 'linh' if n.lower().startswith('linh') else None
   if not key or WHO[key] in seen: continue
   seen.add(WHO[key])
   chars.append(char(WHO[key],expr_map.get(key,'neutral'),'point' if (len(chars)==0 and idx%4==1) else 'idle',len(chars)))
  chars=chars[:3]
  if len(chars)==1:
   chars.append(char('linh' if chars[0]['who']=='nam' else 'nam','shock' if idx<15 else 'smile','idle',1))
  sc={"id":f"s{idx:02d}","env":env,"narration":narr,"subtitle":screen.title() if screen else thoai[:40],
      "chars":chars,"autoShots":True,"shotLen":1.6,"pad":0.6,
      "sfx":[{"name":'sting' if idx in (1,3,17,18) else 'whoosh' if idx%3==0 else 'ding',"at_frac":0.55}]}
  if env in ('market','street_day','supermarket','bus_stop'): sc["props"]={"crowd":6}
  if env=='forest': sc["props"]={"weather":"fog"}
  if idx==1: sc["ruleCard"]=rule
  scenes.append(sc)
 ep={"id":eid,"slug":slug,"title":title,"hook":scenes[0]["subtitle"].upper(),"rule":rule,"scenes":scenes}
 json.dump(ep,open(os.path.join(ROOT,'episodes',f'{eid}.json'),'w'),ensure_ascii=False,indent=1)
 md=[f"# {eid} — {title}\n\n- Slug: `{slug}`\n- Hook: {ep['hook']}\n- Luật: {rule}\n- Số cảnh: 20\n"]
 for i,(sc,line) in enumerate(zip(scenes,lines),1):
  md.append(f"\n## Cảnh {i} — {sc['env']}\n- Nhân vật: "+",".join(f" {c['who']}({c['expr']}/{c['action']})" for c in sc['chars'])+f"\n- Thoại: {sc['narration']}\n- Phụ đề: {sc['subtitle']}\n- Gốc: {line}\n")
 os.makedirs("/home/hatch/workspace/youtube-roblox/Scripts_Archive",exist_ok=True)
 open(f"/home/hatch/workspace/youtube-roblox/Scripts_Archive/{slug}.md",'w').write(''.join(md))
 print(eid,slug,sum(len(s['narration']) for s in scenes))
