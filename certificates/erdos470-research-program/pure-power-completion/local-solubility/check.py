"""Replay the deficiency-eight arithmetic and elementary Lucas prime certificates."""
import json
from pathlib import Path
from functools import cache
from math import gcd, isqrt, prod

L = 312
P = 2472417987203
BASE = {3: 2, 313: 1, 79: 4, P: 2}
B = prod(p**e for p, e in BASE.items())
U = (B-7)//2
V = U+4
X = 49537734594639812877325034021121439871

# Only large prime-minus-one factorizations need hints. The rest use trial division.
HINTS = {
    U: [2, 3, 19, 383, 997, 53499254435690435987868937],
    V: [2, 4733, 8502060433, 398139853, 5233023322097],
    53499254435690435987868937: [2, 3, 653, 2539, 149388819861050813],
    149388819861050813: [2, 7, 5335314995037529],
    5335314995037529: [2, 3, 73, 112787819107],
    321728984391968752092127: [2, 3, 41, 257, 2003, 2540627579967311],
    2540627579967311: [2, 5, 439, 12373, 46773673],
}


def trial(n):
    p = 2
    factors = []
    while p*p <= n:
        if n % p == 0:
            factors.append(p)
            while n % p == 0:
                n //= p
        p = 3 if p == 2 else p+2
    if n > 1:
        factors.append(n)
    return factors


@cache
def prime(n):
    if n < 10_000:
        assert n > 1 and all(n % p for p in range(2, isqrt(n)+1))
        return
    factors = HINTS[n] if n in HINTS else trial(n-1)
    rem = n-1
    for p in factors:
        prime(p)
        assert rem % p == 0
        while rem % p == 0:
            rem //= p
        assert any(pow(a, n-1, n) == 1 and gcd(pow(a, (n-1)//p, n)-1, n) == 1
                   for a in range(2, 100))
    assert rem == 1


def sigma(blocks):
    return prod((p**(e+1)-1)//(p-1) for p, e in blocks.items())


def geom(x, m):
    total = 1
    for _ in range(L):
        total = (1+x*total) % m
    return total


def main():
    rows = [({2885431411: 10}, (52, 130)), ({40264827907: 10}, (13, 130)),
            ({9049: 4, 2493587: 2}, (130, 143)), ({79: 4, 20210096483: 2}, (130, 143))]
    for tail, expected in rows:
        blocks = {3: 2, 313: 1, **tail}
        for p in blocks:
            prime(p)
        b = prod(p**e for p, e in blocks.items())
        s = sigma(blocks)
        assert ((2*b-8) % 169, s % 169) == expected
        print('Excluded mod 169', tail, expected)
    # Literal recurrence over every unit residue and a full 312-term period.
    for x in range(1, 169):
        if x % 13:
            assert pow(x, L, 169) == 1
            assert geom(x, 13) == 1
    assert pow(3, L, 169) == 1 and (3**3-1)//2 == 13
    for p in [*BASE, U, V, 2, 13, 19, 157, 39449441, 321728984391968752092127]:
        prime(p)
    s = sigma(BASE)
    h = L*s
    assert s == 2*13*19*157*39449441*321728984391968752092127
    assert s < 2*B and gcd(s, B) == 1
    assert gcd(X*geom(X, h), h) == 1
    assert (2*B*pow(X, L, h)-8-s*geom(X, h)) % h == 0
    assert gcd((B*pow(X, L, h)-7)*(B*pow(X, L, h)+1), h//16) == 1
    assert [i for i in range(1, 31) if B*U*V % i == 0] == [1, 3, 9]
    assert (B*pow(X, L, 4)) % 4 == 1 and U % 2 == V % 2 == 1
    assert s % 79 == 9 and B % 79 == 0 and all(p % 79 != 1 for p in BASE)
    assert pow(313, 39, 79) == 1 and pow((-8*pow(9, -1, 79)) % 79, 39, 79) == 78
    print('B, sigma(B), U, V:', B, s, U, V)
    print('CRT certificate x, H=312*sigma(B):', X, h)
    print('Geometric sum at x mod H:', geom(X, h))
    print('Deficiency-eight congruence and both coprimality conditions verified.')
    print('Pure new exponents 313^a-1 excluded modulo 79, all ranks.')
    large = 9*313*17047**4*2159636974787**2
    outputs = (2,13,157,95467,84453435623223761,48854911779665276071)
    hints = json.loads(Path(__file__).with_name('large-prime-hints.json').read_text())
    HINTS.update({int(n): fs for n,fs in hints.items()})
    for n in [3,313,17047,2159636974787,(large-7)//2,(large+1)//2,*outputs]:
        prime(n)
    sl = sigma({3:2,313:1,17047:4,2159636974787:2})
    assert prod(outputs)==sl and gcd(large,sl)==1 and sl<2*large
    assert all(n % 313 != 1 for n in (3,313,17047,2159636974787))
    assert all(pow(n,156,313)==1 for n in outputs if n!=2)
    print('The new pure seed and both of its initial exterior primes are certified.')


if __name__ == '__main__':
    main()
