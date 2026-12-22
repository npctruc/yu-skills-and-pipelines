#!/usr/bin/env python3
"""111-120 research 2026-12-17: luat <=4s, hook lon, cat 2-2.8s/shot,
pill chi beat doi so, phu de <=78%, audio chi giong doc."""
import json, os, importlib.util
ROOT=os.path.dirname(os.path.abspath(__file__))
def load(name):
    spec=importlib.util.spec_from_file_location(name,os.path.join(ROOT,name+'.py'))
    m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m.EPS
EPS=load('data_111_114')+load('data_115_117')+load('data_118_120')
LAYOUTS=[[(-2.3,-1.55,0.55),(-0.85,-1.95,-0.55),(0.45,-2.35,-0.35)],
 [(-0.85,-1.9,-0.55),(-2.35,-1.5,0.6),(0.4,-2.4,-0.3)],
 [(-2.0,-2.1,0.45),(-0.6,-1.45,-0.65),(0.7,-2.2,-0.4)],
 [(-1.5,-1.45,0.35),(-2.7,-2.0,0.7),(-0.2,-2.45,-0.45)],
 [(-2.6,-1.8,0.65),(-1.1,-1.4,-0.5),(0.3,-2.1,-0.35)],
 [(-1.1,-2.3,0.3),(-2.5,-1.6,0.6),(0.2,-1.7,-0.6)]]
DETAIL={'market':['marketExtras','priceTags'],'street_day':['streetExtras','plants'],
 'street_night':['streetExtras','lampGlow'],'street_sunset':['streetExtras','plants'],
 'street_dawn':['streetExtras','plants'],'living_room':['rug','frames','lampGlow','books','plants'],
 'bedroom':['rug','lampGlow','books'],'classroom':['classroomExtras','books','plants'],
 'school_hall':['frames','plants'],'supermarket':['carts','priceTags','plants'],
 'house_front':['plants','frames'],'bus_stop':['busExtras','plants'],'forest':['forestExtras','plants'],
 'clock_tower':['towerExtras','streetExtras'],'hallway':['frames','lampGlow']}
CROWD={'market':4,'street_day':3,'street_sunset':3,'supermarket':3,'classroom':4,'school_hall':3}
EXPR2={'grin':'smile','smile':'bittersweet','worried':'sad','sad':'bittersweet','scared':'worried',
 'determined':'smile','blank':'worried','confused':'worried','hesitant':'sad','angry':'sad',
 'cry':'sad','shock':'worried','tender':'smile','sleepy':'sad','embarrassed':'sad','proud':'smile','bittersweet':'smile'}
def build(ep):
    scenes=[]; taboo=int(ep['id'])<=114
    for i,(env,narr,chars,kind,before,after,effect) in enumerate(ep['scenes']):
        lay=LAYOUTS[i%len(LAYOUTS)]; cs=[]; parts=[p.split(':') for p in chars.split('|')]
        for j,(who,expr,act) in enumerate(parts):
            x,z,ry=lay[j]; partner=parts[1-j][0] if len(parts)>1 and j<2 else parts[0][0]
            if act in ('walk','run'):
                acts=[{'action':act,'at':0.02,'span':0.45,'toX':round(x+(0.9 if x<-1.6 else -0.7),2),'toZ':round(z+0.25,2),'endRy':ry},
                      {'action':'talk' if j==0 else 'nod','at':0.52,'span':0.42,'talk':j==0}]
            elif act=='idle':
                acts=[{'action':'idle','at':0.02,'span':0.45},{'action':'nod','at':0.55,'span':0.4}]
            else:
                acts=[{'action':'idle','at':0.02,'span':0.3},{'action':act,'at':0.34,'span':0.55}]
            c={'who':who,'x':x,'z':z,'ry':ry,'expr':expr,'action':act,'at':0.2,'span':0.55,
               'actions':acts,'lookAtWho':partner if j<2 else 'event','exprAt':0.62,'expr2':EXPR2.get(expr,'smile')}
            if who=='emBe': c['scale']=0.62
            if who=='npc': c['job']=['vendor','guard','teacher','student','farmer'][i%5]
            cs.append(c)
        txt=narr.replace('“','').replace('”',''); cut=txt.find('. ')
        subs=[{'at':0.0,'text':txt[:cut+1]},{'at':0.52,'text':txt[cut+2:]}] if cut>0 else [{'at':0.0,'text':txt}]
        crowd=0 if taboo else CROWD.get(env,0)
        props={'crowd':crowd}
        if crowd: props.update({'crowdZ':[-4.5,-3.9],'crowdY':0.18,'crowdX':[-5.5,5.5],'crowdSeed':int(ep['id'])*10+i,'crowdEdge':True})
        # 4 shot/canh cung truc doi co: medium -> close_prop -> close_face -> medium
        shots=[{'preset':'medium','target':0,'at_frac':0,'dur_frac':0.28},
               {'preset':'close_prop','target':0,'at_frac':0.28,'dur_frac':0.24},
               {'preset':'close_face','target':min(1,len(cs)-1),'at_frac':0.52,'dur_frac':0.24},
               {'preset':'medium','target':0,'at_frac':0.76,'dur_frac':0.24}]
        sc={'id':f's{i+1:02d}','env':env,'narration':narr,'subtitle':subs[0]['text'],'chars':cs,
            'autoShots':False,'shotLen':1.6,'pad':0.35,'sfx':[],
            'event':{'kind':kind,'label':'','before':before,'after':after,'effect':effect,
                     'x':0.85,'z':-2.3,'scale':0.55,'y':0.75,'signX':-2.7,'signDy':-0.35,'signAt':0.52,'signScale':1.05},
            'handheld':False,'detail':DETAIL.get(env,['plants']),'detailSeed':int(ep['id'])*100+i,
            'subtitles':subs,'shots':shots,'eventFocus':[0.85,2.2,-2.3],'props':props}
        if ep.get('pill') and ep.get('score'):
            total,delta=ep['score'][i]
            sc['score']={'label':ep['pill'][0],'max':ep['pill'][1],'total':total,'from':total-delta,'delta':delta,'at':0.52}
        scenes.append(sc)
    return {'id':ep['id'],'slug':ep['slug'],'title':ep['title'],'hook':ep['hook'],'rule':ep['rule'],
            'philosophy':ep['philosophy'],'philosophyScore':ep['philosophyScore'],
            'pinnedComment':ep.get('pinnedComment') or ep.get('comment',''),'scenes':scenes}
if __name__=='__main__':
    for ep in EPS:
        d=build(ep); assert len(d['scenes'])==20
        words=sum(len(s['narration'].split()) for s in d['scenes'])
        shots=sum(len(s['shots']) for s in d['scenes'])
        json.dump(d,open(os.path.join(ROOT,'episodes',ep['id']+'.json'),'w'),ensure_ascii=False,indent=1)
        print(ep['id'],ep['title'],'words',words,'shots',shots,'hook',ep['hook'])
