"""Independent squarefree enumeration, power-series bounds, and analytic checks."""
from bisect import bisect_left
from fractions import Fraction
from math import gcd, isqrt, lcm, prod
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent


def primes(limit):
    flags = bytearray([1]) * (limit+1)
    for p in range(2, isqrt(limit)+1):
        if flags[p]:
            flags[p*p::p] = bytes((limit-p*p)//p+1)
    return [p for p in range(5, limit+1) if flags[p]]


def constants(levels, scale, has_thirteen):
    limit = max(levels)
    ps = primes(limit)
    b_sum, g_sum = [0]*len(levels), [0]*len(levels)

    def visit(index, d, count, den):
        slot = bisect_left(levels, d)
        b_sum[slot] += count
        g_sum[slot] += scale*count//den
        for j in range(index, len(ps)):
            p = ps[j]
            if p > limit//d:
                break
            w = 3 if p%12==7 or (has_thirteen and p==13) else 1
            visit(j+1, d*p, count*w, den*(p-w))

    visit(0, 1, 1, 1)
    return {d: (sum(b_sum[:j+1]), sum(g_sum[:j+1])) for j,d in enumerate(levels)}


def lower_log(ratio):
    u = ratio-1
    assert 0 < u < 1
    return sum((-1)**(j-1)*u**j/j for j in range(1, 81))


def upper_log(ratio):
    t = (ratio-1)/(ratio+1)
    assert 0 < t < 1
    partial = 2*sum(t**j/j for j in range(1, 150, 2))
    return partial + 2*t**151/(151*(1-t*t))


def check_quadratic_form():
    level = 37
    factors = {1: ()}
    for p in primes(level):
        factors.update({p*d: tup+(p,) for d,tup in list(factors.items()) if p*d <= level})
    w = lambda p: 3 if p%12==7 else 1
    g = {d:prod((Fraction(w(p),p-w(p)) for p in f),start=Fraction(1)) for d,f in factors.items()}
    total = sum(g.values())
    lam = {}
    for d,f in factors.items():
        allowed = sum(value for t,value in g.items() if d*t<=level and gcd(d,t)==1)
        lam[d] = (-1)**len(f)*prod(1+g[p] for p in f)*allowed/total
    assert lam[1]==1 and all(abs(v)<=1 for v in lam.values())
    main = Fraction(0)
    for d in factors:
        for e in factors:
            f = set(factors[d]+factors[e])
            main += lam[d]*lam[e]*Fraction(prod(w(p) for p in f),lcm(d,e))
    assert main*total==1


def run(profile, ratio):
    suffix = '' if profile=='pure' else '-'+profile
    record = json.loads((HERE/('selberg'+suffix+'.json')).read_text())
    base = '-thirteen' if profile=='thirteen' else ''
    start = json.loads((HERE/('billion'+base+'.json')).read_text())
    cap, cut, count, weight = map(int, (HERE/('billion'+base+'-audit.txt')).read_text().split())
    assert (cap,cut,count,weight)==tuple(start[k] for k in ('bound','sieve_limit','count','weight'))
    assert start['scale']==10**15 and cap==10**9 and cut==10000
    levels = sorted({r['level'] for r in record['intervals']})
    table = constants(levels, record['scale'], profile=='thirteen')
    remaining = lower_log(ratio) - Fraction(weight, start['scale'])
    assert cap*remaining > 0
    x = cap
    best = (0,0)
    for row in record['intervals']:
        y, d = row['y'], row['level']
        assert row['x']==x and y==10*x and d<x
        z, s = table[d]
        assert (z,s)==(row['B'],row['G_scaled_lower'])
        remaining -= (upper_log(Fraction(y-1,x-1))*record['scale']/(12*s)
                      + Fraction(z*z,x-1))
        k = row['primes_above']
        assert not k or y*remaining >= k-1
        best = max(best,(k,y))
        x = y
    print(profile, 'verified', best[0], 'distinct primes above', best[1])


if __name__ == '__main__':
    check_quadratic_form()
    run('pure',Fraction(5329,3602))
    run('large',Fraction(80,61))
    run('thirteen',Fraction(16,13))
