import json, random
random.seed(1981)
C=['palestrina','monteverdi','bach','haydn','mozart','beethoven']
out={}
for c in C:
    d=json.load(open(f'data/{c}.json'))['pieces']; d=[r for r in d if 'error' not in r and r['dur']>0]
    tot=sum(r['dur'] for r in d); lt=sum(r['lt_dur'] for r in d)
    # 曲を単位とするブートストラップ (2000 回) で 95% 区間
    bs=[]
    for _ in range(2000):
        s=[random.choice(d) for _ in d]
        bs.append(sum(r['lt_dur'] for r in s)/sum(r['dur'] for r in s))
    bs.sort()
    kinds={}
    for r in d:
        for k,v in r['kinds'].items(): kinds[k]=kinds.get(k,0)+v
    bars={k:sum(r['bars'][k] for r in d) for k in d[0]['bars']}
    out[c]={'pieces':len(d),'dur':tot,'lt_share':lt/tot,'ci':[bs[50],bs[1949]],
            'kinds_share':{k:v/tot for k,v in sorted(kinds.items(),key=lambda x:-x[1])},
            'bars':bars,
            'pieces_with_lt':sum(1 for r in d if r['lt_dur']>0)}
# バッハ: 句の終わりの直前
d=json.load(open('data/bach.json'))['pieces']
pre=[x for r in d for x in r['pre_cad']]
out['bach_precad']={'n':len(pre),'with_lt':sum(pre)}
st=sum(r['strong_lt'] for r in d); stt=sum(r['strong_tot'] for r in d)
lt=sum(r['lt_dur'] for r in d); tot=sum(r['dur'] for r in d)
out['bach_beat']={'strong_lt':st,'strong_tot':stt,'weak_lt':lt-st,'weak_tot':tot-stt}
top=sorted(d,key=lambda r:-r['lt_dur']/r['dur'])[:8]
out['bach_top']=[(r['path'],round(r['lt_dur']/r['dur'],4),r['kinds']) for r in top]
oo=[(r['path'],m,s) for r in d for (m,s) in r['oct_only_bars']]
out['bach_oct_only']=oo
json.dump(out,open('stats.json','w'),ensure_ascii=False,indent=1)
for c in C: print(c,out[c]['pieces'],round(out[c]['lt_share']*100,3),[round(x*100,3) for x in out[c]['ci']],
   {k:round(v*100,3) for k,v in out[c]['kinds_share'].items()}, out[c]['bars'], out[c]['pieces_with_lt'])
print(out['bach_precad'],out['bach_beat']); print(out['bach_top']); print(len(oo),oo[:12])
