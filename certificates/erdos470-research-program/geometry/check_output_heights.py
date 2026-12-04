"""Exact tests for input-prime rows and planar constants, plus numerical stress tests."""
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from math import gcd, log, prod


def factor(n):
    result = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            n //= p
            result[p] = result.get(p, 0) + 1
        p = 3 if p == 2 else p + 2
    if n > 1:
        result[n] = 1
    return result


def sig(p, e):
    return (p ** (e + 1) - 1) // (p - 1)


def det(a, b):
    return a[0] * b[1] - a[1] * b[0]


def polygon_area(vertices):
    return abs(sum(det(v, vertices[(i+1) % len(vertices)]) for i, v in enumerate(vertices))) / 2


def convex_hull(points):
    pts = sorted(set(points))
    def chain(seq):
        hull = []
        for x, y in seq:
            while len(hull) >= 2:
                a, b = hull[-2:]
                if (b[0] - a[0]) * (y - a[1]) > (b[1] - a[1]) * (x - a[0]):
                    break
                hull.pop()
            hull.append((x, y))
        return hull
    return chain(pts)[:-1] + chain(reversed(pts))[:-1]


def zonotope(vectors):
    points = [(Fraction(0), Fraction(0))]
    for x, y in vectors:
        points = [(a + s * Fraction(x, 2), b + s * Fraction(y, 2))
                  for a, b in points for s in (-1, 1)]
    return convex_hull(points)


def polar(vertices):
    result = []
    for i, u in enumerate(vertices):
        v = vertices[(i + 1) % len(vertices)]
        d = det(u, v)
        result.append(((v[1] - u[1]) / d, (u[0] - v[0]) / d))
    return result


def check_polygons():
    pool = [(1, 0), (0, 1), (1, 1), (2, 1), (-1, 1), (-2, 1), (-1, -1), (0, -1)]
    seen = ties = 0
    for length in (2, 3, 4):
        for vs in combinations_with_replacement(pool, length):
            d = sum(abs(det(a, b)) for a, b in combinations(vs, 2))
            if d == 0:
                continue
            totals = tuple(map(sum, zip(*vs)))
            b = zonotope(vs)
            z = zonotope([*vs, totals])
            assert polygon_area(b) == d
            assert polygon_area(z) == d + sum(abs(det(v, totals)) for v in vs)
            value = d * polygon_area(polar(z))
            assert value >= 3
            if length == 2:
                assert value == 3
            seen += 1
            ties += value == 3
    print('exact signed zonotopes', seen, 'at sharp area equality', ties)


def prime_rows():
    cases = independent = sharp = dependent_boundary = 0
    for p in (3, 5, 7, 11, 13, 17, 19):
        for e in range(1, 5):
            u = sig(p, e)
            w = factor(u)
            for h in range(1, 121):
                if h % p == 0:
                    continue
                m = 1 + h * p ** e
                a = factor(m)
                support = sorted(set(a) | set(w))
                kpower = 1
                while all(i % (kpower * p) == 0 for i in a.values()):
                    kpower *= p
                assert kpower <= p ** (e - 1)
                av = [a.get(s, 0) // kpower for s in support]
                wv = [w.get(s, 0) for s in support]
                f = [(pow(s, p - 1, p*p) - 1) // p for s in support]
                assert sum(x*y for x, y in zip(f, wv)) % p == p-1
                fa = sum(x*y for x, y in zip(f, av)) % p
                has_minor = any((av[i]*wv[j] - av[j]*wv[i]) % p
                                for i, j in combinations(range(len(support)), 2))
                if kpower < p ** (e-1):
                    assert fa == 0 and has_minor
                    independent += 1
                else:
                    assert fa == -h % p
                    if not has_minor:
                        assert all((x-h*y) % p == 0 for x, y in zip(av, wv))
                        dependent_boundary += 1
                cases += 1
            # The exactly collinear local boundary, without factoring a huge power.
            assert any(v % p for v in w.values())
            assert pow(u, p**(e-1), p**(e+1)) == (1+p**e) % (p**(e+1))
            sharp += 1
    print('Fermat row checks', cases, 'forced independence', independent,
          'collinear boundary', dependent_boundary, 'constructed boundary controls', sharp)


def height_stress():
    ns = elementary = blocks = cross = no_exceptions = 0
    for n in range(3, 120000, 2):
        fs = factor(n)
        us = {p:sig(p,e) for p,e in fs.items()}
        sigma = prod(us.values())
        e = sigma - 2*n
        if e <= 0:
            continue
        ns += 1
        d = gcd(sigma, e)
        a, b = sigma//d, e//d
        no_exceptions += b > 1
        xa, xb, ss = factor(a), factor(b), factor(sigma)
        support = sorted(set(xa) | set(xb) | set(ss))
        x = [xa.get(s,0)-xb.get(s,0) for s in support]
        weights = [log(s) for s in support]
        ls = [ss.get(s,0)*w for s,w in zip(support,weights)]
        lhs = 0.0
        for p,u in us.items():
            uw = factor(u)
            y = [uw.get(s,0) for s in support]
            minors = [(i,j,abs(x[i]*y[j]-x[j]*y[i]))
                      for i,j in combinations(range(len(support)),2)]
            dsum = sum(w*weights[i]*weights[j] for i,j,w in minors)
            if all(w == 0 for _,_,w in minors):
                assert b == 1
                continue
            g = gcd(a-b,u-1)
            if fs[p] > factor(e).get(p,0):
                assert g % p == 0
            term = log(g+1)**2
            assert term <= 4*dsum/3 + 1e-10
            if b == 1:
                l = log(a)
                delta = sum(abs((w - log(u)*z/l)*v) for w,z,v in zip(y,x,weights))/2
                assert term <= 2*l*delta+1e-10
                elementary += 1
            lhs += term
            cross += g > p and g % p == 0
            blocks += 1
        upper = 4/3*sum(abs(z)*w*(log(sigma)-s) for z,w,s in zip(x, weights, ls))
        assert lhs <= upper + 1e-10
    print('odd abundant controls', ns, 'independent blocks', blocks,
          'cross-block gcd gains', cross, 'elementary diamond checks', elementary,
          'nonintegral common rational', no_exceptions)


if __name__ == '__main__':
    check_polygons()
    prime_rows()
    height_stress()
