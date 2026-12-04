"""Independent divisor-sum inversion on every remaining two-adic exponent, without the height sieve."""

import argparse
import json
import os
import subprocess
from collections import Counter
from functools import lru_cache
from math import isqrt
from pathlib import Path


def primes(limit):
    flags = bytearray(b'\x01')*(limit+1)
    for p in range(2,isqrt(limit)+1):
        if flags[p]:
            flags[p*p::p] = b'\0'*len(range(p*p,limit+1,p))
    return [p for p in range(2,limit+1) if flags[p]]


@lru_cache(None)
def omega(n):
    if n == 1:
        return 0
    for p in range(2,isqrt(n)+1):
        if n % p == 0:
            return 1 + omega(n//p)
    return 1


@lru_cache(None)
def mersenne_prime(a):
    if a == 2:
        return True
    if a < 2 or any(a % k == 0 for k in range(2,isqrt(a)+1)):
        return False
    modulus = (1 << a)-1
    value = 4
    for unused in range(a-2):
        value = (value*value-2) % modulus
    return value == 0


@lru_cache(None)
def prime_certificate(p):
    if p <= 1:
        return False
    if p < 10_000_000:
        return all(p % k for k in range(2,isqrt(p)+1))
    result = subprocess.run([os.environ.get('PARI_GP','gp'),'-qf'],input=f'print(isprime({p}));\n',
                            text=True,capture_output=True,check=True,timeout=90)
    assert not result.stderr and result.stdout.strip() in ('0','1')
    return result.stdout.strip() == '1'


def linear_completion(n, total, least, stats):
    if n == 1:
        return total == 1
    if total <= n:
        return False
    twos = (total & -total).bit_length()-1
    odd = total >> twos
    blocks = min(omega(odd),twos)
    if not blocks:
        return False
    if total == n+1:
        # A composite has at least one more divisor than 1 and itself.
        return n >= least and prime_certificate(n)
    if blocks == 1:
        return False

    pair_sum = total-n-1
    disc = pair_sum*pair_sum - 4*n
    if disc >= 0:
        root = isqrt(disc)
        if root*root == disc and root and (pair_sum-root)%2 == 0:
            p,q=(pair_sum-root)//2,(pair_sum+root)//2
            if p>=least and prime_certificate(p) and prime_certificate(q):
                return True
    if blocks < 3:
        return False
    # For three or more fresh primes: T/n <= (1+1/p)^blocks.
    # For p>blocks, (1+1/p)^blocks < 1/(1-blocks/p).
    # The smallest prime is also at most the cube root of n.
    upper = min(blocks*total//(total-n), 1 << ((n.bit_length()+2)//3))
    if upper < least:
        return False
    for d in range(3,odd+1,2):
        if odd%d or omega(odd//d) < 2:
            continue
        a = 1
        while a <= twos-2:
            p = (d << a)-1
            if p > upper:
                break
            if (p>=least and n%p == 0 and (n//p)%p and prime_certificate(p) and
                    linear_completion(n//p,total//(p+1),p+1,stats)):
                return True
            a += 1
    return False


def run(c, smax):
    stats = Counter()
    hits = []
    for s in range(1,smax+1,2):
        # This second search uses the proved global height bound only. It
        # never consumes the first solver's survivors or numerator budget.
        ceiling = 25*((2*c*s-1).bit_length())**2
        short = (2*c*s-1).bit_length()*2
        low = primes(max(11,isqrt(2*s)))
        low_set = set(low)
        pure_small = [(1 << a)-1 for a in primes(short) if mersenne_prime(a)]
        ordinary = sorted(low_set | set(pure_small))
        stats['odd_outputs'] += 1
        for j in range(1,ceiling+1):
            n = (s << j)-c
            stats['exponents'] += 1
            if n <= 1:
                stats['too_small'] += 1
                continue
            known = ordinary
            if s == c:
                # A genuine larger Mersenne divisor must have prime index dividing j.
                more = []
                k = j
                for d in range(2,isqrt(j)+1):
                    if k % d:
                        continue
                    while k % d == 0:
                        k //= d
                    if d > short and mersenne_prime(d):
                        more.append((1 << d)-1)
                if k > short:
                    if k == j and mersenne_prime(k):
                        # n=c(2^j-1). The prime is fresh when it exceeds c.
                        # The selected c are certified nonperfect below.
                        if (1 << k)-1 > c:
                            stats['fresh_singleton'] += 1
                            continue
                    if mersenne_prime(k):
                        more.append((1 << k)-1)
                known = ordinary + more
            rest = n
            total = s << (j+1)
            for p in known:
                if rest % p:
                    continue
                block = 1
                while rest % p == 0:
                    rest //= p
                    block = p*block + 1
                if total % block:
                    break
                total //= block
            else:
                if linear_completion(rest,total,3,stats):
                    hits.append((s,j,n))
        # Nonlinear blocks have a prime factor base at most sqrt(2S).
    return dict(c=c, maximum_odd_part=smax, counts=stats, equations=hits)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('c',type=int)
    parser.add_argument('max_odd_part',type=int)
    parser.add_argument('output',type=Path)
    arg=parser.parse_args()
    assert arg.c%2 and 0<arg.c<=10000
    assert sum(i for i in range(1,arg.c+1) if arg.c%i==0) != 2*arg.c
    result=run(arg.c,arg.max_odd_part)
    arg.output.write_text(json.dumps(result,separators=(',',':'))+'\n')
    print(result, flush=True)
