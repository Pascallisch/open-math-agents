"""Finite cross-checks only; the result is the analytic proof."""
from pathlib import Path
from runpy import run_path
from math import isqrt
R=run_path(str(Path(__file__).resolve().parents[1]/'threehundredsixtyfirst'/'carry_lattice.py'))
graph,divisors,sums,mask=[R[k] for k in ('verdict','divisors','sums','lattice')]
prime=lambda n:n>=2 and all(n%d for d in range(2,isqrt(n)+1))
# Artificial two-hole digit models, not claims that any given A is a core.
controls=0
for D in (6,12,18,24,30,36):
    for A in range(33,180,6):
        if A<2*D+18:continue
        T=A-D
        P=set(range(T+1))-{2,T-2}
        Full=P|{A+y for y in P}
        for p in (T-4,T+2,T+4):
            # Exact abstract digits; no primality assumed in this model.
            for u in (1,2):
                bits=1
                for i in range(u+1):
                    op=0
                    for y in (Full if i<u else P):
                        op|=bits<<(p**i*y)
                    bits=op
                total=T*p**u+(A+T)*sum(p**i for i in range(u))
                lattice=mask(3,0,total)
                if p<=T+2:
                    assert bits&lattice==lattice
                else:
                    assert (T+3)%3==0 and not ((bits>>(T+3))&1)
                controls+=1
print('abstract digit models, literal heights 1 and 2:',controls)
for A,D in ((315,6),(1155,6),(35595,54)):
    T=A-D
    assert sum(divisors(A))==2*A-D
    assert sums(divisors(A)[:-1])==((1<<(T+1))-1)^((1<<2)|(1<<(T-2)))
    bases=[p for p in range(T-(24 if A<2000 else 4),T+11,2) if prime(p) and A%p]
    rr=[]
    for p in bases:
        yes,n,C,w=graph(A,3,p)
        assert yes==(p<=T+2)
        rr.append((p,yes,w))
    print('actual core',A,'boundary prime checks',rr)
# Independent arithmetic cross-check of the three-escape threshold and four-base cap.
checks=0
for s in range(9,250):
    for d in (7,8,18,27,117):
        gap=2*(s+d)*(s+1)*(s+3)*(s+5)-(2*s+d)*(s+2)*(s+4)*(s+6)
        assert gap>0
        checks+=1
for a in range(11,2000,2):
    p=4*a-3  # first odd integer above the proposed four-base cap 4a-5
    assert (p+6)*(a-1)**2 < (p-2)*a*a
    assert a*(2*a)*(2*a+2)-(a-1)*(2*a+1)*(2*a+3)==5*a+3
print('saturation polynomial checks',checks)
