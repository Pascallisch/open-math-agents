"""Lemma B (repaired). F=[g,M] U [P+g,S-g], M=P-d-g, W0=M-g+1, S=2P-d.
Hypotheses: y_0<...<y_n integers; (A) every consecutive gap l has l*q <= S-2g+1;
(B) n>=1 (two or more points) and every y_j has another y_i with |y_i-y_j|*q <= W0;  (C) q >= d+2g-1 (bridging);  W0>=1.
Claim: union_j (F+q*y_j) contains [g+q*y_0, S-g+q*y_n].
Brute-force check on random abstract instances; also the director's control (fails (C))."""
import random
def cover(P,d,g,q,Y):
    S=2*P-d; M=P-d-g; s=set()
    for y in Y:
        s.update(range(g+q*y,M+q*y+1)); s.update(range(P+g+q*y,S-g+q*y+1))
    lo=g+q*min(Y); hi=S-g+q*max(Y)
    return [t for t in range(lo,hi+1) if t not in s]
def hyp(P,d,g,q,Y):
    S=2*P-d; M=P-d-g; W0=M-g+1; Y=sorted(Y)
    A=all((b-a)*q<=S-2*g+1 for a,b in zip(Y,Y[1:]))
    B=len(Y)>=2 and all(any(z!=y and abs(z-y)*q<=W0 for z in Y) for y in Y)
    return A,B,q>=d+2*g-1,W0>=1
print('director control g=3,P=25,d=3,q=3,Y={0,1}: hyp(A,B,C,W0)=',hyp(25,3,3,3,[0,1]),'missing=',cover(25,3,3,3,[0,1]))
rng=random.Random(1); n_ok=n_tested=n_noC_fail=0
for _ in range(600000):
    g=rng.randint(1,12); d=rng.randint(1,12); P=rng.randint(2*g+d+2,120)
    q=rng.randint(1,40); n=rng.randint(1,6)
    Y=sorted(set(rng.randint(0,25) for _ in range(n)))
    A,B,C,W=hyp(P,d,g,q,Y)
    if not (A and B and W): continue
    miss=cover(P,d,g,q,Y)
    if C:
        n_tested+=1; assert not miss,(P,d,g,q,Y,miss); n_ok+=1
    elif miss: n_noC_fail+=1
print(f'random instances satisfying A,B,C: {n_tested}, all covered: {n_ok==n_tested}; instances with A,B but not C that fail: {n_noC_fail}')
# physical application: q>T=2P/d>=P/15 and P>=H give q>d+1907 for d in {6,18,30}
from math import prod
H=prod(p**e for p,e in ((3,2),(5,1),(7,1),(317,4),(967,1),(991,1),(997,1),(1033,1),(1051,1),(1087,1),(1951,1),(68311,1),(173592403,1),(88494327859513,1)))
for d in (6,18,30): assert 2*H//d > d+2*954-1
print('physical (C): q > T = 2P/d >= 2H/d > d+2g-1 for d=6,18,30: True')
