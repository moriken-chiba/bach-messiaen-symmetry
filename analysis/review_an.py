"""査読への対応のための追加分析
1. 句の終わりへの集中: 対称な響き (とくに減七) と、対称でない緊張和音 (属七、すべての 4 音の不協和) を比べる。区間の感度分析、拍の強さ別。
2. 次に来る響き: 条件付き確率を、対称な響きの後とそれ以外の後で比べる (曲単位ブートストラップ)。
3. 減七の綴りの扉: 曲単位ブートストラップの区間。"""
import json, math, random, warnings
warnings.filterwarnings('ignore')
from multiprocessing import Pool
from music21 import corpus, expressions
from corpus_an import period, name_lt, T
MAJ=frozenset([0,4,7]); MIN=frozenset([0,3,7]); DOM7=frozenset([0,4,7,10])
def cls(s):
    if 1<len(s)<12 and period(s)<12: return 'dim7' if name_lt(s)=='dim7' else 'lt_other'
    if any(T(DOM7,k)==s for k in range(12)): return 'dom7'
    if any(T(MAJ,k)==s or T(MIN,k)==s for k in range(12)): return 'triad'
    return 'other'
def one(path):
    sc=corpus.parse(path)
    ferm=sorted({float(n.getOffsetInHierarchy(sc)) for n in sc.parts[0].flatten().notes if any(isinstance(x,expressions.Fermata) for x in n.expressions)})
    ch=sc.chordify(); sl=[]
    for c in ch.recurse().getElementsByClass('Chord'):
        d=float(c.duration.quarterLength)
        if d<=0: continue
        s=frozenset(p.pitchClass for p in c.pitches)
        sl.append((float(c.getOffsetInHierarchy(ch)),d,cls(s),float(c.beatStrength or 0)))
    end=max(o+d for o,d,_,_ in sl)
    beats=[]
    for b in range(int(math.ceil(end))):
        nxt=[f for f in ferm if f>=b]
        if not nxt: continue
        here=[(c,bs) for o,d,c,bs in sl if o<b+1 and o+d>b]
        kinds=set(c for c,_ in here)
        # 拍の頭の強さ
        bs0=max([bs for o,d,c,bs in sl if abs(o-b)<1e-6] or [0])
        beats.append((nxt[0]-b, sorted(kinds), bs0))
    # 遷移 (同じ音の集合の連続は 1 つにまとめる)
    seq=[]; last=None
    for c in ch.recurse().getElementsByClass('Chord'):
        if c.duration.quarterLength<=0: continue
        s=frozenset(p.pitchClass for p in c.pitches)
        if s==last: continue
        last=s; seq.append(cls(s))
    trans=list(zip(seq[:-1],seq[1:]))
    return {'path':path,'beats':beats,'trans':trans}
if __name__=='__main__':
    fs=[str(p) for p in corpus.chorales.Iterator(returnType='filename')]
    with Pool(2) as p: res=p.map(one,fs,chunksize=4)
    json.dump(res,open('data/review.json','w'))
    print('ok',len(res))
