# AE-C13 scratch: row structure of the actual-excess representation for the C11 controls.
import sys, itertools
from sympy import factorint, divisors
def U(ds):
    s=1
    for d in ds: s|=s<<d
    return s
def members(bs,lim=None):
    out=[];i=0
    while bs:
        if bs&1: out.append(i)
        bs>>=1;i+=1
    return out
controls=[(945,27,5),(1575,25,7),(146685,3,127),(9661275,81,367)]
for N,P,Q in controls:
    S=sum(divisors(N)); E=S-2*N; R=N//(P*Q); j=(E-2)//(2*R)
    p=min(factorint(P)); q=min(factorint(Q))
    A=U(divisors(R)); sR=sum(divisors(R))
    rows=divisors(P*Q)
    print(f"N={N} E={E} P={P} Q={Q} R={R} j={j} sigma(R)={sR} deficiency(R)={2*R-sR}")
    print("  U(R) gaps below 40:",[x for x in range(40) if not (A>>x)&1])
    # minimal row sets T (subsets of divisors of PQ) with E in sum_t t*A
    found=None
    for k in range(1,len(rows)+1):
        hits=[]
        for T in itertools.combinations(rows,k):
            bs=1
            for t in T:
                # bs = bs + t*A
                new=0; a=A; i=0
                while a:
                    if a&1: new|=bs<<(t*i)
                    a>>=1;i+=1
                bs=new & ((1<<(E+1))-1)
            if (bs>>E)&1: hits.append(T)
        if hits:
            print(f"  smallest row sets of size {k}: {hits[:6]}{' ...' if len(hits)>6 else ''} ({len(hits)})")
            break
    four=[1,p,q,p*q]
    four=[t for t in four if t in rows]
    bs=1
    for t in four:
        new=0;a=A;i=0
        while a:
            if a&1: new|=bs<<(t*i)
            a>>=1;i+=1
        bs=new&((1<<(E+1))-1)
    print("  four-row {1,p,q,pq} test:", bool((bs>>E)&1))
    # CRT-structured form E = S(1+p+q) - c - p a + pq b with S=sigma(R)
    A0=sR*(1+p+q); c0=(A0-E)%p
    Al=members(A)
    sols=[(c,a,b) for b in Al for a in Al if (A0-E-p*a+p*q*b)>=0 and (A0-E-p*a+p*q*b) in set(Al)
          for c in [A0-E-p*a+p*q*b]]
    print(f"  CRT form E=S(1+p+q)-c-p*a+pq*b: residue c0={c0} mod {p}; solutions {len(sols)}; first {sols[:3]}")
