"""Finite square-exponent cylinders and rigorous saturated-index rounding."""
from fractions import Fraction
from itertools import product
from math import gcd, prod
from pathlib import Path
from sys import argv

PRIMES = (3, 13, 23, 29, 31)
FLOORS = (12, 6, 4, 4, 6)
SCALE = 1 << 70
LIMIT = 10**21
P0 = 524309
BASES = 11*prod(PRIMES)

def choices(r, floor):
    even = floor
    while r**(even+1)<LIMIT:
        yield even
        even += 2
    yield -1

def rows():
    options = []
    for r, floor in zip(PRIMES, FLOORS):
        terms=[]
        for e in choices(r,floor):
            if e==-1:
                terms.append((e,Fraction(r,r-1),1))
                continue
            x=r**e
            sigma=(r*x-1)//(r-1)
            if gcd(sigma,BASES//3)>1:
                continue
            terms.append((e,Fraction(sigma,x),gcd(sigma,27)))
        options.append(terms)
    for entries in product(*options):
        fixed_g=prod(g for _,_,g in entries)
        if 18%fixed_g and 6%fixed_g:continue
        ceiling=Fraction(16105,14641)*prod(v for _,v,_ in entries)
        if ceiling*P0**2<=2*(P0-1)**2:continue
        scaled=-(-ceiling.numerator*SCALE//ceiling.denominator)
        yield scaled,[e for e,_,_ in entries]

if __name__=='__main__':
    data=list(rows())
    dest=Path(argv[1])
    dest.write_text(''.join(str(a)+' '+' '.join(map(str,es))+'\n' for a,es in data))
    print('cells',len(data),'tail',sum(-1 in es for _,es in data),'scale',SCALE)
    err=3*SCALE*(Fraction(2,P0**3)+Fraction(5,LIMIT))+3
    print('integer absolute width',-(-err.numerator//err.denominator))
