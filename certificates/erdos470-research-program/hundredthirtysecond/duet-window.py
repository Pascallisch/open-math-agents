# Test the widened center-fold window on actual odd cores.
# Core M: proper sums A with [F, s-F] in A, holes pairwise >= 3 apart, 0,1 in A.  L = s-2F+1.
# Claim W: a fresh odd prime p with p <= min(M,L), p*s+L >= M and
#   (2p <= L) or (M-p <= L and (3p <= M+L or 2p >= M))
# keeps both properties (same F) for M p^a, every a.  Check a=1,2 by exact bitsets; also record what
# happens for p <= min(M,L) outside W (the predicted gap bands).
import sys
from sympy import divisors, primerange, isprime
def props(n):
    ds=divisors(n)[:-1]; b=1
    for z in ds: b|=b<<z
    s=sum(ds); full=(1<<(s+1))-1; h=full^b
    holes=[i for i in range(s+1) if h>>i&1]
    low=[x for x in holes if x<=s//2]
    F=(max(low)+1) if low else 0
    sep = all(b2-b1>=3 for b1,b2 in zip(holes,holes[1:]))
    return s,F,sep,b,holes
def W(p,M,L,s):
    return p<=min(M,L) and p*s+L>=M and (2*p<=L or (M-p<=L and (3*p<=M+L or 2*p>=M)))
def check(M,F,n):
    ds=divisors(n)[:-1]; b=1
    for z in ds: b|=b<<z
    s=sum(ds); h=((1<<(s+1))-1)^b
    center=((1<<(s-2*F+1))-1)<<F
    sep=(h&(h<<1))==0 and (h&(h<<2))==0
    return (center&h)==0 and sep, None
cores=[int(x) for x in sys.argv[1:]]
for M in cores:
    s,F,sep,b,holes=props(M)
    assert b&3==3
    L=s-2*F+1
    print(f"M={M} s={s} F={F} sep={sep} L={L} M/L={M/L:.3f} holes={len(holes)}")
    if not sep or not (0 in range(1) and b&3==3): print("  core fails hypotheses"); 
    tot=okW=badW=0; gapres={}
    for p in primerange(3,min(M,L)+1):
        if M%p==0: continue
        inW=W(p,M,L,s)
        for a in (1,2):
            n=M*p**a
            if (sum(divisors(n))) > 60_000_000: continue
            ok,_=check(M,F,n); tot+=1
            if inW and not ok: badW+=1; print("  COUNTEREXAMPLE",p,a)
            if inW and ok: okW+=1
            if not inW: gapres.setdefault(ok,[]).append((p,a))
    print(f"  in-window checks {okW} ok, {badW} counterexamples; outside-window: fail {len(gapres.get(False,[]))}, pass {len(gapres.get(True,[]))}")
    if gapres.get(False): print("  outside-window failures (first 12):",gapres[False][:12])
