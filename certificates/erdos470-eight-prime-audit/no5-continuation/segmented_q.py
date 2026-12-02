"""Check an inclusive q interval for one p without allocating every prime below q."""
from argparse import ArgumentParser
from collections import Counter
from math import gcd, isqrt
from pathlib import Path
import sys

def interval_primes(lo, hi, small_primes):
    first = lo | 1
    if first > hi:
        return []
    flags = bytearray([1])*((hi-first)//2+1)
    for a in small_primes:
        if a == 2:
            continue
        if a*a > hi:
            break
        b = max(a*a, -(-first//a)*a)
        if b%2 == 0:
            b += a
        if b <= hi:
            j = (b-first)//2
            flags[j::a] = bytes((len(flags)-1-j)//a + 1)
    return [first+2*i for i,keep in enumerate(flags) if keep]

def cubic_limit(a, b, lo, hi):
    """Largest q up to hi with b(q+1)^3 > a*q^3, a decreasing ratio."""
    while lo < hi:
        mid = (lo+hi+1)//2
        if b*(mid+1)**3 > a*mid**3:
            lo = mid
        else:
            hi = mid-1
    return lo

def run(args):
    from check_eleven_distinct import M, S, prime_list, second_prime_bound
    from check_eleven_distinct_lower import check_lower_pair
    p=args.p
    assert 105667<=p<160000 and p in prime_list(p)
    m,total=M*p,S*(p+1)
    assert gcd(2*m,total) == 6
    qmin = max(p, total//(2*m-total)) + 1
    qmax = cubic_limit(2*m,total,1,second_prime_bound(p))
    assert total*(qmax+1)**3 > 2*m*qmax**3
    assert total*(qmax+2)**3 <= 2*m*(qmax+1)**3
    print("Feasible q range by strict cubic upper bound:",qmin,qmax,flush=True)
    lo,hi=max(qmin,args.qmin),min(qmax,args.qmax)
    if lo>hi:
        print("Selected q interval is outside the feasible range.")
        return
    small_primes=prime_list(isqrt(hi))
    modulus=8*(total//6)
    residue=-pow(m//3,-1,modulus)%modulus
    counts=Counter()
    for start in range(lo,hi+1,args.batch):
        top=min(start+args.batch-1,hi)
        primes=interval_primes(start,top,small_primes)
        choices=[q for q in primes if gcd(M//3,q+1) == 1]
        part=Counter()
        part["all q primes"]=len(primes)
        part["prime pairs"]=len(choices)
        for q in choices:
            rmod=residue*pow(q,-1,modulus)%modulus
            check_lower_pair(p,q,m,total*(q+1),rmod,modulus,part)
        print("q interval",start,top,dict(part),flush=True)
        counts.update(part)
    print("Total",dict(counts),flush=True)

if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions.")
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("certificates",type=Path)
    parser.add_argument("p",type=int)
    parser.add_argument("qmin",type=int)
    parser.add_argument("qmax",type=int)
    parser.add_argument("--batch",type=int,default=50000)
    args=parser.parse_args()
    if args.batch<1 or args.qmin>args.qmax:parser.error("Supply a nonempty range and a positive batch size.")
    sys.path.insert(0,str(args.certificates.resolve()))
    run(args)
