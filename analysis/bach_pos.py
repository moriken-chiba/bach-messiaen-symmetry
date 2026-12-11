"""バッハのコラールで、対称な響きが句のどこに現れるか (句の終わりまでの拍数) を、
すべての拍と比べる"""
import json, warnings, math
warnings.filterwarnings('ignore')
from multiprocessing import Pool
from music21 import corpus, expressions
from corpus_an import period, name_lt

def one(path):
    sc=corpus.parse(path)
    ferm=[]
    for n in sc.parts[0].flatten().notes:
        if any(isinstance(x,expressions.Fermata) for x in n.expressions):
            ferm.append(float(n.getOffsetInHierarchy(sc)))
    ferm=sorted(set(ferm))
    ch=sc.chordify()
    sl=[]
    for c in ch.recurse().getElementsByClass('Chord'):
        d=float(c.duration.quarterLength)
        if d<=0: continue
        s=frozenset(p.pitchClass for p in c.pitches)
        o=float(c.getOffsetInHierarchy(ch))
        lt=1<len(s)<12 and period(s)<12
        sl.append((o,d,lt,name_lt(s) if lt else ''))
    end=max(o+d for o,d,_,_ in sl)
    # 各拍 (4 分音符) の窓について: 句の終わりまでの拍数と、窓に対称な響きがあるか
    beats=[]
    for b in range(int(math.ceil(end))):
        nxt=[f for f in ferm if f>=b]
        if not nxt: continue
        dist=nxt[0]-b
        has=any(o<b+1 and o+d>b and lt for o,d,lt,_ in sl)
        kind=[k for o,d,lt,k in sl if o<b+1 and o+d>b and lt]
        beats.append((dist,has,kind[0] if kind else ''))
    return {'path':path,'beats':beats}

if __name__=='__main__':
    fs=[str(p) for p in corpus.chorales.Iterator(returnType='filename')]
    with Pool(2) as p: res=p.map(one,fs,chunksize=4)
    json.dump(res,open('data/bach_pos.json','w'))
    allb=[b for r in res for b in r['beats']]
    tot=len(allb); lt=sum(1 for b in allb if b[1])
    print('beats',tot,'with LT',lt, lt/tot)
    for lo,hi in [(0,0.99),(1,1.99),(2,2.99),(3,3.99),(4,5.99),(6,9.99),(10,99)]:
        sel=[b for b in allb if lo<=b[0]<=hi]
        k=sum(1 for b in sel if b[1])
        print(f'{lo}-{hi}',len(sel),k,round(k/len(sel)*100,2) if sel else None)
