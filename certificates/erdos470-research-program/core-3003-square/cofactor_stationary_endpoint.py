"""Verify the one-bit stationary remainder table from actual divisor sums."""
import json
from math import gcd, isqrt
from cofactor_normalized_divisors import divisors, subsets


V = 3003**2
G = 819
S = V - G
W0 = V//G


def prime(n):
    return n >= 2 and all(n%d for d in range(2,isqrt(n)+1))


def holes(coins):
    ranges = [(a, min(b, V+6)) for a, b in subsets(coins) if a <= V+6]
    endpoints = [(-1,-1), *ranges, (V+7,V+7)]
    return {r for (_, a), (b, _) in zip(endpoints, endpoints[1:])
            for r in range(a + 1, b) if r % 2 and gcd(r,G) == 1}


def main():
    assert prime(V+2) and prime(V+4) and not prime(V+6)
    middle = {S+h for h in range(1,G,2) if gcd(h,G) == 1}
    assert len(middle) == 216
    expected = {5,S-5,V+2} | middle
    counts = {}
    for mask in range(4):
        coins = divisors(V)
        if mask & 1:
            coins.append(V+2)
        if mask & 2:
            coins.append(V+4)
        actual = holes(coins)
        assert actual == (expected-{V+2} if mask & 1 else expected)
        counts[mask] = len(actual)
    identities = 0
    for z in range(1,100,2):
        w = W0*z*z
        for c in range(2,200,2):
            p = 2*w+c-1
            q = p*(2*w-W0)//c
            j = c*(q+1)-p*(2*w-W0)
            assert 0 < j < c and j % 2 == 1
            residual = p*V-G*j-q
            modulus = G*c+1
            assert modulus*(p+q+1) == (p+1)*(G*p+1)-residual
            assert ((G-1)**2+4*G*residual-(2*G*p+G+1)**2) % modulus == 0
            identities += 1
    print(json.dumps(dict(V=V, early=[5,S-5], middle_count=len(middle),
                          conditional=V+2, masked_counts=counts,
                          verified_integer_identities=identities),separators=(',',':')))


if __name__ == '__main__':
    main()
