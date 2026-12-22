#!/usr/bin/env python3
import json, os, re, unicodedata
SRC='/home/hatch/workspace/agents/7ad66488-982a-4024-8ce5-77a10ef9fcd8/subagent-output/459839f1-91aa-47df-a0e0-5e1b943509ad-context-68f973eebd23.txt'
ROOT=os.path.dirname(os.path.abspath(__file__))
POS=[(-1.15,-1.7,0.3),(1.2,-1.9,-0.3),(0.0,-3.6,0.0)]
ENV={'bến xe':'bus_stop','phố ngày':'street_day','chợ':'market','cửa nhà':'house_front','hành lang':'hallway','phố hoàng hôn':'street_sunset','phố đêm':'street_night','phòng khách':'living_room','phòng ngủ':'bedroom','tháp đồng hồ':'clock_tower','lớp học':'classroom','siêu thị':'supermarket','rừng':'forest','trường':'school_hall','thang máy':'elevator','phòng tắm':'bathroom'}
def slugify(s):
 s=unicodedata.normalize('NFD',s.lower().replace('đ','d'))
 s=''.join(c for c in s if unicodedata.category(c)!='Mn')
 return re.sub(r'[^a-z0-9]+','-',s).strip('-')
def clean(t):
 for a,b in [('Minh','Nam'),('Lan','Linh'),('Mina','Linh')]:
  t=re.sub(rf'\b{a}\b',b,t)
 return re.sub(r'\s+',' ',t).strip(' “”"')
def char(who,expr,action,i,job=None):
 x,z,ry=POS[i%3]; c={"who":who,"x":x,"z":z,"ry":ry,"expr":expr,"action":action}
 if job:c["job"]=job
 if action in ("point","wave","knock"):c.update(at=0.25,span=0.5)
 elif action=="appear":c["at"]=0.45
 elif action=="vanish":c["at"]=0.6
 return c
