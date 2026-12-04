"""Sharp deficient smooth-body index with gcd(h,sigma(h))=1, arbitrary powers."""
import sys
from fractions import Fraction
from math import isqrt, prod

def check(cap):
    primes=tuple(p for p in range(3,cap+1,2) if all(p%d for d in range(2,isqrt(p)+1)))
    best=Fraction(1)
    winner=None
    nodes=0
    def visit(powers,active,lo,hi,forbidden):
        nonlocal best,winner,nodes
        nodes+=1
        if lo>=2 or hi<=best:
            return
        if not any(power>1 and p in forbidden for power,p in zip(powers,primes)):
            # A forbidden open base of exponent zero is necessarily absent.
            remove=[i for i in active if primes[i] in forbidden]
            if remove:
                for i in remove:
                    hi*=Fraction(primes[i]-1,primes[i])
                active=tuple(i for i in active if i not in remove)
            if hi<=best:
                return
            if hi<2:
                # Simultaneously approach saturation in all active axes, taking exponents
                # with each divisor sum 1 mod every other selected prime (see proof).
                best=hi
                winner=[(p, None if i in active else power) for i,(p,power) in enumerate(zip(primes,powers))]
                return
            assert active
            i=min(active,key=lambda j:primes[j]*powers[j])
            p=primes[i];v=powers[i];start=p*v
            sigma=(start-1)//(p-1)
            new_forbidden=forbidden|{q for q in primes if sigma%q==0}
            visit(powers,tuple(j for j in active if j!=i),lo,hi*Fraction(start-1,start),new_forbidden)
            higher=powers[:];higher[i]=p*v
            visit(higher,active,lo*Fraction(p*start-1,p*(start-1)),hi,forbidden)
    visit([1]*len(primes),tuple(range(len(primes))),Fraction(1),prod(Fraction(p,p-1) for p in primes),set())
    print('cutoff',cap,'nodes',nodes,'sharp upper',best,'exterior coefficient',2/(2-best),'fixed powers or saturated bases',winner,flush=True)

if __name__=='__main__':
    for cap in map(int,sys.argv[1:]):
        check(cap)
