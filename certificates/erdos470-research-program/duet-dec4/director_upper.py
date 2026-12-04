"""Complete the upper-end abundance comparison for Duet's 584-prime endpoint."""
from math import gcd, isqrt, prod

A,B=147665553408,147793734935
limit=700000
sieve=bytearray([1])*(limit+1)
sieve[:2]=bytes(2)
for p in range(2,isqrt(limit)+1):
    if sieve[p]:sieve[p*p::p]=bytes(1+(limit-p*p)//p)
eligible=[p for p in range(665304,limit+1) if sieve[p] and gcd(p+1,B)==1]
small=[p for p in eligible if p<=665813]
tail=[p for p in eligible if p>665813][:584]
assert (len(small),small[0],small[-2],small[-1])==(21,665311,665803,665813)
assert len(tail)==584 and (tail[0],tail[-1])==(665843,680213)
assert A*prod(p+1 for p in tail)<B*prod(tail)
print('The 584 smallest eligible primes above 665813 have insufficient index. There are exactly 21 eligible primes at most 665813.')
