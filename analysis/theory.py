"""第 3 章: 移調の限られた集合と逆行できないリズムの全数列挙"""
import json, itertools
from math import comb

def T(s,k): return frozenset((x+k)%12 for x in s)
def I(s):   return frozenset((-x)%12 for x in s)
def period(s):
    for k in range(1,13):
        if T(s,k)==s: return k
def canon(s):  # 移調による同値類の代表 (最小の整数表現)
    return min(sum(1<<x for x in T(s,k)) for k in range(12))
def tolist(m): return [i for i in range(12) if m>>i&1]

# メシアンの 7 旋法 (『わが音楽語法』の第 1 移置。C=0)
MODES={
 1:[0,2,4,6,8,10],
 2:[0,1,3,4,6,7,9,10],
 3:[0,2,3,4,6,7,8,10,11],
 4:[0,1,2,5,6,7,8,11],
 5:[0,1,5,6,7,11],
 6:[0,2,4,5,6,8,10,11],
 7:[0,1,2,3,5,6,7,8,9,11],
}
res={'modes':{}}
for k,m in MODES.items():
    s=frozenset(m); p=period(s)
    res['modes'][k]={'pcs':m,'card':len(m),'period':p,'transpositions':p,'canon':tolist(canon(s))}

# 全 4096 集合を移調の同値類に分ける
allsets=[frozenset(i for i in range(12) if m>>i&1) for m in range(4096)]
classes={}
for s in allsets: classes.setdefault(canon(s),[]).append(s)
res['n_classes']=len(classes)
lt=[c for c,ms in classes.items() if period(frozenset(tolist(c)))<12]
res['n_lt_sets']=sum(1 for s in allsets if period(s)<12)
res['n_lt_classes']=len(lt)
# 周期別・要素数別
tab={}
for c in lt:
    s=frozenset(tolist(c)); p=period(s); n=len(s)
    tab.setdefault(p,{}).setdefault(n,0); tab[p][n]+=1
res['lt_by_period_card']={str(p):{str(n):v for n,v in sorted(d.items())} for p,d in sorted(tab.items())}

# 空集合と 12 音全部を除いた、移調の限られた類
nontriv=[c for c in lt if 0<len(tolist(c))<12]
res['n_lt_classes_nontrivial']=len(nontriv)

# 包含関係: 「他の移調の限られた真部分集合を持たない…」ではなく、
# 「移調の限られた集合 (12 音全部を除く) の中で極大なもの」を求める
ltsets=[s for s in allsets if 0<len(s)<12 and period(s)<12]
maxi=[s for s in ltsets if not any(s<t for t in ltsets)]
maxcls=sorted({canon(s) for s in maxi})
res['maximal_lt_classes']=[tolist(c) for c in maxcls]
# 各旋法がそれらの中にあるか
modecanon={k:canon(frozenset(m)) for k,m in MODES.items()}
res['modes_maximal']={k:(modecanon[k] in maxcls) for k in MODES}
# 極大な類のうち、メシアンの旋法でないもの
res['maximal_not_messiaen']=[tolist(c) for c in maxcls if c not in modecanon.values()]
# 各旋法の真部分集合で移調の限られたもの (「切り詰め」) の類の数
for k,m in MODES.items():
    s=frozenset(m)
    subs={canon(t) for t in ltsets if t<s}
    res['modes'][k]['lt_proper_subclasses']=len(subs)
# 周期別に: 周期 p で不変な集合は、0..p-1 の部分集合で決まる => 2^p 個
res['check_invariant_counts']={p:sum(1 for s in allsets if T(s,p)==s) for p in (1,2,3,4,6)}
# 各旋法が、移調の限られた集合の中で、同じ周期の不変集合のうちどの位置にあるか
# 代表的な小さな対称和音
small={'増三和音':[0,4,8],'減七の和音':[0,3,6,9],'三全音':[0,6],'フランスの六':[0,2,6,8],'全音音階':[0,2,4,6,8,10]}
res['small']={k:{'period':period(frozenset(v)),'in_modes':[m for m,pc in MODES.items() if any(frozenset(v)<=T(frozenset(pc),t) for t in range(12))]} for k,v in small.items()}
# 反行 (鏡映) で不変な旋法か
res['modes_inversion_symmetric']={k:any(I(frozenset(m))==T(frozenset(m),t) for t in range(12)) for k,m in MODES.items()}

# 逆行できないリズム: 長さ (単位数) n の音価の並び (合成) のうち回文の数
def compositions(n):
    if n==0: yield (); return
    for f in range(1,n+1):
        for r in compositions(n-f): yield (f,)+r
rh={}
for n in range(1,17):
    tot=2**(n-1); pal=sum(1 for c in compositions(n) if c==c[::-1]) if n<=16 else None
    rh[n]={'all':tot,'palindromic':pal}
res['rhythm']=rh
json.dump(res,open('theory.json','w'),ensure_ascii=False,indent=1)
print(json.dumps({k:v for k,v in res.items() if k!='rhythm'},ensure_ascii=False,indent=1))
print({n:(d['all'],d['palindromic']) for n,d in rh.items()})
