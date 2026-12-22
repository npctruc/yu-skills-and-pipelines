#!/usr/bin/env python3
"""076 v2: literal action + detail + emotion-body congruence, every scene.
Idempotent: rewrites chars/event/detail/shots; narration/TTS untouched."""
import json, os
SRC=os.path.dirname(os.path.abspath(__file__))
p=os.path.join(SRC,'episodes/076.json'); ep=json.load(open(p))
# chars: (who,x,z,ry,expr,action,extra)
C={
1:[('nam',0.55,-1.55,0.45,'proud','touch_mirror',{'talk':True}),('linh',-1.5,-2.0,0.25,'shock','recoil',{})],
2:[('linh',0.55,-1.55,0.45,'scared','back_away',{'talk':True,'dist':1.5}),('nam',-1.6,-2.1,0.2,'confused','headshake',{})],
3:[('ongTu',0.62,-1.5,0.45,'determined','cover_mirror',{'talk':True}),('nam',-1.35,-1.9,0.3,'shock','shockjump',{}),('linh',-2.35,-2.6,0.35,'scared','flail',{})],
4:[('me',0.45,-1.5,0.45,'angry','cover_mirror',{'talk':True}),('nam',1.55,-1.75,0.45,'embarrassed','cover_mirror',{'at':0.12})],
5:[('linh',-2.2,-1.45,1.35,'scared','sneak',{'talk':True,'toX':1.9,'toZ':-1.45,'endRy':0.4}),('nam',-3.1,-2.1,1.35,'scared','sneak',{'toX':1.0,'toZ':-2.1,'endRy':0.3})],
6:[('nam',0.5,-1.55,0.45,'confused','raise_hand',{'talk':True}),('linh',-1.55,-2.0,0.25,'laugh','laugh',{})],
7:[('me',-0.55,-1.5,0.45,'angry','hold_dress',{'talk':True}),('linh',-2.2,-2.2,0.3,'grin','laugh',{})],
8:[('linh',0.55,-1.55,0.45,'angry','point',{'talk':True}),('nam',-1.6,-2.1,0.2,'shock','recoil',{})],
9:[('ongTu',-1.5,-1.7,0.35,'wink','point',{'talk':True}),('nam',0.45,-1.5,-0.9,'scared','turn',{'toRy':-2.6})],
10:[('linh',-0.75,-1.35,0.45,'blank','kneel_look',{'talk':True}),('nam',0.45,-1.45,-0.35,'confused','kneel_look',{'at':0.1})],
11:[('nam',-2.0,-1.5,-1.35,'determined','march',{'talk':True,'toX':-0.2,'toZ':-1.5,'endRy':0.6}),('linh',-3.0,-2.3,0.3,'laugh','laugh',{})],
12:[('me',-0.55,-1.65,0.55,'smile','hug',{'talk':True}),('linh',0.35,-1.75,0.1,'cry','cry',{})],
13:[('ongTu',-1.15,-1.65,0.3,'smug','talk',{'talk':True}),('nam',0.45,-1.9,-0.25,'shock','shockjump',{}),('linh',1.9,-2.5,-0.35,'laugh','cheer',{})],
14:[('nam',0.55,-1.55,0.45,'laugh','laugh',{'talk':True}),('linh',-1.55,-2.0,0.25,'shock','clap',{})],
15:[('linh',-0.35,-1.5,0.35,'love','sing',{'talk':True}),('nam',-1.9,-2.2,0.25,'smile','cheer',{})],
16:[('me',-1.7,-1.8,0.35,'scared','point',{'talk':True}),('nam',-0.35,-1.55,0.15,'blank','back_away',{'dist':1.1}),('linh',0.45,-1.7,-0.1,'blank','back_away',{'dist':1.1}),('ongTu',2.0,-2.4,-0.35,'determined','talk',{'talk':True})],
17:[('nam',-0.55,-1.55,0.45,'grin','point',{'talk':True}),('linh',0.45,-1.7,0.45,'grin','cheer',{'talk':True})],
18:[('linh',-0.7,-1.55,0.4,'laugh','dance',{'talk':True}),('nam',0.55,-1.7,0.2,'laugh','cheer',{}),('me',1.85,-2.4,-0.3,'proud','clap',{}),('ongTu',-2.1,-2.5,0.35,'smile','clap',{'talk':True})],
19:[('nam',0.35,-1.55,0.45,'smile','touch_mirror',{'talk':True}),('linh',-0.95,-1.85,0.45,'smile','nod',{'talk':True})],
20:[('linh',0.35,-1.5,0.45,'grin','point',{'talk':True}),('nam',-1.25,-1.9,0.25,'smile','wave',{})],
}
# event overrides per scene
EV={
1:{'mode':'normal','reflect':{'who':'nam','action':'headshake','expr':'scream','at':0.35},'icons':'star','iconColor':0xffd23e,'burst':True},
2:{'mode':'normal','reflect':{'who':'linh','action':'cry','expr':'cry','at':0.3},'icons':'tear'},
3:{'mode':'cover','coverAt':0.32,'coverEnd':0.8,'clothColor':0x2fa39a,'before':'LUẬT: GƯƠNG NÓI NGƯỢC!','after':'ĐÃ CHE GƯƠNG!','reflect':{'who':'ongTu','action':'talk','expr':'determined'}},
4:{'mode':'cover','coverAt':0.28,'coverEnd':0.82,'clothColor':0xe85e9e,'before':'CHE HẾT GƯƠNG!','after':'PHỦ VẢI XONG!','secondMirror':True,'secondCovered':True,'reflect':{'who':'me','action':'angry','expr':'angry'}},
5:{'mode':'row','reflects':[{'who':'linh','action':'flail','expr':'scared'},{'who':'nam','action':'dizzy','expr':'dizzy'},{'who':'linh','action':'cry','expr':'cry'}]},
6:{'mode':'normal','reflect':{'who':'nam','action':'wave','expr':'grin','at':0.35},'icons':'star','iconColor':0x7fc8f2},
7:{'mode':'dress','reflect':{'who':'me','action':'facepalm','expr':'angry','at':0.35}},
8:{'mode':'normal','reflect':{'who':'linh','action':'heart_hands','expr':'love','at':0.35},'icons':'heart'},
9:{'mode':'busglass','reflect':{'who':'nam','action':'flail','expr':'scared','at':0.35}},
10:{'mode':'lake','reflect':{'who':'linh','action':'headshake','expr':'blank'}},
11:{'mode':'shopwindow','reflect':{'who':'nam','action':'march','expr':'grin','walkDir':-1}},
12:{'mode':'normal','reflect':{'who':'linh','action':'cry','expr':'cry','at':0.3},'icons':'tear'},
13:{'mode':'covered','clothColor':0x7a4a9e,'before':'MẸO: TỰ CHÊ TRƯỚC','after':'GƯƠNG SẼ KHEN!','reflect':{'who':'ongTu','action':'talk','expr':'smug'}},
14:{'mode':'normal','reflect':{'who':'nam','action':'cheer','expr':'proud','at':0.35},'icons':'star','burst':True},
15:{'mode':'normal','reflect':{'who':'linh','action':'clap','expr':'love','at':0.35},'icons':'note','iconColor':0xe85e9e},
16:{'mode':'tower','effect':'grow','reflect':{'who':'nam','action':'flail','expr':'scared','at':0.3},'reflectScale':0.95},
17:{'mode':'tower','effect':'shake','reflect':{'who':'nam','action':'cheer','expr':'grin','at':0.4},'reflectScale':0.95,'burst':True,'icons':'star'},
18:{'mode':'tower','reflect':{'who':'linh','action':'dance','expr':'laugh','at':0.3},'reflectScale':0.95,'confetti':True,'icons':'heart'},
19:{'mode':'normal','reflect':{'who':'nam','action':'nod','expr':'smile','at':0.3},'secondMirror':True,'secondReflect':{'who':'linh','action':'wave','expr':'smile'},'icons':'heart','iconN':6},
20:{'mode':'normal','reflect':{'who':'linh','action':'wave','expr':'wink','at':0.3},'icons':'star','burst':True},
}
DETAIL={
1:['dust','plants','frames','books','rug','lampGlow','windowLight','toys'],
2:['dust','frames','rug','lampGlow','plants'],
3:['streetExtras','ruleBoard','dust'],
4:['dust','plants','frames','books','rug','lampGlow','windowLight'],
5:['priceTags','carts','dust'],
6:['classroomExtras','dust','windowLight'],
7:['marketExtras','dust'],
8:['dust','plants','frames','books','rug','lampGlow','toys'],
9:['streetExtras','busExtras','dust'],
10:['forestExtras','dust'],
11:['streetExtras','dust'],
12:['dust','frames','rug','lampGlow','plants'],
13:['dust','plants','frames','books','rug','lampGlow','idea'],
14:['dust','frames','books','rug','lampGlow','trophy','toys'],
15:['dust','plants','frames','rug','lampGlow','mic','toys'],
16:['towerExtras','streetExtras','dust'],
17:['towerExtras','dust'],
18:['towerExtras','streetExtras','dust'],
19:['dust','plants','frames','books','rug','lampGlow','windowLight'],
20:['dust','plants','frames','rug','lampGlow','toys'],
}
for i,sc in enumerate(ep['scenes'],1):
    sc['chars']=[{'who':w,'x':x,'z':z,'ry':ry,'expr':ex,'action':ac,**extra} for w,x,z,ry,ex,ac,extra in C[i]]
    ev=dict(sc.get('event') or {}); ev.update(EV[i]); ev.setdefault('x',2.05); ev.setdefault('z',-2.15)
    if i in (5,10,11): ev['x']=0.9 if i!=5 else 0.6
    if i==9: ev['x']=1.15
    if i in (16,17,18): ev['x']=2.35
    sc['event']=ev; sc['eventFocus']=[ev['x'],1.7,ev['z']]
    sc['detail']=DETAIL[i]; sc['detailSeed']=17+i*7
    sc['autoShots']=True; sc['shotLen']=0.95; sc['handheld']=True
    if i==13: sc['ideaX']=-1.15
    if i==15: sc['micX']=-0.72
