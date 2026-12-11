"""対称な響きの次に来る響き (解決) と、減七の和音の連続を数える"""
import json, warnings; warnings.filterwarnings('ignore')
from multiprocessing import Pool
from music21 import corpus
from corpus_an import period, name_lt, T
MAJ=frozenset([0,4,7]); MIN=frozenset([0,3,7])
def triad(s): return any(T(MAJ,k)==s or T(MIN,k)==s for k in range(12))
def dom7(s): return any(T(frozenset([0,4,7,10]),k)==s for k in range(12))
def one(path):
    ch=corpus.parse(path).chordify()
    seq=[]
    for c in ch.recurse().getElementsByClass('Chord'):
        if c.duration.quarterLength<=0: continue
        s=frozenset(p.pitchClass for p in c.pitches)
        if seq and seq[-1]==s: continue
        seq.append(s)
    out={'lt':0,'next_lt':0,'next_triad':0,'next_dom7':0,'dim7':0,'dim7_dim7':0,'dim7_cls':[0,0,0]}
    for i,s in enumerate(seq[:-1]):
        if 1<len(s)<12 and period(s)<12:
            n=seq[i+1]; out['lt']+=1
            nl=1<len(n)<12 and period(n)<12
            out['next_lt']+=nl; out['next_triad']+=triad(n); out['next_dom7']+=dom7(n)
            if name_lt(s)=='dim7':
                out['dim7']+=1; out['dim7_cls'][min(s)%3]+=1
                if nl and name_lt(n)=='dim7': out['dim7_dim7']+=1
    return out
if __name__=='__main__':
    fs=[str(p) for p in corpus.chorales.Iterator(returnType='filename')]
    with Pool(2) as p: res=p.map(one,fs,chunksize=4)
    tot={k:(sum(r[k] for r in res) if k!='dim7_cls' else [sum(r[k][i] for r in res) for i in range(3)]) for k in res[0]}
    json.dump(tot,open('data/bach_resolve.json','w')); print(tot)
