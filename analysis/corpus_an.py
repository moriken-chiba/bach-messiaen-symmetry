"""第 4 章: 移調の限られた (対称な) 響きの計量。コーパスごとに 1 曲ずつ分析し JSON に書く。
使い方: python3 corpus_an.py <コーパス名> <出力>"""
import sys, json, os, warnings
warnings.filterwarnings('ignore')
from multiprocessing import Pool
from music21 import corpus, expressions

def T(s,k): return frozenset((x+k)%12 for x in s)
def period(s):
    for k in range(1,13):
        if T(s,k)==s: return k
def coll(base): return [T(frozenset(base),k) for k in range(12)]
REF={
 'diatonic': coll([0,2,4,5,7,9,11]),
 'harmonic_minor': coll([0,2,3,5,7,8,11]),
 'melodic_minor': coll([0,2,3,5,7,9,11]),
 'octatonic': coll([0,1,3,4,6,7,9,10]),
 'wholetone': coll([0,2,4,6,8,10]),
}
NAMED={frozenset([0,3,6,9]):'dim7',frozenset([0,4,8]):'aug',frozenset([0,6]):'tritone',
       frozenset([0,2,6,8]):'fr6',frozenset([0,1,6,7]):'0167',frozenset([0,2,4,6,8,10]):'wt'}
def name_lt(s):
    for k in range(12):
        n=NAMED.get(T(s,k))
        if n: return n
    return 'other'

def files(name):
    if name=='bach':
        return [str(p) for p in corpus.chorales.Iterator(returnType='filename')]
    ps=[str(p) for p in corpus.getComposer(name)]
    ps=[p for p in ps if p.endswith(('.mxl','.xml','.krn'))]
    if name=='monteverdi': ps=[p for p in ps if p.endswith('.mxl') and '_old' not in p]
    if name=='beethoven': ps=[p for p in ps if p.endswith('.mxl')]
    return ps

def analyze(path):
    try:
        sc = corpus.parse(path) if not os.path.isabs(path) else __import__('music21').converter.parse(path)
    except Exception as e:
        return {'path':path,'error':str(e)}
    # フェルマータ (コラールの句の終わり) の位置
    ferm=set()
    try:
        sop=sc.parts[0].flatten().notes
        for n in sop:
            if any(isinstance(x,expressions.Fermata) for x in n.expressions):
                ferm.add(round(float(n.getOffsetInHierarchy(sc)),4))
    except Exception: pass
    ch = sc.chordify()
    slices=[]
    for c in ch.recurse().getElementsByClass('Chord'):
        if c.duration.quarterLength<=0: continue
        pcs=frozenset(p.pitchClass for p in c.pitches)
        if not pcs: continue
        off=float(c.getOffsetInHierarchy(ch))
        slices.append((off,float(c.duration.quarterLength),pcs,float(c.beatStrength or 0),c.measureNumber))
    tot=sum(d for _,d,_,_,_ in slices)
    lt=0.0; kinds={}; nlt=0; nslices=len(slices)
    strong_lt=0.0; strong_tot=0.0
    for off,d,s,bs,m in slices:
        if bs>=0.5: strong_tot+=d
        if 1<len(s)<12 and period(s)<12:
            lt+=d; nlt+=1; k=name_lt(s); kinds[k]=kinds.get(k,0)+d
            if bs>=0.5: strong_lt+=d
    # 句の終わり (フェルマータ) の直前の響き
    pre=[]; 
    offs=[o for o,_,_,_,_ in slices]
    for f in sorted(ferm):
        idx=[i for i,o in enumerate(offs) if o < f-1e-6]
        if len(idx)>=1:
            # 終止の和音の直前の拍 (フェルマータの 1 拍前の範囲) に対称な響きがあるか
            win=[slices[i] for i in idx if slices[i][0] >= f-1.0-1e-6]
            pre.append(any(1<len(s)<12 and period(s)<12 for _,_,s,_,_ in win))
    # 小節ごとの音高集合
    bars={}
    for off,d,s,bs,m in slices:
        if m is None: continue
        bars.setdefault(m,set()).update(s)
    barcat={'n':0,'diatonic':0,'tonal':0,'octatonic':0,'octatonic_only':0,'wholetone':0,'wholetone_only':0,'none':0}
    oct_only_bars=[]
    for m,s in bars.items():
        s=frozenset(s)
        if len(s)<3: continue
        barcat['n']+=1
        inn={k:any(s<=c for c in cs) for k,cs in REF.items()}
        tonal=inn['diatonic'] or inn['harmonic_minor'] or inn['melodic_minor']
        barcat['diatonic']+=inn['diatonic']; barcat['tonal']+=tonal
        barcat['octatonic']+=inn['octatonic']; barcat['wholetone']+=inn['wholetone']
        if inn['octatonic'] and not tonal:
            barcat['octatonic_only']+=1; oct_only_bars.append((m,sorted(s)))
        if inn['wholetone'] and not tonal: barcat['wholetone_only']+=1
        if not tonal and not inn['octatonic'] and not inn['wholetone']: barcat['none']+=1
    return {'path':path,'dur':tot,'lt_dur':lt,'n_slices':nslices,'n_lt':nlt,'kinds':kinds,
            'strong_tot':strong_tot,'strong_lt':strong_lt,'pre_cad':pre,'bars':barcat,
            'oct_only_bars':oct_only_bars[:10]}

if __name__=='__main__':
    name,out=sys.argv[1],sys.argv[2]
    fs=files(name)
    if len(sys.argv)>3: fs=fs[:int(sys.argv[3])]
    with Pool(2) as p: res=p.map(analyze,fs,chunksize=4)
    json.dump({'corpus':name,'pieces':res},open(out,'w'),ensure_ascii=False)
    ok=[r for r in res if 'error' not in r]
    tot=sum(r['dur'] for r in ok); lt=sum(r['lt_dur'] for r in ok)
    print(name,len(fs),'ok',len(ok),'LT share %.4f'%(lt/tot if tot else 0))
