"""Independent necessary q-range and p-only size-bound audit (Python standard library)."""
from argparse import ArgumentParser
from bisect import bisect_right
from fractions import Fraction
from math import gcd, isqrt, prod

pa = ArgumentParser(description=__doc__)
pa.add_argument("lower", type=int)
pa.add_argument("upper", type=int)
args = pa.parse_args()
assert 112000 <= args.lower <= args.upper < 160000
small = (3,7,11,17,19,23,29)
core = prod(small)
sigma = prod(x+1 for x in small)

def sieve(n):
    arr=bytearray(b'\1')*(n+1)
    arr[:2]=b'\0\0'
    for i in range(2,isqrt(n)+1):
        if arr[i]:arr[i*i:n+1:i]=b'\0'*((n-i*i)//i+1)
    return [i for i,b in enumerate(arr) if b]

def exact_ceiling(p):
    """Largest integer q such that even a repeated q tail would be abundant."""
    a,b=2*core*p,sigma*(p+1)
    def above(q):return b*(q+1)**3 > a*q**3
    lo,hi=1,p
    while above(hi):hi*=2
    while hi-lo>1:
        mid=(lo+hi)//2
        if above(mid):lo=mid
        else:hi=mid
    return lo

def simple_ceiling(p):
    b=sigma*(p+1)
    return (3*b+(4*b)//p)//(2*core*p-b)

primes=sieve(simple_ceiling(args.lower))
qs=[p for p in primes if all((p+1)%v for v in small[1:])]
ps=[p for p in primes if args.lower<=p<=args.upper]
eligible=[p for p in ps if gcd(p+1,core//3)==1]
precise=covered=0
for p in eligible:
    assert gcd(2*core*p,sigma*(p+1)) == 6
    b=sigma*(p+1)
    lo=max(p,b//(2*core*p-b))
    hi=exact_ceiling(p)
    assert hi<=simple_ceiling(p)<=simple_ceiling(args.lower)
    precise+=bisect_right(qs,hi)-bisect_right(qs,lo)
    covered+=bisect_right(qs,simple_ceiling(p))-bisect_right(qs,lo)

admissible=[q for q in qs if 105667<=q<args.lower]
most=admissible[-1]
a=Fraction(2*core-sigma,sigma)+Fraction(6,sigma*105667**4)
x=Fraction(1,most)
assert a/4<x<a
print("First primes:",len(ps),"eligible:",len(eligible))
print("Pairs from exact cubic bound:",precise,"from verifier's containing interval:",covered)
print("Remaining first primes:",sum(105667<=p<args.lower for p in primes),"eligible:",len(admissible),"largest eligible:",most)
print("Lower bound floor:",int(27*core/(x*(a-x)**3)))
