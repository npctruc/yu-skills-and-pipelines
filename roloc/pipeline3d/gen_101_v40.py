import json
p='episodes/101.json'; ep=json.load(open(p))
scores={
 's01':dict(total=99,from_=99,delta=0,at=0.1),
 's02':dict(total=0,from_=0,delta=0,at=0.59),
 's03':dict(total=0,from_=0,delta=0,at=0.5),
 's04':dict(total=10,from_=0,delta=10,at=0.58),
 's05':dict(total=40,from_=10,delta=30,at=0.5),
 's06':dict(total=40,from_=40,delta=0,at=0.5),
 's07':dict(total=55,from_=40,delta=15,at=0.34),
 's08':dict(total=55,from_=55,delta=0,at=0.5),
 's09':dict(total=70,from_=55,delta=15,at=0.22),
 's10':dict(total=85,from_=70,delta=15,at=0.48),
 's11':dict(total=85,from_=85,delta=0,at=0.5),
 's12':dict(total=85,from_=85,delta=0,at=0.5),
 's13':dict(total=99,from_=85,delta=14,at=0.48),
 's14':dict(total=99,from_=99,delta=0,at=0.5),
 's15':dict(total=99,from_=99,delta=0,at=0.5),
 's16':dict(total=99,from_=99,delta=0,at=0.5),
 's17':dict(total=99,from_=99,delta=0,at=0.5),
 's18':dict(total=0,from_=99,delta=-99,at=0.48),
 's19':dict(total=0,from_=0,delta=0,at=0.5),
 's20':dict(total=0,from_=0,delta=0,at=0.5),
}
for s in ep['scenes']:
    sc=scores[s['id']]
    s['score']={'total':sc['total'],'from':sc['from_'],'delta':sc['delta'],'at':sc['at']}
json.dump(ep,open(p,'w'),ensure_ascii=False,indent=1)
print('v40 score HUD data done', len(ep['scenes']))
