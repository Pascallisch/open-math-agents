"""Generate all deficient 31-smooth square-core boxes allowing two fresh primes."""
from fractions import Fraction
from math import prod
import sys

primes=(3,5,7,11,13,17,19,23,29,31)

def boxes(h,sigma,upper,exponents,active,fixed_sigma):
    if sigma>=2*h or upper*37*41<=2*36*40:
        return
    if upper<2:
        yield h,sigma,upper,exponents,active,fixed_sigma
        return
    next_power,j=min((primes[i]**(exponents[i]+1),i) for i in active)
    p=primes[j]
    local=(next_power-1)//(p-1)
    yield from boxes(h,sigma,upper*Fraction(next_power-1,next_power),exponents,
                    tuple(i for i in active if i!=j),fixed_sigma*local)
    higher=list(exponents)
    higher[j]+=2
    yield from boxes(h*p*p,sigma//local*((next_power*p*p-1)//(p-1)),upper,
                    tuple(higher),active,fixed_sigma)

if __name__=='__main__':
    rows=sorted(boxes(1,1,prod(Fraction(p,p-1) for p in primes),
                      (0,)*len(primes),tuple(range(len(primes))),1),
                key=lambda r:r[2],reverse=True)
    assert len(rows)==131
    print('square cores',len(rows),'maximum smaller-prime cap',int(4/(2-rows[0][2])))
    if len(sys.argv)>1:
        with open(sys.argv[1],'w') as output:
            for j,(h,sigma,upper,exponents,active,fixed_sigma) in enumerate(rows):
                print(j,h,sigma,upper.numerator,upper.denominator,fixed_sigma,*exponents,
                      sum(1<<i for i in active),file=output)
