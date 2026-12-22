#!/usr/bin/env python3
import json, os, re, unicodedata
SRC='/home/hatch/workspace/agents/7ad66488-982a-4024-8ce5-77a10ef9fcd8/subagent-output/25272068-aaf5-4eb2-9d9a-ae06be1163c1-context-78211b238eba.txt'
ROOT=os.path.dirname(os.path.abspath(__file__))
POS=[(-1.5,-1.7,0.3),(0.0,-2.0,0.0),(1.5,-1.9,-0.3),(0.0,-3.8,0.0)]
ENV={'Nhà':'house_front','Phòng khách':'living_room','Bếp':'living_room','Phòng ngủ':'bedroom',
'Đường phố':'street_day','Công viên':'forest','Siêu thị':'supermarket','Lớp học':'classroom',
'Cầu thang':'hallway','Rạp chiếu phim':'living_room'}
WHO={'Nam':'nam','Linh':'linh','Mẹ':'me','Ông Tư':'ongTu'}
ALL=['nam','linh','me','ongTu']
VALID={'smile','scared','grin','blank','sad','angry','smug','neutral','shock','cry','laugh','love'}
def slugify(s):
 s=unicodedata.normalize('NFD',s.lower().replace('đ','d'))
 s=''.join(c for c in s if unicodedata.category(c)!='Mn')
 return re.sub(r'[^a-z0-9]+','-',s).strip('-')
text=open(SRC).read()
parts=re.split(r'\nTẬP (\d+) – ([^\n]+)\n',text)[1:]
assert len(parts)==30, len(parts)
for k in range(0,30,3):
 eid,title_raw,body=parts[k],parts[k+1].strip(),parts[k+2]
 title=title_raw.title()
 slug=f"{eid}_{slugify(title_raw)}"
 rm=re.search(r'Luật Roloc: ([^\n]+)',body)
 rule='LUẬT: '+(rm.group(1).strip()[:80] if rm else title)
 scenes=[]; orig=[]
 for m in re.finditer(r'^Cảnh (\d+) \| [^|]+\| (.+?) — (.+?): (.+?) Thoại: "([^"]*)"',body,re.M):
  idx=int(m.group(1)); loc=m.group(2).strip(); chars_raw=m.group(3).strip()
  desc=m.group(4).strip(); dial=m.group(5).strip()
  env=ENV.get(loc,'street_day')
  pairs=[(WHO[n],e if e in VALID else 'neutral')
         for n,e in re.findall(r'(Ông Tư|Nam|Linh|Mẹ) \((\w+)\)',chars_raw)]
  seen=set(); pairs=[p for p in pairs if not (p[0] in seen or seen.add(p[0]))]
  if idx>=19:
   for who in ALL:
    if who not in seen: pairs.append((who,'smile')); seen.add(who)
  if not pairs: pairs=[('nam','neutral')]
  chars=[]
  for i,(who,expr) in enumerate(pairs[:4]):
   x,z,ry=POS[i%4]
   act='point' if idx%4==1 and i==0 else 'wave' if idx==20 and i==0 else 'idle'
   c={"who":who,"x":x,"z":z,"ry":ry,"expr":expr,"action":act}
   if act in ("point","wave"): c.update(at=0.25,span=0.5)
   chars.append(c)
  narr=f"{desc} {dial}"
  if not narr.endswith(('.', '!', '?')): narr+='.'
  sub=re.split(r'[.:,]',desc)[0][:42].strip()
  sc={"id":f"s{idx:02d}","env":env,"narration":narr,"subtitle":sub.title(),
      "chars":chars,"autoShots":True,"shotLen":1.6,"pad":0.5,
      "sfx":[{"name":'sting' if idx in (1,3,17,18) else 'whoosh' if idx%3==0 else 'ding',"at_frac":0.55}]}
  if env in ('market','street_day','supermarket','bus_stop'): sc["props"]={"crowd":6}
  if env=='forest': sc["props"]={"dusk":True}
  if idx==1: sc["ruleCard"]=rule
  scenes.append(sc); orig.append(f"{loc} — {chars_raw}: {desc} Thoại: \"{dial}\"")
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
