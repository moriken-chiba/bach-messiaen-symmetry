"""同じ旋律の別の和声付けを見つけるため、ソプラノ声部の指紋を作る → data/melody.json
指紋: ソプラノの音列 (同じ高さの連続はまとめる) の冒頭の最大 12 個の隣接音程 (移調に依らない。リズムは無視する)
キーは他の分析 (review_an.py など) と同じく corpus.chorales.Iterator(returnType='filename') の識別子とする
(版 1.9 で修正。それ以前は楽譜ファイルの実名をキーにしていたため、4 曲で識別子が食い違っていた)"""
import json
from music21 import corpus
out={}
for path in [str(p) for p in corpus.chorales.Iterator(returnType='filename')]:
    if path in out: continue
    s=corpus.parse(path)
    ps=[]
    for n in s.parts[0].recurse().notes:
        p=n.pitches[-1].midi if n.isChord else n.pitch.midi
        if not ps or ps[-1]!=p: ps.append(p)
    iv=[b-a for a,b in zip(ps,ps[1:])][:12]
    out[path]={'fp':iv,'title':(s.metadata.title or '') if s.metadata else ''}
json.dump(out,open('data/melody.json','w'),ensure_ascii=False)
print(len(out))