json.dump(ep,open(p,'w'),ensure_ascii=False,indent=1)
print('annotated',len(ep['scenes']))

# --- semantic screen contract + continuity + shot grammar (ChatGPT cải tiến) ---
CONTRACT={
1:('Nam','soi/chạm gương','gương phòng ngủ','tay','tay chạm mặt gương','hình trong gương lắc đầu, bảng đổi XẤU QUÁ','reflection headshake + sign','gương mở, luật bắt đầu'),
2:('Linh','lùi khỏi gương','gương hành lang','—','chân bước lùi','reflection khóc, nước mắt rơi','tear icons + cry reflection','gương vẫn mở'),
3:('Ông Tư','che gương','gương cửa nhà','vải teal','hai tay nắm mép vải kéo xuống','vải phủ kín gương dần','cloth unroll + ĐÃ CHE GƯƠNG','gương cửa nhà ĐÃ CHE'),
4:('Mẹ+Nam','phủ vải','gương phòng khách','vải hồng','bốn tay kéo vải','gương chính + gương phụ đều kín vải','2 cloths covered','gương trong nhà ĐÃ CHE hết'),
5:('Linh+Nam','cúi đầu đi qua','dãy 3 gương siêu thị','—','đầu cúi, bước lén qua','3 reflection méo mó vẫy/khóc','warped row mirrors','gương công cộng không che được'),
6:('Nam','giơ tay phải','gương lớp học','—','tay phải giơ thẳng','reflection giơ tay ngược','mirror wave opposite','luật làm ngược rõ'),
7:('Mẹ','cầm váy hỏi gương','váy + gương chợ','váy hồng','hai tay cầm váy đung đưa','váy xoay, gương rung, bảng XẤU LẮM','dress sway + shake','mẹ giận gương'),
8:('Linh','chỉ gương','gương phòng ngủ','ngón tay','tay chỉ thẳng gương','reflection làm tim, tim bay','heart_hands + hearts','gương yêu luật'),
9:('Nam','quay mặt khỏi kính xe','kính xe buýt','—','đầu/thân quay đi','reflection trong kính vẫy hoảng','bus glass reflection','kính xe cũng là gương'),
10:('Linh+Nam','quỳ nhìn mặt hồ im lặng','mặt hồ','—','gối chạm đất, tay chống','gợn sóng lan, reflection ngược dưới nước','ripples + inverted reflection','im lặng để tránh luật'),
11:('Nam','bước đi bên trái','gương tiệm','—','chân bước trái','reflection bước ngược, mũi tên đảo chiều','arrow flip + walkDir','đi ngược'),
12:('Mẹ','ôm Linh','Linh + gương hành lang','vòng tay','tay ôm quanh người Linh','Linh khóc trong lòng mẹ, nước mắt rơi','hug + tears','gương nói ngược tình cảm'),
13:('Ông Tư','nháy mắt chỉ mẹo','gương đã che vải tím','bóng đèn ý tưởng','tay chỉ + nháy mắt','đèn ý tưởng bật sáng trên đầu','idea bulb pop','gương nhà vẫn che (continuity)'),
14:('Nam','tự chê để được khen','gương phòng ngủ','—','tay vỗ/ cười','reflection ăn mừng, sao vàng + trophy','cheer reflection + stars','mẹo hoạt động'),
15:('Linh','hát với mic','gương + mic','mic','mic sát miệng, thân đung đưa','reflection vỗ tay, nốt nhạc bay','clap reflection + notes','mẹo hoạt động'),
16:('Cả nhà','lùi tránh gương tháp','gương tháp lớn','—','bước lùi, tay chỉ cảnh báo','gương tháp lớn dần phát sáng','grow + glow','gương tháp mạnh nhất, chưa che'),
17:('Nam+Linh','nói ngược lừa gương','gương tháp','—','chỉ gương + ăn mừng','gương rung mạnh, vòng sáng bùng, reflection thắng','shake + burst ring','cao trào'),
18:('Cả nhà','ăn mừng','gương tháp','pháo giấy','vỗ tay/nhảy múa','confetti rơi, reflection nhảy theo','confetti + dance reflection','gương bình thường lại'),
19:('Nam+Linh','soi gương cười','2 gương phòng ngủ','tay','tay chạm gương nhẹ','2 reflection gật/vẫy cười theo','dual reflections + hearts','tự tin thật'),
20:('Linh','chỉ camera hỏi khán giả','gương + camera','ngón tay','tay chỉ thẳng camera','reflection vẫy nháy mắt, sao lấp lánh','wave wink reflection + burst','CTA comment'),
}
ep=json.load(open(p))
for i,sc in enumerate(ep['scenes'],1):
    a,v,o,tool,contact,change,evidence,world=CONTRACT[i]
    sc['contract']={'actor':a,'verb':v,'object':o,'tool':tool,'contact':contact,'change':change,'evidence':evidence,'endState':world}
    sc['worldState']=world
    sc['focusPoint']=[sc['event']['x'],1.6,sc['event']['z']]
    ex=sc['event']['x']
    # shot grammar: establishing -> interaction(medium actor+prop) -> insert prop -> result -> reaction face -> wide out
    sc['shots']=[
      {'preset':'wide','target':0,'at_frac':0,'dur_frac':0.16},
      {'preset':'medium','target':0,'at_frac':0.16,'dur_frac':0.24},
      {'preset':'close_prop','at_frac':0.40,'dur_frac':0.22,'punch':True},
      {'preset':'medium','target':0,'at_frac':0.62,'dur_frac':0.18},
      {'preset':'close_face','target':0,'at_frac':0.80,'dur_frac':0.12,'punch':True},
      {'preset':'wide','target':0,'at_frac':0.92,'dur_frac':0.08},
    ]
    for c in sc['chars']:
        c['exprIntensity']={'scream':5,'shock':4,'scared':4,'angry':4,'cry':4,'laugh':4,'love':3,'grin':3,'proud':3,'determined':3,'confused':3,'embarrassed':3,'smile':2,'wink':2,'smug':2,'blank':1}.get(c['expr'],2)
json.dump(ep,open(p,'w'),ensure_ascii=False,indent=1)
print('contract+shots 20/20')
