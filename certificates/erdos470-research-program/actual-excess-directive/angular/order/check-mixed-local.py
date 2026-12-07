"""Verify prime proofs and every possible height in the finite contradiction tree."""
from fractions import Fraction
from math import gcd, prod
from pathlib import Path
import json

packet = {}
alpha = Fraction(71, 41)
certified = {2}
used = {3, 5}
counts = {'splits': 0, 'valuation leaves': 0, 'index leaves': 0}


def certify(p):
    if p in certified:
        return
    row = packet['lucas'][str(p)]
    factors = {int(q): a for q, a in row['predecessor'].items()}
    assert p > 2 and all(2 <= q < p and a >= 1 for q, a in factors.items())
    assert prod(q**a for q, a in factors.items()) == p - 1
    base = row['base']
    assert pow(base, p - 1, p) == 1
    for q in factors:
        certify(q)
        assert gcd(pow(base, (p - 1) // q, p) - 1, p) == 1
    certified.add(p)


def index(p, a):
    return Fraction(p**(a+1) - 1, (p - 1) * p**a)


def visit(node, blocks, forbidden, prefix, forced_seed):
    if forced_seed:
        den = prefix.numerator
    else:
        den = (alpha / prefix).denominator
    p = node['p']
    certify(p)
    used.add(p)
    if node.get('stop') == 'valuation':
        assert ((p in forbidden or p in blocks) and den % p == 0) or den % p**5 == 0, (blocks, p, den, "leaf")
        counts['valuation leaves'] += 1
        return
    assert node.keys() == {'p', 'branches'}
    assert p not in blocks and p not in forbidden and (den % p == 0 or (forced_seed and p == 41))
    allowed = {2, 4} if den % p**3 else {4}
    assert allowed <= set(map(int, node['branches'])), (blocks,p,den,"missing height")
    counts['splits'] += 1
    for height in allowed:
        visit(node['branches'][str(height)], blocks | {p: height}, forbidden, prefix * index(p, height), forced_seed)


def replay(forced_seed):
    source = "mixed-input-certificate.json" if forced_seed else "mixed-local-certificate.json"
    packet.update(json.loads(Path(__file__).with_name(source).read_text()))
    certified.clear()
    certified.add(2)
    counts.update({k:0 for k in counts})
    used.clear()
    for a in (0,2,4):
        for b in (0,2,4):
            blocks = {p:h for p,h in ((3,a),(5,b)) if h}
            forbidden = {3,5} - blocks.keys()
            prefix = prod((index(p,h) for p,h in blocks.items()),start=Fraction(1))
            visit(packet['trees'][f'{a}-{b}'], blocks, forbidden, prefix, forced_seed)
    print('known input base' if forced_seed else 'reduced denominator', counts)
    print(len(used), sorted(used))


if __name__ == '__main__':
    replay(False)
    replay(True)
