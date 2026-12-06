"""Independent threshold row and two-full-row inverse checks."""
from itertools import product
from math import prod,isqrt
def factor(n):
    out=[]
    for p in range(2,isqrt(n)+1):
        e=0
        while n%p==0:n//=p;e+=1
        if e:out.append((p,e))
    return out+([(n,1)] if n>1 else [])
def literal(n):
    return {d for d in range(1,n) if n%d==0}
def rows(n,fac,js):
    active=[i for i,j in enumerate(js) if j]
    H={}; R={}
    for mask in product((0,1),repeat=len(active)):
        high={i for i,bit in zip(active,mask) if bit}
        B=prod(fac[i][0]**js[i] for i in high)
        exps=[a-js[i] if i in high else js[i]-1 if js[i] else a for i,(_,a) in enumerate(fac)]
        h=prod(p**e for (p,_),e in zip(fac,exps))
        H[mask]=h
        R[mask]= sorted(B*d for d in literal(h)|{h} if B*d<n)
    return H,R
def sums(ds,T):
    x=1
    keep=(1<<(T+1))-1
    for d in ds:x=(x|(x<<d))&keep
    return x
def hit(x,S):
    return x>=0 and (S>>x)&1
ncase=mixed=multi=pair=0
for n in range(3,402,2):
    fs=factor(n); ds=literal(n)
    for js in product(*(range(e+1) for _,e in fs)):
        used=[i for i,j in enumerate(js) if j]
        if not used:continue
        _,R=rows(n,fs,js)
        full=[d for z in R.values() for d in z]
        assert len(full)==len(set(full)) and set(full)==ds
        min_mix=min((r[0] for m,r in R.items() if r and sum(m)>1),default=n)
        min_multi=min((r[1] for m,r in R.items() if len(r)>1 and sum(m)==1),default=n)
        ncase+=n-1;mixed+=n-min_mix;multi+=n-min_multi
        if len(used)!=2:continue
        b,c=(fs[i][0]**js[i] for i in used)
        init=R[(0,0)]; rb=[d//b for d in R[(1,0)]]; rc=[d//c for d in R[(0,1)]]
        inv=pow(b,-1,c)
        for T in range(1,min(n,b*c)):
            U=sums([u for u in rb if b*u<=T],T//b)
            V=sums([v for v in rc if c*v<=T],T//c)
            Q=sums([w for w in init if w<=T],T)
            good=False
            for x in range(T+1):
                if not hit(x,Q):continue
                W=T-x;u=(inv*W)%c;v=(W-b*u)//c
                assert 0<=u<c and b*u+c*v==W
                if hit(u,U) and hit(v,V):
                    good=True; break
            assert good==bool(hit(T,sums([d for d in ds if d<=T],T)))
            pair+=1
assert (ncase,mixed,multi)==(120808,17800,43038)
print(ncase,mixed,multi,'Dot matched')
print(pair,'two-row exact inverse controls')
for N,T,js,expected in ((351351,18,(1,1,1,1),{1,3,7,9,11,13}),(255,15,(1,1,1),{1,3,5,15})):
    _,R=rows(N,factor(N),js)
    assert {d for r in R.values() for d in r if d<=T}==expected
    if N==255:assert not hit(T,sums([1,3,5],T))
    print('endpoint',N,T,sorted(expected))
