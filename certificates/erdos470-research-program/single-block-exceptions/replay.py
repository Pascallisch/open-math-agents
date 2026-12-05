"""Independent segmented divisor-sum sieve on odd square roots."""
from math import isqrt

bound = 50_000_000_000_000
limit = isqrt(bound)
small_primes = [p for p in range(3,isqrt(limit)+1,2)
                if all(p % q for q in range(3,isqrt(p)+1,2))]
roots = ratios = 0
for lo in range(3,limit+1,131072):
    hi = min(lo+131072,limit+1)
    residual = list(range(lo,hi,2))
    sigma = [1]*len(residual)
    for p in small_primes:
        first = (-lo * pow(2,-1,p)) % p
        for i in range(first,len(residual),p):
            r = residual[i]
            exponent = 0
            while r % p == 0:
                r //= p
                exponent += 1
            residual[i] = r
            sigma[i] *= (p**(2*exponent+1)-1)//(p-1)
    for i,(r,s) in enumerate(zip(residual,sigma)):
        t = lo+2*i
        if r>1:
            s *= r*r+r+1
        y = t*t
        deficiency = 2*y-s
        roots += 1
        if deficiency>0 and y%deficiency==0:
            ratios += 1
            print('t',t,'g',deficiency,'p',2*(y//deficiency)+1)
print('roots',roots,'ratios',ratios)
