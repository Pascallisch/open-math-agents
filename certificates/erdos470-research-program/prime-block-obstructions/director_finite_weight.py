"""Independent one-sided sum through 10^9 using a deliberately shorter finite sieve."""
from math import gcd, isqrt

limit = 10**9
step = 210
scale = 10**15
sieve_cutoff = 5000

prime_flags = bytearray([1]) * (sieve_cutoff + 1)
prime_flags[:2] = bytes(2)
for prime in range(2, isqrt(sieve_cutoff) + 1):
    if prime_flags[prime]:
        entries = len(prime_flags[prime**2::prime])
        prime_flags[prime**2::prime] = bytes(entries)
primes = [p for p in range(11, sieve_cutoff+1) if prime_flags[p]]

total = count = 0
for a in range(1,step):
    if gcd(a,step) != 1 or a%15 != 1 or a%7 not in (1,3,6):
        continue
    length = 1 + (limit - a)//step
    keep = bytearray([1]) * length
    for p in primes:
        inverse = pow(step,-1,p)
        start = (-a*inverse) % p
        if a + step*start <= p:
            start += p
        keep[start::p] = bytes(len(keep[start::p]))
        if p%7 in (3,5,6):
            start = (-(a+1)*inverse) % p
            keep[start::p] = bytes(len(keep[start::p]))
    for index,flag in enumerate(keep):
        t = a + step*index
        if flag and t>1:
            count += 1
            total += (scale+t-2)//(t-1)
print('surviving primes and possible composites',count)
print('reciprocal weight at scale',scale,':',total)
assert total < 100_000_000_000_000
