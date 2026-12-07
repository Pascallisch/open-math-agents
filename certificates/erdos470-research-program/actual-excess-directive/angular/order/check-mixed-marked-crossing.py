"""Replay the size-assisted certificate for odd square cofactors at the crossing."""
from fractions import Fraction
from math import prod
from pathlib import Path
from runpy import run_path
import json

w = Path(__file__).resolve().parent
checker = run_path(str(w/'check-mixed-local.py'))
certify = checker['certify']
index = checker['index']
source = json.loads((w/'mixed-wide-certificate.json').read_text())
checker['packet'].update(source)
height_primes = {3,5}
read_primes = set()
leaf_bounds = []


def check(node, chosen, missing, prefix):
    den = (Fraction(71,41) / prefix).denominator
    if node.get('stop') == 'abundance':
        needed = node['mandatory']
        assert len(set(needed)) == len(needed)
        for p in needed:
            certify(p)
            assert den % p == 0 and p not in chosen and p not in missing
        read_primes.update(needed)
        leaf_bounds.append(prefix * prod(index(p,2) for p in needed))
        return
    p = node['p']
    certify(p)
    read_primes.add(p)
    assert den % p == 0
    if node.get('stop') == 'valuation':
        assert p in chosen or p in missing
        return
    assert p not in chosen and p not in missing
    assert set(node['branches']) == {'2','4'}
    height_primes.add(p)
    for h in (2,4):
        check(node['branches'][str(h)], chosen | {p:h}, missing, prefix*index(p,h))


for a in (0,2,4):
    for b in (0,2,4):
        chosen = {p:e for p,e in ((3,a),(5,b)) if e}
        check(source['trees'][f'{a}-{b}'],chosen,{3,5}-chosen.keys(),
              prod((index(p,e) for p,e in chosen.items()),start=Fraction(1)))
assert min(leaf_bounds) == Fraction(34789093,16936075) > 2
assert len(height_primes) == 37 and len(read_primes) == 44
assert all(all((3*p-4)%v for v in read_primes) for p in (3581,14897,25229))
print('threshold', min(leaf_bounds))
print('heights',len(height_primes),sorted(height_primes))
print('additional valuations',sorted(read_primes-height_primes))
