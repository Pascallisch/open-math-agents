"""Three strict crossings with a cofactor index ruled out by the local tree."""
from math import gcd, isqrt
from pathlib import Path
import json

tree = json.loads(Path(__file__).with_name('mixed-local-certificate.json').read_text())['trees']


def labels(node):
    yield node['p']
    for child in node.get('branches', {}).values():
        yield from labels(child)


def geom(p, e):
    return (p**(e+1)-1)//(p-1)


def prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n)+1))


primes = {p for root in tree.values() for p in labels(root)}
input_tree=json.loads(Path(__file__).with_name('mixed-input-certificate.json').read_text())['trees']
marked={v for root in input_tree.values() for v in labels(root)}
assert len(primes) == 228 and len(marked)==213
for p in (3581, 14897, 25229):
    q = 3*p*p-4*p-8
    A, B = 3*p-4, 3*p-1
    h = B//2
    assert B == 2*h and h % 41 == 0 and prime(p) and prime(q) and gcd(A,h) == 1
    assert gcd(p*q,B)==gcd(A,B)==1
    assert all(A % v for v in primes | marked) and A%2==h%2==1
    shifts = [A*geom(p,i)*geom(q,j)-B*p**i*q**j for i,j in ((2,2),(3,1),(3,2))]
    assert max(shifts[:2]) < 0 < shifts[2]
    print(p, q, h, A, shifts)
