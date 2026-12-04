"""Check the local square-block algebra, its valuation, and two exact excess-14 cores."""
from itertools import combinations, product
from math import gcd, prod


def valuation(n, p):
    assert n
    n = abs(n)
    total = 0
    while n % p == 0:
        n //= p
        total += 1
    return total


def geom(q, e):
    return (q ** (e + 1) - 1) // (q - 1)


def check_blocks():
    controls = 0
    for d in (2, 3, 4, 5, 7, 9, 11, 25, 27):
        xs = [q for q in range(3, 16 * d + 1, 2) if (q + 1) % d == 0]
        for qs in combinations(xs, 3):
            for gs in product((1, 2, 3, 5), repeat=3):
                y = prod((-q) ** g for q, g in zip(qs, gs))
                sig = prod(geom(q, 2 * g) for q, g in zip(qs, gs))
                c = sum(g * (g + 1) // 2 * (q + 1) ** 2 for q, g in zip(qs, gs))
                assert (sig - y * (1 + c)) % d**3 == 0
                for q, g in zip(qs, gs):
                    if d in (2, 3, 5, 7, 11):
                        v = valuation(geom(q, 2 * g) - (-q) ** g, d)
                        assert v == 2 * valuation(q + 1, d) + valuation(g * (g + 1) // 2, d)
                if d in (2, 3, 5, 7, 11):
                    vals = [2*valuation(q+1, d) + valuation(g*(g+1)//2, d)
                            for q, g in zip(qs, gs)]
                    actual = valuation(sig - y, d)
                    assert actual >= min(vals)
                    assert vals.count(min(vals)) != 1 or actual == min(vals)
                controls += 1
    return controls


def check_cores():
    for a, root_list, minimal in ((3, [9, 23, 41, 55], 1), (5, [5, 11, 21, 27], 2)):
        h = 3**a * 7**4 * 19**3
        s = geom(3, a) * geom(7, 4) * geom(19, 3)
        assert h % 27 == 0 and s % 27 == 14
        assert valuation(s - 2 * h - 14, 3) == 3
        assert (s - 2 * h - 14) // 27 * pow(s - 4 * h, -1, 3) % 3 == minimal
        power = s & -s
        assert [z for z in range(1, power, 2) if (h * z*z + 7) % power == power//2] == root_list
        for p, roots in ((7, [2, 4]), (19, [7, 11])):
            assert [q for q in range(p) if (q*q + q + 1) % p == 0] == roots
        assert gcd(s, 7) == (1 if a == 3 else 7)
        print('core', a, h, s, 'unsigned product residues', root_list)


if __name__ == '__main__':
    print('square-block product controls', check_blocks())
    check_cores()
