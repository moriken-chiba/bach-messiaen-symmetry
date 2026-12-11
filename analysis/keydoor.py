"""対称な響きは「調の扉」か: 響きの前後で調が変わる割合を、対称な響きとそれ以外で比べる。
調は、前 4 拍と後 4 拍 (その拍自身は含めない) の音高類の長さの分布から、
Krumhansl-Kessler の調の輪郭との相関で推定する。"""
import json, math, warnings, random
warnings.filterwarnings('ignore')
from multiprocessing import Pool
from music21 import corpus, expressions
from corpus_an import period, name_lt
MAJ=[6.35,2.23,3.48,2.33,4.38,4.09,2.52,5.19,2.39,3.66,2.29,2.88]
MIN=[6.33,2.68,3.52,5.38,2.60,3.53,2.54,4.75,3.98,2.69,3.34,3.17]
def corr(a,b):
    ma=sum(a)/12; mb=sum(b)/12
    num=sum((x-ma)*(y-mb) for x,y in zip(a,b)); den=math.sqrt(sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b))
    return num/den if den else 0
PROF=[(k,'M',[MAJ[(i-k)%12] for i in range(12)]) for k in range(12)]+[(k,'m',[MIN[(i-k)%12] for i in range(12)]) for k in range(12)]
def key_of(h):
    if sum(h)==0: return None
    return max(PROF,key=lambda p:corr(h,p[2]))[:2]
def hist(sl,a,b):
    h=[0.0]*12
    for o,d,s,_ in sl:
        lo=max(o,a); hi=min(o+d,b)
        if hi>lo:
            for p in s: h[p]+=hi-lo
    return h
def one(path):
    sc=corpus.parse(path)
    ferm=sorted({float(n.getOffsetInHierarchy(sc)) for n in sc.parts[0].flatten().notes if any(isinstance(x,expressions.Fermata) for x in n.expressions)})
    ch=sc.chordify(); sl=[]
    for c in ch.recurse().getElementsByClass('Chord'):
        d=float(c.duration.quarterLength)
        if d<=0: continue
        s=frozenset(p.pitchClass for p in c.pitches); o=float(c.getOffsetInHierarchy(ch))
        sl.append((o,d,s,1<len(s)<12 and period(s)<12))
    end=max(o+d for o,d,_,_ in sl); rows=[]
    for b in range(4,int(end)-5):
        lt=any(o<b+1 and o+d>b and l for o,d,s,l in sl)
        kb=key_of(hist(sl,b-4,b)); ka=key_of(hist(sl,b+1,b+5))
        if kb is None or ka is None: continue
        nxt=[f for f in ferm if f>=b]; dist=(nxt[0]-b) if nxt else 99
        rows.append((lt, kb!=ka, dist))
    return rows
if __name__=='__main__':
    fs=[str(p) for p in corpus.chorales.Iterator(returnType='filename')]
    with Pool(2) as p: res=p.map(one,fs,chunksize=4)
    json.dump(res,open('data/keydoor.json','w'))
    def stat(R):
        a=sum(1 for r in R for x in r if x[0] and x[1]); b=sum(1 for r in R for x in r if x[0])
        c=sum(1 for r in R for x in r if not x[0] and x[1]); d=sum(1 for r in R for x in r if not x[0])
        return a,b,c,d
    a,b,c,d=stat(res); print('LT: change %d/%d=%.3f  nonLT: %d/%d=%.3f ratio %.2f'%(a,b,a/b,c,d,c/d,(a/b)/(c/d)))
    # 句の終わりまでの距離で層別
    for lo,hi in [(0,0.99),(1,2.99),(3,5.99),(6,99)]:
        R=[[x for x in r if lo<=x[2]<=hi] for r in res]; a,b,c,d=stat(R)
        print(f'{lo}-{hi}: LT {a}/{b}={a/b if b else 0:.3f} non {c}/{d}={c/d:.3f}')
    # 層別の重み付き比 (Mantel-Haenszel の比率比) と曲単位ブートストラップ
    def mh(R):
        num=den=0
        for lo,hi in [(0,0.99),(1,2.99),(3,5.99),(6,99)]:
            a=b=c=d=0
            for r in R:
                for x in r:
                    if lo<=x[2]<=hi:
                        if x[0]: b+=1; a+=x[1]
                        else: d+=1; c+=x[1]
            n=b+d
            if n and b and d: num+=a*d/n; den+=c*b/n
        return num/den
    random.seed(1981); m0=mh(res)
    bs=sorted(mh([random.choice(res) for _ in res]) for _ in range(1000))
    print('MH ratio %.2f  95%% %.2f-%.2f'%(m0,bs[25],bs[974]))
