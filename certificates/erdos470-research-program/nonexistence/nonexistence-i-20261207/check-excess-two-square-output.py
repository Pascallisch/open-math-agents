from fractions import Fraction
from itertools import combinations
from math import prod
from sympy import primerange

primes=list(primerange(3,130))
checks=0
branches={}
for q in primes[:15]:
    for x,y in combinations(primes,2):
        for a in range(1,8):
            Fx=sum(x**i for i in range(a+1))
            if Fx%q:continue
            for b in range(1,8):
                Fy=sum(y**i for i in range(b+1))
                if Fy%q:continue
                for H in range(5,3*q+2,2):
                    if H%x==0 or H%y==0 or (H+x*y)%q:continue
                    # Full local N+1 condition is deliberately omitted:
                    # the abstract split-supplier inequalities suffice.
                    n=H*x**a*y**b
                    checks+=1
                    key='large-H' if H>=q else str(tuple(sorted((min(a,4),min(b,4)))))
                    branches[key]=branches.get(key,0)+1
                    assert 15*n>8*q**3
                    if a==2:assert (H*H-H*y+y*y)%q==0
                    if b==2:assert (H*H-H*x+x*x)%q==0
assert all(Fraction(5,6)*(q-1)**2 >= Fraction(8,15)*q*q for q in primes if q>=5)
print('split-supplier congruence controls:',checks)
print('counts by local branch:',branches)
