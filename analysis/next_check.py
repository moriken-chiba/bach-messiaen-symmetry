"""投稿前チェックへの対応: 「次の和音」の扱いの点検
- 同じ音高類集合の連続 (綴りの変化を含む) をまとめたとき、減七の連なりの中で綴りが変わる例の数
- 減七の直後が別の減七 (飛ばした例) の数、曲末で後続がない例の数
- 次の和音が長・短三和音または属七 (音高類で根音が一意に決まる) に限った一致率"""
import json, warnings; warnings.filterwarnings('ignore')
from multiprocessing import Pool
from music21 import corpus, interval, pitch
DIM=[frozenset((k+3*j)%12 for j in range(4)) for k in range(3)]
MAJ=frozenset([0,4,7]); MIN=frozenset([0,3,7]); DOM7=frozenset([0,4,7,10])
def pcroot(s):
    for k in range(12):
        if frozenset((x+k)%12 for x in MAJ)==s or frozenset((x+k)%12 for x in MIN)==s or frozenset((x+k)%12 for x in DOM7)==s: return k
    return None
def sroot(c):
    for p in c.pitches:
        others=[q for q in c.pitches if q.name!=p.name]
        ivs={interval.Interval(pitch.Pitch(p.name+'4'),pitch.Pitch(q.name+'5')).simpleName for q in others}
        if ivs<={'m3','d5','d7'} and len(ivs)==3: return p.pitchClass
    return None
def one(path):
    ch=corpus.parse(path).chordify(); runs=[]
    for c in ch.recurse().getElementsByClass('Chord'):
        if c.duration.quarterLength<=0: continue
        s=frozenset(p.pitchClass for p in c.pitches)
        if runs and runs[-1][0]==s: runs[-1][1].append(c); continue
        runs.append((s,[c]))
    out=[]
    for i,(s,cs) in enumerate(runs):
        if s not in DIM: continue
        roots={sroot(c) for c in cs}
        j=i+1; skipped=0
        while j<len(runs) and runs[j][0] in DIM: j+=1; skipped+=1
        rec={'path':path,'respelled':len(roots)>1,'skipped':skipped,'end':j>=len(runs)}
        if j<len(runs):
            r=sroot(cs[0]); ns,ncs=runs[j]; nr=ncs[0].root().pitchClass; pr=pcroot(ns)
            rec.update(r=r,nr=nr,pr=pr)
        out.append(rec)
    return out
if __name__=='__main__':
    fs=[str(p) for p in corpus.chorales.Iterator(returnType='filename')]
    with Pool(2) as p: res=[x for r in p.map(one,fs,chunksize=4) for x in r]
    json.dump(res,open('data/next_check.json','w'))
    n=len(res); print('dim7 runs',n,'end(no successor)',sum(r['end'] for r in res),'followed by other dim7',sum(r['skipped']>0 for r in res),'respelled within run',sum(r['respelled'] for r in res))
    def cls(r,root):
        R=r['r']; t=[(R+3*k)%12 for k in range(4)]
        if root==(R+1)%12 or root==(R-4)%12: return 'spelled'
        if any(root==(x+1)%12 or root==(x-4)%12 for x in t[1:]): return 'other'
        return 'none'
    v=[r for r in res if not r['end'] and r['r'] is not None]
    from collections import Counter
    print('all',len(v),Counter(cls(r,r['nr']) for r in v))
    w=[r for r in v if r['pr'] is not None]
    print('next is triad/dom7',len(w),'music21 root vs pc root agree',sum(r['pr']==r['nr'] for r in w),Counter(cls(r,r['pr']) for r in w))
