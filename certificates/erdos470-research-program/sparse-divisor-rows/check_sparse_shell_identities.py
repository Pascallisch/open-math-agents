#!/usr/bin/env python3
"""Finite exact controls for signed divisor tensors, row closure, and deletion levels."""
from fractions import Fraction
from itertools import combinations, product
from math import gcd, prod
from sympy import divisors


def signed_options(blocks):
    signs = [(-1, 1)] * len(blocks)
    positive, negative = set(), set()
    for choices in product(*signs):
        coin = prod(pair[(sign + 1) // 2] for sign, pair in zip(choices, blocks))
        bank = positive if prod(choices) == 1 else negative
        assert coin not in bank
        bank.add(coin)
    assert positive.isdisjoint(negative)
    return positive, negative


def tensor_test():
    twins = [(5, 7), (11, 13), (17, 19), (29, 31), (41, 43)]
    used = set()
    options_count = 0
    for length in range(1, 6):
        for selected in combinations(twins, length):
            yes, no = signed_options(selected)
            assert sum(yes) - sum(no) == 2**length
            assert used.isdisjoint(yes | no)
            used.update(yes | no)
            options_count += 1
    print('signed subsets, actual distinct coins', options_count, len(used))


def mixed_tensor_test():
    # Pairs in the SAME pool can overlap as prime supports; the mixed products
    # across different pools retain a unique tuple of underlying divisor coins.
    pools = [[(3*5, 3*7), (11*13, 149)], [(17*19, 17*23), (29*31, 967)]]
    # Both divisions of the first pool have value 6, both of the second 68.
    used = set()
    for x, y in product(*pools):
        yes, no = signed_options((x, y))
        assert sum(yes) - sum(no) == 6*68
        assert used.isdisjoint(yes | no)
        used.update(yes | no)
    print('mixed tensor options, actual coins', 4, len(used))


def residue_test():
    for w in range(2, 17):
        chosen = [n for n in range(2, 100) if gcd(n, w) == 1][:w-1]
        reached = {0}
        for n in chosen:
            reached |= {(x+n) % w for x in reached}
        assert len(reached) == w
    print('complete residue systems', 15)


def exchange_test():
    primes = (11, 13, 17, 19)
    checked = 0
    for es in product((1, 2, 3), repeat=len(primes)):
        H = prod(p**e for p,e in zip(primes,es))
        for f in product(*(range(e+1) for e in es)):
            U = [i for i in range(4) if es[i] > f[i]]
            D = [i for i in range(4) if f[i]]
            if sum(f) < 3 or sum(es)-sum(f)<1:
                continue
            nums = prod(p**i for p,i in zip(primes, f))
            if len(U) >= 2:
                sub = [i for i in D for _ in range(f[i])][:3]
                cases = ((sub,add) for add in combinations(set(U)-set(sub),2))
            else:
                fixed = U[:1]
                cases = ((sub,fixed) for sub in combinations(set(D)-set(fixed),2))
            for sub,add in cases:
                nxt = nums * prod(primes[i] for i in add) // prod(primes[i] for i in sub)
                assert H % nxt == 0 and nums <= 8*11*nxt and nxt < nums
                checked += 1
    print('prime-power exchange instances', checked)


def chain_test():
    checked = 0
    for es in product(range(3), repeat=5):
        n = prod(p**e for p,e in zip((3,5,7,11,13),es))
        for scale in (2,3,4,5,8,12):
            B = 1
            for p,e in zip((3,5,7,11,13), es):
                if e and p > scale*B:
                    break
                B *= p**e
            ds = divisors(B)
            assert all(y<=scale*x for x,y in zip(ds,ds[1:]))
            for z in (2,7,19,51,152):
                V = n//B
                full = {d for d in divisors(n) if d>=z}
                width = Fraction(1,z)
                while True:
                    new = {d for d in divisors(n) if Fraction(1,d)<=width} - full
                    updated = Fraction(1,z)+scale*sum(Fraction(1,d) for d in full | new)
                    if not new and updated == width:
                        break
                    full |= new
                    width = updated
                assert all(d in full for d in divisors(V) if d*B>=z)
                checked += 1
    print('saturated sorted-divisor chains', checked)


if __name__ == '__main__':
    tensor_test()
    mixed_tensor_test()
    residue_test()
    exchange_test()
    chain_test()
