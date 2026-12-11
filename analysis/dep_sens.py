"""再査読への対応: 曲の依存性の感度分析と、時機の違いの区間推定 → dep_stats.json
方式 A: 371 曲をそのまま曲単位で再標本化 (これまでの方式)
方式 B: 同じファイルの重複 (リーメンシュナイダー版の重複番号) を 1 曲にまとめ、曲単位で再標本化
方式 C: 方式 B のうえで、ソプラノの指紋が同じ曲 (同じ旋律の別の和声付け) を 1 群とし、群単位で再標本化"""
import json, random, math
random.seed(1981)
B=1000
R=json.load(open('data/review.json'))
D=json.load(open('data/doors.json'))
P=json.load(open('data/bach.json'))['pieces']; P=[r for r in P if 'error' not in r and r['dur']>0]
M=json.load(open('data/melody.json'))
dd={}
for d in D: dd.setdefault(d['path'],[]).append(d)
# 同じファイルが k 回現れる曲は、doors.json に同じ事象が k 回ずつ並んでいるので、最初の 1 回分だけを 1 曲分とする
from collections import Counter
kk=Counter(r['path'] for r in R)
for p,v in kk.items():
    if v>1 and p in dd:
        L=dd[p]; h=len(L)//v; assert L[:h]==L[h:2*h]; dd[p]=L[:h]
pp={r['path']:r for r in P}
# 単位 = 曲 (path ごとに review・doors・share をまとめる)
def unit(path): return {'path':path,'r':next(r for r in R if r['path']==path),'d':dd.get(path,[]),'p':pp.get(path)}
allpaths=[r['path'] for r in R]
uniq=list(dict.fromkeys(allpaths))
U={p:unit(p) for p in uniq}
A=[[U[p]] for p in allpaths]                 # 重複も別の曲として
Bc=[[U[p]] for p in uniq]                     # 重複を除く
grp={}
for p in uniq:
    key=tuple(M[p]['fp']) if p in M else ('solo',p)
    grp.setdefault(key,[]).append(U[p])
Cc=list(grp.values())
CL={'sym':lambda k:'dim7' in k or 'lt_other' in k,'dim7':lambda k:'dim7' in k,'dom7':lambda k:'dom7' in k}
def flat(cl): return [u for c in cl for u in c]
def share(us):
    us=[u for u in us if u['p']]; return sum(u['p']['lt_dur'] for u in us)/sum(u['p']['dur'] for u in us)
def ratio(us,f,lo=1,hi=5.99):
    a=b=c=d=0
    for u in us:
        for dist,k,bs in u['r']['beats']:
            if dist<1: continue
            x=f(k)
            if lo<=dist<=hi: a+=x; b+=1
            elif dist>hi: c+=x; d+=1
    return (a/b)/(c/d)
def timing(us,f):
    # 1 拍前の割合 ÷ 2〜5 拍前の割合 (1 より大きいほど 1 拍前に寄る)
    a=b=c=d=0
    for u in us:
        for dist,k,bs in u['r']['beats']:
            x=f(k)
            if 1<=dist<2: a+=x; b+=1
            elif 2<=dist<6: c+=x; d+=1
    return (a/b)/(c/d)
def cond(us,cur,nxt):
    a=b=0
    for u in us:
        for x,y in u['r']['trans']:
            if cur(x): b+=1; a+=nxt(y)
    return a/b
iss=lambda x:x in ('dim7','lt_other'); non=lambda x:not iss(x); tri=lambda x:x=='triad'
def door(us):
    a=sum(1 for u in us for d in u['d'] if d['kind'].startswith('spelled'))
    b=sum(1 for u in us for d in u['d'] if d['kind'].startswith('spelled') or d['kind'].startswith('other_door'))
    return a/b
def door_all(us):
    a=sum(1 for u in us for d in u['d'] if d['kind'].startswith('spelled')); return a/sum(len(u['d']) for u in us)
MET={
 'share':share,
 'sym_1-5':lambda us:ratio(us,CL['sym']),
 'dom7_1-5':lambda us:ratio(us,CL['dom7']),
 'timing_dom7':lambda us:timing(us,CL['dom7']),
 'timing_dim7':lambda us:timing(us,CL['dim7']),
 'timing_dom7_over_dim7':lambda us:timing(us,CL['dom7'])/timing(us,CL['dim7']),
 'diff_triad':lambda us:cond(us,iss,tri)-cond(us,non,tri),
 'diff_symsym':lambda us:cond(us,iss,iss)-cond(us,non,iss),
 'door':door,
 'door_all':door_all,
}
out={'n':{'A':len(A),'B':len(Bc),'C_groups':len(Cc),'C_multi':sum(1 for c in Cc if len(c)>1),'C_pieces_in_multi':sum(len(c) for c in Cc if len(c)>1)}}
for name,cl in (('A',A),('B',Bc),('C',Cc)):
    res={}
    bss={k:[] for k in MET}
    for _ in range(B):
        s=flat([random.choice(cl) for _ in cl])
        for k,f in MET.items():
            try: bss[k].append(f(s))
            except ZeroDivisionError: pass
    base=flat(cl)
    for k,f in MET.items():
        v=sorted(bss[k]); n=len(v)
        res[k]=[f(base),v[int(n*0.025)],v[int(n*0.975)-1]]
    out[name]=res
json.dump(out,open('dep_stats.json','w'),ensure_ascii=False,indent=1)
print(out['n'])
for k in MET:
    print(f'{k:24s}',' | '.join(f"{out[s][k][0]:.4f} ({out[s][k][1]:.4f}-{out[s][k][2]:.4f})" for s in 'ABC'))
