"""Exact director controls for the signed bounds, their primitive extension and two bases."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, prod
from random import Random


def sigma_power(p, e):
    return (p ** (e + 1) - 1) // (p - 1)


def terminal(ps, es):
    r = len(ps)
    f = prod(p**e for p, e in zip(ps, es))
    g = prod(sigma_power(p, e) for p, e in zip(ps, es))
    affine = sum(ps) + es.count(1) + comb(r, 2)
    return f, g, affine


def two(p, w, a, b):
    q = p + w
    f, g, affine = terminal([p, q], [a, b])
    tests = 0
    for eta in [Q(-1), Q(-3, 4), Q(0), Q(1)]:
        value = affine - 4 * (g - eta) / (g - f)
        if w > 2:
            sign = 1
        elif a == b == 1:
            sign = (3 + 4 * eta > 0) - (3 + 4 * eta < 0)
        else:
            sign = -1 if a == 1 or a == b == 2 else 1
        assert (value > 0) - (value < 0) == sign
        assert abs(value) < Q((w + 1)**2 + 7, 2*p)
        if w == 2 and a == 1 and b > 1:
            assert value == (4*eta - 2*p)/((2*p + 2)*sigma_power(q, b-1) + 1)
        tests += 1
    height = max(4*p**3,p**a,q**b)
    eta_max = min(Q((p+1)*f,height), Q(g*f,height*(g-f)-f))
    base = affine-Q(4*g,g-f)
    bottom = affine-4*(g+eta_max)/(g-f)
    assert bottom*base>0
    assert max(abs(bottom),abs(base))<Q((w+1)**2,2*p)
    return tests


def cluster(ps, es):
    r, u, w = len(ps), ps[0], ps[-1] - ps[0]
    f, g, affine = terminal(ps, es)
    lo, hi = Q((w + 1)**2, 1000*(u+w)), Q(2*r*(w+1)**2, u)
    # The signed expression is affine in the terminal deficiency.
    for signed in [-1, 1]:
        value = affine - Q(r*r*(g-signed), g-f)
        assert lo < value < hi
    # At positive excess, removal of the largest prime power once gives
    # E/D < f(1+a)/(Xa-1). This sharper upper endpoint follows by solving
    # E < 2Cf/X together with the defining identity and a = (g-f)/f.
    height = max(Q(4*u**3, r**3), max(p**e for p,e in zip(ps,es)))
    eta_max = Q(g*f, height*(g-f)-f)
    value = affine - r*r*(g+eta_max)/(g-f)
    assert lo < value < hi


def primes_after(u, n):
    # Exact primality is immaterial to these checks once all inputs are
    # distinct odd integers coprime to three. Use that larger class here.
    out = []
    while len(out) < n:
        if u%6 in (1, 5):
            out.append(u)
        u += 1
    return out


def main():
    count = sum(two(p,w,a,b) for p in (11,13,37,863,999983)
                for w in (2,4,6,8,20,p+1,10*(p+1))
                for a,b in product((1,2,3,4,9,23), repeat=2))
    rng = Random(470)
    clusters = 0
    for r in range(3, 13):
        base = 32*r**3
        for shift in (0, 1, 22, 1000001):
            pool = primes_after(base+shift, r+3)
            layouts = [pool[:r], pool[-r:], sorted(rng.sample(pool, r)),
                       pool[:r-1]+[pool[-1]+6*(base//120)],
                       pool[:r-1]+[pool[-1]+6*(base*base)]]
            for ps in layouts:
                rows = product((1,2,3), repeat=r) if r <= 4 else (
                    [1]*r, [2]*r, [1,3]+[4]*(r-2), [rng.randrange(1,19) for _ in ps])
                for es in rows:
                    cluster(ps, es)
                    clusters += 1
    def variance(row):
        av = Q(sum(row), len(row))
        return sum((t-av)**2 for t in row)/len(row)
    assert min(variance([s+b for s,b in zip([0,2,6,8],mask)])
               for mask in product((0,1),repeat=4)) == Q(29,4)
    for r in range(3, 201):
        u = 32*r**3
        assert sum((r-s)*(3*s-2)**2 for s in range(1,r)) == r*r*(r-1)*(3*r-5)//4
        assert Q(r*r,12*(u-1))+Q(1,u) < Q(1,100)
        t=Q(u,r)
        assert Q(21,20)**2*(1+1/t)/(1-Q(21,80)/t**2)<Q(111,100)
    print("Two-base signed checks:", count)
    print("Two-base primitive endpoint pairs:", count//4)
    print("Cluster layouts and exponent vectors:",clusters)
    print("Three exact envelope endpoints per vector (two signed, one primitive).")
    print("Constant checks at ranks 3 to 200 and 16 compressed four-base patterns.")


if __name__ == "__main__":
    main()
