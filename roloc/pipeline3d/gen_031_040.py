#!/usr/bin/env python3
import json, os, re, unicodedata
SRC='/home/hatch/workspace/agents/7ad66488-982a-4024-8ce5-77a10ef9fcd8/subagent-output/ab49dcc8-ffc2-4218-86be-1d00dc5d1dc3-context-afb06cb0be11.txt'
ROOT=os.path.dirname(os.path.abspath(__file__))
POS=[(-1.15,-1.7,0.3),(1.2,-1.9,-0.3),(0.0,-3.6,0.0)]
ENV={'bến xe':'bus_stop','phố ngày':'street_day','chợ':'market','cửa nhà':'house_front','hành lang':'hallway','phố hoàng hôn':'street_sunset','phố đêm':'street_night','phòng khách':'living_room','phòng ngủ':'bedroom','tháp đồng hồ':'clock_tower','lớp học':'classroom','siêu thị':'supermarket','rừng':'forest'}
def slugify(s):
 s=unicodedata.normalize('NFD',s.lower().replace('đ','d'))
 s=''.join(c for c in s if unicodedata.category(c)!='Mn')
 return re.sub(r'[^a-z0-9]+','-',s).strip('-')
def clean(t):
 t=re.sub('Mina','Linh',t,flags=re.I).replace('MINA','LINH').replace('Mười Ba','Ông Tư')
 t=re.sub(r'\s+',' ',t).strip(' “”"')
 return t
def char(who,expr,action,i,job=None):
 x,z,ry=POS[i%3]; c={"who":who,"x":x,"z":z,"ry":ry,"expr":expr,"action":action}
 if job:c["job"]=job
 if action in ("point","wave","knock"):c.update(at=0.25,span=0.5)
 elif action=="walk":c["x"]=-2.75 if i==0 else 2.9;c.update(toX=x,at=0.05,span=0.7,endRy=ry)
 elif action=="turn":c.update(toRy=2.6,at=0.35,span=0.45)
 elif action=="appear":c["at"]=0.45
 elif action=="vanish":c["at"]=0.6
 elif action in ("back_away","freeze","tremble"):c.update(at=0.3,span=0.5)
 return c
text=open(SRC).read()
eps=re.split(r'\nTẬP (\d+) – ([^\n]+)\n',text)[1:]
EXPRS={'shock','cry','laugh','love','smile','scared','grin','blank','sad','angry','smug','neutral'}
for k in range(0,len(eps),3):
 eid,title,body=eps[k],eps[k+1].title(),eps[k+2]
 slug=f"{eid}_{slugify(title)}"; scenes=[]
 lines=[l for l in body.splitlines() if l.startswith('Cảnh ')]
 assert len(lines)==20,(eid,len(lines))
 rule=''
 for idx,line in enumerate(lines,1):
  parts=[p.strip() for p in line.split(' | ')]
  get=lambda pre: next((p[len(pre):].strip() for p in parts if p.startswith(pre)),'')
  loc=get('Địa điểm:'); chars_raw=get('Nhân vật:'); thoai=clean(get('Thoại:'))
  expr_raw=get('Biểu cảm:'); action_raw=clean(get('Hành động:')); screen=clean(get('Chữ màn hình:')); fx=clean(get('Hiệu ứng:'))
  env=next((v for kk,v in ENV.items() if loc.startswith(kk)),'street_day')
  if idx==3: rule='LUẬT: '+screen.replace('LUẬT ','').split(': ',1)[-1] if screen else 'LUẬT KỲ LẠ Ở MƯỜI BA'
  # narration ~105 chars
  narr=f"{action_raw}. {thoai}" if action_raw else thoai
  if not narr.endswith(('.','!','?','”')): narr+='.'
  if len(narr)<95 and fx: narr+=f" {fx[0].upper()+fx[1:]}."
  if len(narr)<95: narr+=" Nam tóc xanh đứng cạnh Linh, tim đập thình thịch."
  # chars
  exprs=[e for e in re.findall(r'[a-z]+',expr_raw) if e in EXPRS] or ['neutral']
  chars=[char('linh',exprs[0],'point' if idx%4==1 else 'idle',0)]
  low=chars_raw.lower()
  if 'mười ba' in low:
    who='banSao' if any(w in expr_raw for w in ('grin','smug')) and idx not in (3,8) else 'ongTu'
    chars.append(char(who,exprs[1] if len(exprs)>1 else 'neutral','point',1))
  elif 'mẹ' in low: chars.append(char('me',exprs[1] if len(exprs)>1 else 'sad','idle',1))
  elif any(w in low for w in ('bà','ông','cô','tài xế','nhân viên','người bán','dân','khách','mọi người','bạn học','bé','cô bé','bố','nai','cây','bóng')):
    job='vendor' if 'bán' in low or 'chợ' in loc else 'teacher' if 'cô giáo' in low else 'student' if 'bạn học' in low or 'bé' in low else None
    chars.append(char('npc',exprs[1] if len(exprs)>1 else 'neutral','idle',1,job))
  if idx%2==1 or len(chars)==1:
    if len(chars)<3: chars.append(char('nam','shock' if idx<15 else 'smile','idle',len(chars)))
  sc={"id":f"s{idx:02d}","env":env,"narration":narr,"subtitle":screen.title() if screen else thoai[:40],
      "chars":chars,"autoShots":True,"shotLen":1.6,"pad":0.6,
      "sfx":[{"name":'sting' if idx in (1,3,17,18) else 'whoosh' if idx%3==0 else 'ding',"at_frac":0.55}],
      "props":{"crowd":6} if env in ('market','street_day','street_sunset','supermarket','bus_stop') else {}}
  if idx==1: sc["ruleCard"]=rule or 'LUẬT KỲ LẠ Ở MƯỜI BA'
  scenes.append(sc)
 if not rule: rule='LUẬT KỲ LẠ Ở MƯỜI BA'
 scenes[0]["ruleCard"]=rule
 ep={"id":eid,"slug":slug,"title":title,"hook":scenes[0]["subtitle"].upper(),"rule":rule,"scenes":scenes}
 json.dump(ep,open(os.path.join(ROOT,'episodes',f'{eid}.json'),'w'),ensure_ascii=False,indent=1)
 # script md
 md=[f"# {eid} — {title}\n\n- Slug: `{slug}`\n- Hook: {ep['hook']}\n- Luật: {rule}\n- Số cảnh: 20\n"]
 for i,sc in enumerate(scenes,1):
  md.append(f"\n## Cảnh {i} — {sc['env']}\n- Nhân vật: "+", ".join(f"{c['who']}({c['expr']}/{c['action']})" for c in sc['chars'])+f"\n- Thoại: {sc['narration']}\n- Phụ đề: {sc['subtitle']}\n")
 open(f"/home/hatch/workspace/youtube-roblox/Scripts_Archive/{slug}.md",'w').write(''.join(md))
 print(eid,slug,sum(len(s['narration']) for s in scenes))
