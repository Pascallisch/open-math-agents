"""Four rational bounds proving the first two possible primes for a nine-prime cofactor."""
from fractions import Fraction
from math import isqrt, prod

def prime(n):
    return n >= 2 and all(n%d for d in range(2,isqrt(n)+1))

def support_maximum(missing, fixed_seven):
    lower = 31 if fixed_seven else 11
    pool = [p for p in range(lower,160) if prime(p) and p!=missing
            and (not fixed_seven or (p+1)%7)]
    ordinary = [p for p in pool if p%3==1][:7 if fixed_seven else 8]
    exceptional = next(p for p in pool if p%9==5)
    support = ([7] if fixed_seven else []) + ordinary + [exceptional]
    assert len(support)==len(set(support))==9
    return sorted(support), prod(Fraction(p+1,p) for p in support)

if __name__=='__main__':
    if not __debug__: raise RuntimeError('enable assertions')
    for missing,fixed_seven in ((19,False),(37,False),(31,True),(61,True)):
        bases,u = support_maximum(missing, fixed_seven)
        assert 3*u < 4
        print('missing',missing,'fixed seven',fixed_seven,'bases',bases,'ratio',u)
