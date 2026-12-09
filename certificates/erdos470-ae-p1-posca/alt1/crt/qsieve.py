"""Exact CRT q-sieve + exact test for pair (a,c) on a q-interval [lo,hi].
Sound because every solution q (prime > max modulus) has, for every modulus m, some unit R mod m with F(q,R) ≡ 0 (mod m)
(R prime > max modulus too): so q mod m lies in the admissible set Adm_m. Stage 1: enumerate all q in [lo,hi] whose residues
lie in Adm_m for m in M1 (pairwise coprime, product <= width), via CRT class list. Stage 2: drop q failing any other Adm_m.
Stage 3 (exact): for each survivor q, E = D q^a - s σ(q^{a-1}) > 0 must hold; the equation is g(R) := E R^c - s σ(q^a) σ(R^{c-1}) = d
(derived from F: 2A q^a = E + s σ(q^a)); g is strictly increasing for R >= 1 once g>0 region... we solve exactly by integer bisection
on [1, Rcap] using monotonicity of g on R >= R* (checked), and report any integer R with g(R)=d."""
import numpy as np, math
from math import gcd
def S(p,e): return sum(p**i for i in range(e+1))
def pwv(r,e,m):
    out=np.ones_like(r)
    for _ in range(e): out=(out*r)%m
    return out
def sgv(r,e,m):
    out=np.zeros_like(r); t=np.ones_like(r)
    for _ in range(e+1): out=(out+t)%m; t=(t*r)%m
    return out
def adm(A,s,d,a,c,m):
    r=np.arange(m,dtype=np.int64); un=np.array([gcd(int(t),m)==1 for t in r])
    F=(np.outer((2*A%m)*pwv(r,a,m)%m,pwv(r,c,m))%m - np.outer((s%m)*sgv(r,a,m)%m,sgv(r,c,m))%m - d%m)%m
    ok=(F==0)&np.outer(un,un)
    return ok.any(axis=1)   # boolean table over q mod m
def crt_classes(tabs):
    C=np.array([0],dtype=np.int64); M=1
    for m,t in tabs:
        res=np.nonzero(t)[0].astype(np.int64)
        # x ≡ C (mod M), x ≡ res (mod m): x = C + M*((res - C) * inv(M) mod m)
        inv=pow(M,-1,m)
        C=(C[:,None] + M*(((res[None,:]-C[:,None]%m)*inv)%m)).ravel(); M*=m
    return np.sort(C),M
def exactR(A,s,D,a,c,d,q):
    E=D*q**a - s*S(q,a-1)
    if E<=0: return None
    sq=s*S(q,a)
    g=lambda R: E*R**c - sq*S(R,c-1)
    # g(R)/R^{c-1} = E R - sq*(1+1/R+..) is increasing in R; root near sq/E. Bisection on [1, 2*sq//E + 10]
    lo,hi=1,2*sq//E+10
    while g(hi)<d: hi*=2          # exponential search (g -> +inf); g increasing for R >= R0 checked below
    while lo<hi:
        mid=(lo+hi)//2
        if g(mid)<d: lo=mid+1
        else: hi=mid
    # verify monotone neighbourhood and equality
    # Up-set argument (d>0): h(R)=g(R)/R^{c-1} = E R - sq*σ(R^{c-1})/R^{c-1} is strictly increasing (second term decreasing);
    # where h<0, g<0<d; where h>=0, g=R^{c-1}h is increasing. So {R>=1: g(R)>=d} is an up-set and bisection gives its minimum;
    # an integer root exists iff g(min)=d.
    return lo if g(lo)==d else None
def scan(A,s,D,a,c,d,lo,hi,mods,chunk=1<<22,stage1_frac=8,tabs=None):
    """returns (n_stage1, n_stage3, hits). mods: list of pairwise-coprime moduli (all < every candidate q)."""
    tabs=list(tabs) if tabs is not None else [(m,adm(A,s,d,a,c,m)) for m in mods]
    W=hi-lo+1
    tabs.sort(key=lambda t: math.log(max(t[1].mean(),1e-12))/math.log(t[0]))
    M1=[];P=1
    for m,t in tabs:
        if t.sum()==0: return (0,0,'OBSTRUCTED_mod_%d'%m)
        if P*m<=max(1,W>>stage1_frac): M1.append((m,t)); P*=m
    rest=[(m,t) for m,t in tabs if all(m!=x for x,_ in M1)]
    C,M=crt_classes(M1) if M1 else (np.array([0],dtype=np.int64),1)
    n1=0; surv=[]
    base=lo-(lo%M)
    # step through blocks of M
    step=max(1,chunk//max(1,len(C)))
    for t0 in range(0,(hi-base)//M+1,step):
        ts=np.arange(t0,min(t0+step,(hi-base)//M+1),dtype=np.int64)
        # candidates as Python-safe offsets: q = base + t*M + C ; use offsets relative to base (fit int64 if W<2^62)
        off=(ts[:,None]*M + C[None,:]).ravel()
        q0=lo-base; q1=hi-base
        off=off[(off>=q0)&(off<=q1)]
        n1+=off.size
        for m,t in rest:
            if off.size==0: break
            off=off[t[(off + (base%m))%m]]
        if off.size: surv.extend((base+int(x)) for x in off)
    hits=[]
    for q in surv:
        R=exactR(A,s,D,a,c,d,q)
        if R is not None: hits.append((q,R))
    return n1,len(surv),hits
