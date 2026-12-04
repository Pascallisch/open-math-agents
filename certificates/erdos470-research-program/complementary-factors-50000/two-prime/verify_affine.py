"""Verify the submitted arithmetic trees with elementary integer operations."""
from fractions import Fraction
from functools import lru_cache
from math import gcd, lcm, prod
from pathlib import Path
import json


@lru_cache(None)
def factors(n):
    out = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            n //= p
            out[p] = out.get(p, 0) + 1
        p = 3 if p == 2 else p + 2
    if n > 1:
        out[n] = 1
    return out


def sigma(n):
    return prod((p**(i+1)-1)//(p-1) for p, i in factors(n).items())


def v2(n):
    return (n & -n).bit_length()-1


def certified(q, ratio, node, required, exact):
    if 'open' in node:
        return False
    s = prod((p**(k+1)-1)//(p-1) for p, k in exact.items())
    a, b = ratio.as_integer_ratio()
    forced = lcm(required, b*s//gcd(s, a))
    reason = node.get('reason')
    if reason == 'denominator':
        assert gcd(forced, 2*q) > 1
        return True
    for p, k in factors(forced).items():
        if v2(sigma(p**k)) > v2(a):
            forced *= p
    if reason == 'exponent':
        assert any(forced % (p**(k+1)) == 0 for p, k in exact.items())
        return True
    c = node['core']
    assert c > 0 and forced % c == 0 and gcd(c, q) == 1
    if reason == 'abundancy':
        assert Fraction(sigma(c), c) > ratio
        return True
    if reason == 'layers':
        pieces = node['coreterms']
        digits = node['qterms']
        for v, terms in [(c*q, pieces), (q, digits)]:
            assert len(terms) == len(set(terms))
            assert all(isinstance(t, int) and t > 0 and v % t == 0 for t in terms)
        assert sum(pieces)+(ratio*c-sigma(c))*sum(digits) == 2*c
        return True
    p, e, f = node['split'], node['from'], node['tail_exponent']
    assert factors(p) == {p: 1} and e == factors(c)[p] and p not in exact
    assert e < f and len(node['children']) == f-e
    results = [certified(q, ratio, node['tail'], c*p**(f-e), exact)]
    for k, child in zip(range(e, f), node['children']):
        results.append(certified(q, ratio, child, c*p**(k-e), dict(exact) | {p: k}))
    return all(results)


root = Path(__file__).resolve().parent
trees = json.loads((root/'affine-first.json').read_text())
baseline = json.loads((root/'input.json').read_text())
assert set(map(int, trees)) == {r['q'] for r in baseline['surviving_complements']
                                 if len(factors(r['q'])) == 2}
remaining = []
for text, tree in trees.items():
    q = int(text)
    ratio = Fraction(2*(q+1), sigma(q))
    if not certified(q, ratio, tree, ratio.denominator, {}):
        remaining.append(q)
print('Input', len(trees), 'closed', len(trees)-len(remaining),
      'remaining', len(remaining), 'first remaining', min(remaining))
