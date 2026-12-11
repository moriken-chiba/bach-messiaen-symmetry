import json, random
random.seed(1981)
R=json.load(open('data/review.json'))
B=1000
def boot(f):
    v=f(R); bs=sorted(f([random.choice(R) for _ in R]) for _ in range(B))
    return v,bs[int(B*0.025)],bs[int(B*0.975)-1]
out={}
# 1. 句末への集中: 種類 × 区間
CL={'sym':lambda k: 'dim7' in k or 'lt_other' in k,'dim7':lambda k:'dim7' in k,'dom7':lambda k:'dom7' in k,
    'other':lambda k: 'other' in k}   # 三和音・属七・対称な響きのいずれでもない残りの響き (属七は含まない。1.5 で修正)
def ratio(rs,f,lo,hi,strong=None):
    a=b=c=d=0
    for r in rs:
        for dist,k,bs in r['beats']:
            if strong is not None and ((bs>=0.5)!=strong): continue
            if dist<1: continue
            x=f(k)
            if lo<=dist<=hi: a+=x; b+=1
            elif dist>hi: c+=x; d+=1
    return (a/b)/(c/d) if b and d and c else float('nan')
def rate(rs,f,lo,hi):
    a=b=0
    for r in rs:
        for dist,k,bs in r['beats']:
            if lo<=dist<=hi: a+=f(k); b+=1
    return a/b
prof={}
for name,f in CL.items():
    prof[name]=[rate(R,f,lo,hi) for lo,hi in [(0,0.99),(1,1.99),(2,2.99),(3,3.99),(4,5.99),(6,9.99),(10,999)]]
out['profile']=prof
sens={}
for name,f in CL.items():
    for hi in (3.99,5.99,7.99):
        sens[f"{name}_1-{int(hi+0.01)}"]=boot(lambda rs,f=f,hi=hi: ratio(rs,f,1,hi))
for name in ('sym','dom7'):
    for st in (True,False):
        sens[f'{name}_1-5_{"strong" if st else "weak"}']=boot(lambda rs,f=CL[name],st=st: ratio(rs,f,1,5.99,st))
out['sens']=sens
# 2. 遷移の条件付き確率
def cond(rs,cur,nxt):
    a=b=0
    for r in rs:
        for x,y in r['trans']:
            if cur(x): b+=1; a+=nxt(y)
    return a/b if b else float('nan')
issym=lambda x: x in ('dim7','lt_other'); nons=lambda x: not issym(x)
istri=lambda x: x=='triad'
tr={}
tr['P(sym|sym)']=boot(lambda rs: cond(rs,issym,issym))
tr['P(sym|nonsym)']=boot(lambda rs: cond(rs,nons,issym))
tr['P(triad|sym)']=boot(lambda rs: cond(rs,issym,istri))
tr['P(triad|nonsym)']=boot(lambda rs: cond(rs,nons,istri))
tr['P(triad|dom7)']=boot(lambda rs: cond(rs,lambda x:x=='dom7',istri))
tr['P(triad|other)']=boot(lambda rs: cond(rs,lambda x:x=='other',istri))
tr['diff_triad_sym_minus_nonsym']=boot(lambda rs: cond(rs,issym,istri)-cond(rs,nons,istri))
tr['diff_sym_sym_minus_nonsym']=boot(lambda rs: cond(rs,issym,issym)-cond(rs,nons,issym))
n=sum(1 for r in R for x,y in r['trans']); ns=sum(1 for r in R for x,y in r['trans'] if issym(x))
tr['n_trans']=n; tr['n_sym']=ns
out['trans']=tr
# 3. 扉の区間
D=json.load(open('data/doors.json'))
by={}
for d in D: by.setdefault(d['path'],[]).append(d)
P=list(by.values())
def door(ps):
    a=sum(1 for p in ps for d in p if d['kind'].startswith('spelled')); b=sum(1 for p in ps for d in p if d['kind'].startswith('spelled') or d['kind'].startswith('other_door'))
    return a/b
v=door(P); bs=sorted(door([random.choice(P) for _ in P]) for _ in range(B))
out['doors']=(v,bs[25],bs[974],len(P))
json.dump(out,open('review_stats.json','w'),ensure_ascii=False,indent=1)
for k,v in prof.items(): print(k,[round(x*100,2) for x in v])
for k,v in sens.items(): print(k,[round(x,2) for x in v])
for k,v in tr.items(): print(k, [round(x,4) for x in v] if isinstance(v,tuple) else v)
print('doors',out['doors'])
