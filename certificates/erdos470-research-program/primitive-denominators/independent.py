"""Simultaneously assign all prime bases forced by a residual reduced denominator."""
import argparse
import json
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import gcd, prod
from pathlib import Path

@lru_cache(None)
def factor(n):
    factors = []
    d = 2
    while d*d <= n:
        if n % d == 0:
            power = 0
            while n % d == 0:
                n //= d
                power += 1
            factors.append((d, power))
        d = d+1 if d == 2 else d+2
    if n != 1:
        factors.append((n, 1))
    return tuple(factors)

def sigma_power(p, a):
    return (p**(a+1)-1)//(p-1)

def menu(p, e, b, j):
    opts = []
    while j*(sigma_power(p, e)-1) < 2*b:
        opts.append((p**e, sigma_power(p, e)))
        e += 1
    return opts

def enumerate_family(limit):
    found = {}
    slopes = nodes = 0
    for b in range(3, limit+1, 2):
        mandatory = max(sigma_power(p, a)-1 for p, a in factor(b))
        for j in range(1,(2*b-1)//mandatory+1):
            if gcd(j,b) != 1:
                continue
            slopes += 1
            stack = [(Fraction(2*b+j,b),1)]
            while stack:
                target, n = stack.pop()
                nodes += 1
                if target == 1:
                    if n in found:
                        raise AssertionError("Repeated branch")
                    found[n] = (b,j)
                    continue
                if target < 1 or (n > 1 and target >= 2):
                    continue
                v = target.denominator
                if v%2 == 0 or v == 1 or gcd(v,n) != 1:
                    continue
                forced = factor(v)
                options = [menu(p,e,b,j) for p,e in forced]
                for blocks in product(*options):
                    u = prod(t[0] for t in blocks)
                    s = prod(t[1] for t in blocks)
                    stack.append((target * Fraction(u,s), n*u))
    return slopes, nodes, found

def verify_omissions(path, found):
    archive = json.loads(path.read_text())
    expected = {}
    for b,j,n,s,fs,(d,small) in archive['solutions']:
        assert n not in expected
        expected[n]=(b,j)
        assert prod(p**a for p,a in fs) == n
        assert prod(sigma_power(p,a) for p,a in fs) == s
        assert gcd(n,s)*b == n and s-2*n == j*(n//b)
        assert all(j*(sigma_power(p,a)-1)<2*b for p,a in fs)
        assert n%(b*d) == 0
        omit = [x*(n//(b*d)) for x in small]
        assert len(set(omit))==len(omit) and sum(omit)==s-2*n
        assert all(x>0 and x<n and n%x==0 for x in omit)
    assert expected == found
    return len(expected)

if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('certificate',type=Path)
    args=parser.parse_args()
    limit=json.loads(args.certificate.read_text())['max_b']
    slopes,nodes,numbers=enumerate_family(limit)
    print('denominator ceiling',limit,'slopes',slopes,'grouped nodes',nodes)
    print('exact solutions with checked proper omissions',verify_omissions(args.certificate,numbers))
    print('maximum N',max(numbers))
