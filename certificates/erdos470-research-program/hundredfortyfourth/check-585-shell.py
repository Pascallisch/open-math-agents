from fractions import Fraction
from math import gcd, isqrt

def prime(n):
 return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
C=585
primes=[p for p in range(437,874) if prime(p)]
assert len(primes)==66 and (primes[0],primes[-1])==(439,863)
ds=[d for d in range(1,C) if C%d==0]
s=sum(ds);S=s+C
assert (s,S)==(507,1092)
bits=1
for d in ds:bits|=bits<<d
A=[i for i in range(s+1) if bits>>i&1]
assert all(bits>>i&1 for i in range(36,472))
assert max(b-a for a,b in zip(A,A[1:]))==2
x=Fraction(S,C)
for p in primes[:37]:x*=Fraction(p,p-1)
assert x<2 and x*Fraction(primes[37],primes[37]-1)>2
blocks=[primes[i]+primes[i+1]-primes[i+37] for i in range(29)]
assert max(blocks)==373 and primes[28]==617
assert gcd(S,2*C)==78 and all(bits>>e&1 for e in (78,156,234,312,390,468))
assert C%39==0 and 585+39==624
print('PASS: pool=66, min abundance rank>=38, max cardinality separation=373, qmin<=617, gcd=78; small excess cases verified')
