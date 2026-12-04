"""Verify illustrated one-prime ranges using exact saturated prime products."""
from fractions import Fraction
from math import comb, isqrt, prod

def primes_to(n):
    sieve = bytearray(b'\1') * (n+1)
    for k in range(2, isqrt(n)+1):
        if sieve[k]:
            sieve[k*k::k] = bytes((n-k*k)//k+1)
    return [k for k in range(2,n+1) if sieve[k]]

def compute(r, x):
    primes = [q for q in primes_to(50000) if q >= r]
    factors = [q for q in primes if q <= x]
    s0 = 1 - Fraction(prod(factors)*r, 2*(r-1)*prod(q-1 for q in factors))
    assert s0 >= Fraction(1,r)
    m = int(x*s0)
    assert m >= 4 and comb(m,2) >= x
    numerator = denominator = 1
    for length, q in enumerate(primes, 1):
        numerator *= q
        denominator *= q-1
        if numerator > 2*denominator:
            break
    else:
        raise ValueError("need a longer prime table")
    log_count = max(m+1,length-1)
    upper = min(2*x**(m-2),2**(log_count-2)+1)
    return m, length, upper

if __name__ == '__main__':
    for r,x in ((13,36),(17,100),(19,148),(23,222),(29,306),(31,378),(37,556),(43,808),(53,1030),(61,1426),(101,3528),(211,17320)):
        m, length, upper = compute(r,x)
        shown = str(upper) if upper.bit_length()<112 else 'at least 2^'+str(upper.bit_length()-1)
        print('r',r,'X',x,'M',m,'required distinct bases in N',length,'covered p',shown)
