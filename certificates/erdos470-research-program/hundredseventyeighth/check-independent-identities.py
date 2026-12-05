"""Second certificate replay using only integer polynomial convolution."""
from fractions import Fraction
from itertools import permutations
import json
from math import isqrt, prod
from pathlib import Path

def mul(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, u in enumerate(a):
        for j, v in enumerate(b):
            c[i+j] += u*v
    return c

def weighted(a, k):
    return [k*v for v in a]

def add(*seqs):
    n = max(map(len, seqs))
    return [sum(a[i] for a in seqs if i < len(a)) for i in range(n)]

def powers(c):
    return [[1], [c, 1], [c*c,2*c,1]]

def pmul(parts):
    p = [1]
    for a in parts:
        p = mul(p,a)
    return p

sources = Path(__file__).with_name('three-tail-symbolic-certificates.json')
P = [powers(c) for c in (-4,-2,2)]
expected = {(d, e) for d in (9,15,21,33,39,51,57)
            for e in set(permutations((1,2,2)))}
for row in json.loads(sources.read_text()):
    d, ex = row['divides_C'], tuple(row['tail_exponents'])
    expected.remove((d,ex))
    ds = [j for j in range(1,d+1) if d%j==0]
    atoms = [[d*j] for j in ds] + [[0,d//j] for j in ds]
    atoms += [add([-6*d,2*d], weighted(add(*atoms),-1))]
    terms = []
    pairs = set()
    for a, i in row['rows']:
        assert len(a) == 3 and all(0 <= v <= e for v,e in zip(a,ex))
        assert 0 <= i < len(atoms) and sum(a) < sum(ex)
        pair=(tuple(a),i); assert pair not in pairs; pairs.add(pair)
        terms.append(pmul([atoms[i]]+[p[v] for p,v in zip(P,a)]))
    want = add(pmul([[-6*d,2*d]]+[add(*p[:e+1]) for p,e in zip(P,ex)]),
               pmul([[0,-2*d]]+[p[e] for p,e in zip(P,ex)]))
    assert not any(add(*terms, weighted(want,-1)))
assert not expected
print('All 21 polynomial omission identities verified by independent integer convolution.')

primes = [n for n in range(23,128) if all(n%j for j in range(2,isqrt(n)+1))]
assert len(primes) == 23
for k in range(23):
    lower_m = max(97,prod(primes[:k]))
    saturated = prod(Fraction(p,p-1) for p in primes[:k])
    assert saturated < Fraction(3,2)*(1-Fraction(1,lower_m))
lower_c=3*prod(primes)
assert (lower_c-4)**6>10**252
print('Residual M has at least 23 primes; C >=', lower_c)
print('Any abundant residual completion has at least 27 distinct primes and exceeds 10**252.')
