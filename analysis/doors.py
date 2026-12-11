"""減七の和音の「4 つの扉」: 譜面の綴りが示す調へ進むか、綴りと異なる調へ進むか"""
import json, warnings; warnings.filterwarnings('ignore')
from multiprocessing import Pool
from music21 import corpus, chord
from corpus_an import T
DIM=[frozenset((k+3*j)%12 for j in range(4)) for k in range(3)]
def one(path):
    ch=corpus.parse(path).chordify(); seq=[]
    for c in ch.recurse().getElementsByClass('Chord'):
        if c.duration.quarterLength<=0: continue
        s=frozenset(p.pitchClass for p in c.pitches)
        if seq and seq[-1][0]==s: continue
        seq.append((s,c,path,c.measureNumber))
    out=[]
    for i,(s,c,_,m) in enumerate(seq):
        if s not in DIM: continue
        # 綴りの根音: 音名を 3 度ずつ積んで、根から短 3・減 5・減 7 になる音
        names={p.name for p in c.pitches}
        root=None
        for p in c.pitches:
            from music21 import interval, pitch
            others=[q for q in c.pitches if q.name!=p.name]
            ivs={interval.Interval(pitch.Pitch(p.name+'4'),pitch.Pitch(q.name+'5')).simpleName for q in others}
            if ivs<= {'m3','d5','d7'} and len(ivs)==3: root=p; break
        # 次の、減七でない響き
        j=i+1
        while j<len(seq) and seq[j][0] in DIM: j+=1
        if j>=len(seq): continue
        nc=seq[j][1]
        nchord=chord.Chord([p for p in nc.pitches])
        try: nr=nchord.root().pitchClass
        except Exception: nr=None
        qual='triad' if nchord.isTriad() and (nchord.isMajorTriad() or nchord.isMinorTriad()) else ('dom7' if nchord.isDominantSeventh() else 'other')
        rec={'path':path,'m':m,'spelled':root.name if root else None,'next_root':nr,'qual':qual,'kind':'unspelled'}
        if root is not None and nr is not None:
            r=root.pitchClass; tones=sorted(s)
            if nr==(r+1)%12: rec['kind']='spelled_tonic'
            elif nr==(r-4)%12: rec['kind']='spelled_dominant'
            elif any(nr==(t+1)%12 for t in tones if t!=r): rec['kind']='other_door_tonic'
            elif any(nr==(t-4)%12 for t in tones if t!=r): rec['kind']='other_door_dominant'
            else: rec['kind']='other'
        out.append(rec)
    return out
if __name__=='__main__':
    fs=[str(p) for p in corpus.chorales.Iterator(returnType='filename')]
    with Pool(2) as p: res=[x for r in p.map(one,fs,chunksize=4) for x in r]
    json.dump(res,open('data/doors.json','w'),ensure_ascii=False)
    from collections import Counter
    print(len(res), Counter(r['kind'] for r in res))
    print(Counter((r['kind'],r['qual']) for r in res))
    print([ (r['path'],r['m'],r['spelled'],r['next_root'],r['qual']) for r in res if r['kind'].startswith('other_door')][:20])