text=open(SRC).read()
eps=re.split(r'\nTẬP (\d+) – ([^\n]+)\n',text)[1:]
EXPRS={'shock','cry','laugh','love','smile','scared','grin','blank','sad','angry','smug','neutral'}
for k in range(0,len(eps),3):
 eid,title,body=eps[k],eps[k+1].title(),eps[k+2]
 slug=f"{eid}_{slugify(title)}"; scenes=[]
 rule_m=re.search(r'Luật của tập: ([^\n]+)',body)
 rule='LUẬT: '+(rule_m.group(1).strip()[:70] if rule_m else 'LUẬT KỲ LẠ Ở MƯỜI BA')
 blocks=re.split(r'\nCảnh (\d+) – [^\n]+\n',body)[1:]
 assert len(blocks)==40,(eid,len(blocks)//2)
 for j in range(0,40,2):
  idx=int(blocks[j]); line=blocks[j+1].strip().split('\n')[0]
  def get(pre,nexts):
   m=re.search(rf'{pre}: (.*?)(?=\.? (?:{"|".join(nexts)}):|\.$|$)',line)
   return m.group(1).strip().rstrip('.') if m else ''
  loc=get('Địa điểm',['Nhân vật']); chars_raw=get('Nhân vật',['Thoại'])
  thoai=clean(get('Thoại',['Biểu cảm'])); expr_raw=get('Biểu cảm',['Hành động'])
  action_raw=clean(get('Hành động',['Chữ trên màn hình']))
  screen=clean(get('Chữ trên màn hình',['Hiệu ứng'])); fx=clean(get('Hiệu ứng',[]))
  env=next((v for kk,v in ENV.items() if loc.lower().startswith(kk)),'street_day')
  narr=f"{thoai} {action_raw}" if action_raw else thoai
  if not narr.endswith(('.','!','?','”')): narr+='.'
  if len(narr)>125:
   cut=narr[:125].rsplit(' ',1)[0].rstrip(',;:')
   narr=cut+'.'
  if len(narr)<95 and fx: narr+=f" {fx[0].upper()+fx[1:]}."
  if len(narr)>135: narr=narr[:135].rsplit(' ',1)[0].rstrip(',;:')+'.'
  if len(narr)<95: narr+=" Ở Mười Ba, không có gì miễn phí."
  exprs=[e for e in re.findall(r'[a-z]+',expr_raw) if e in EXPRS] or ['neutral']
  low=chars_raw.lower()
  chars=[]
  # main: Nam if Minh/Nam, else Linh
  if 'minh' in low or 'nam' in low: chars.append(char('nam',exprs[0],'point' if idx%4==1 else 'idle',0))
  else: chars.append(char('linh',exprs[0],'point' if idx%4==1 else 'idle',0))
  if 'lan' in low or 'linh' in low:
   if chars[0]['who']!='linh': chars.append(char('linh',exprs[1] if len(exprs)>1 else 'neutral','idle',1))
  if len(chars)<3 and ('mẹ' in low):
   chars.append(char('me',exprs[min(len(chars),len(exprs)-1)],'idle',len(chars)))
  if len(chars)<3 and any(w in low for w in ('bà','ông','cụ')):
   chars.append(char('ongTu',exprs[min(len(chars),len(exprs)-1)],'point',len(chars)))
  if len(chars)<3 and any(w in low for w in ('bố','hàng xóm','cô','thầy','tài xế','nhân viên','người','bạn','bé','khách','dân','anh','chị','em','chú','bác','học sinh','bảo vệ','cảnh sát','bác sĩ','đầu bếp','nông dân')):
   job='vendor' if 'bán' in low or 'chợ' in loc else 'teacher' if 'cô giáo' in low or 'thầy' in low else 'student' if 'bạn' in low or 'học sinh' in low else 'guard' if 'bảo vệ' in low or 'gác' in low else 'doctor' if 'bác sĩ' in low else 'chef' if 'đầu bếp' in low else 'farmer' if 'nông dân' in low else None
   chars.append(char('npc',exprs[min(len(chars),len(exprs)-1)],'idle',len(chars),job))
  if len(chars)==1:
   chars.append(char('linh' if chars[0]['who']=='nam' else 'nam','shock' if idx<15 else 'smile','idle',1))
  sc={"id":f"s{idx:02d}","env":env,"narration":narr,"subtitle":screen.title() if screen else thoai[:40],
      "chars":chars[:3],"autoShots":True,"shotLen":1.6,"pad":0.6,
      "sfx":[{"name":'sting' if idx in (1,3,17,18) else 'whoosh' if idx%3==0 else 'ding',"at_frac":0.55}]}
  if env in ('market','street_day','street_sunset','supermarket','bus_stop'): sc["props"]={"crowd":6}
  if env=='forest': sc["props"]={"weather":"fog"}
  if idx==1: sc["ruleCard"]=rule
  scenes.append(sc)
 ep={"id":eid,"slug":slug,"title":title,"hook":scenes[0]["subtitle"].upper(),"rule":rule,"scenes":scenes}
 json.dump(ep,open(os.path.join(ROOT,'episodes',f'{eid}.json'),'w'),ensure_ascii=False,indent=1)
 md=[f"# {eid} — {title}\n\n- Slug: `{slug}`\n- Hook: {ep['hook']}\n- Luật: {rule}\n- Số cảnh: 20\n"]
 for i,sc in enumerate(scenes,1):
  md.append(f"\n## Cảnh {i} — {sc['env']}\n- Nhân vật: "+", ".join(f"{c['who']}({c['expr']}/{c['action']})" for c in sc['chars'])+f"\n- Thoại: {sc['narration']}\n- Phụ đề: {sc['subtitle']}\n")
 os.makedirs("/home/hatch/workspace/youtube-roblox/Scripts_Archive",exist_ok=True)
 open(f"/home/hatch/workspace/youtube-roblox/Scripts_Archive/{slug}.md",'w').write(''.join(md))
 print(eid,slug,sum(len(s['narration']) for s in scenes))
