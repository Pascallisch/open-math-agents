"""Exact finite controls for the forbidden-order sieve and density constants."""
from fractions import Fraction
from math import gcd,lcm,prod
from sympy import factorint,primerange,divisors,totient
def D(d):return 2*d if d%2 else d//2 if d%4 else d
def M(d,G):return lcm(d,D(d)*prod(p**e for p,e in factorint(G).items() if D(d)%p==0))
cases=exclusions=density=0
for l in primerange(3,290):
    for L in (4,6,8,12,16,20,24,36):
        for G in (2,4,6,12):
            bad=set()
            for d in divisors(L)[1:]:
                if (l-1)%d or (l-1)%M(d,G)==0:continue
                ds=tuple(factorint(d))
                bad.update(q for q in range(1,l) if pow(q,d,l)==1 and all(pow(q,d//p,l)!=1 for p in ds))
            powers={pow(z,G,l) for z in range(1,l)}
            direct=set()
            for q in range(2,l):
                if pow(q,L,l)==1 and (-q)%l not in powers:direct.add(q)
            assert bad==direct,(l,L,G,bad,direct)
            cases+=1;exclusions+=len(bad)
for L,G in ((4,2),(6,2),(8,2),(12,2),(24,4),(16,4),(12,6)):
    ds=divisors(L)[1:]
    n=lcm(*(M(d,G) for d in ds))
    vals=[]
    for x in range(n):
        if gcd(x,n)==1:
            vals.append(1+sum(int(totient(d)) for d in ds if x%d==1 and x%M(d,G)!=1))
    exact=1+sum(1-Fraction(int(totient(d)),int(totient(M(d,G)))) for d in ds)
    assert Fraction(sum(vals),len(vals))==exact
    density+=1
illustrations=0
for q in [7,17,23,31,41,47]:
    assert q%8 in (1,7)
    assert any(l%8==5 for l in factorint((q*q+1)//2))
    illustrations+=1
print(f'{cases} direct modular power-image/order comparisons, excluding {exclusions} residues in total')
print(f'{density} exact average forbidden-class dimensions, {illustrations} explicit sole-odd prime obstructions')
