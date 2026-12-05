"""Reproduce finite controls for the gap-two construction without large bitsets."""
from math import isqrt


def prime(p):
    return p > 1 and not any(p % d == 0 for d in range(2, isqrt(p)+1))


def divisors(factors):
    d = [1]
    for p,e in factors.items():
        d = [a*p**j for a in d for j in range(e+1)]
    return sorted(d)


def shape(factors):
    d = divisors(factors)
    s = g = 0
    for c in d[:-1]:
        g = max(g,c-s)
        s += c
    return d[-1],s,g,d[:-1]


def has(coins,n):
    b = 1
    for c in coins:
        if c <= n:
            b |= b<<c
    return bool(b>>n & 1)


def check_center(a):
    t = 3**a
    n,s,g,d = shape({3:a,5:1})
    H = (3*t-5)//2
    assert (n,s,g) == (5*t,4*t-3,2)
    assert not has(d,H) and not has(d,s-H)
    assert all(has(d,v) for v in range(H+1,s-H))
    return H


for a in range(1,7):
    check_center(a)

for a,q in ((2,13),(3,41)):
    H = check_center(a)
    factors = {3:a,5:1}
    p = q
    assert H < p < 2*H and prime(p)
    past = []
    while True:
        M,s,g,d = shape(factors)
        assert 0 < M-s and g==2 and not has(d,H)
        factors[p] = 1
        past.append(p)
        N,snew,gnew,dnew = shape(factors)
        assert gnew == 2 and not has(dnew,H)
        if snew>N:
            break
        p += 2
        while not prime(p):
            p += 2
    assert (M-s)*(p+1)<2*M
    for j in factors:
        f = factors.copy()
        f[j] -= 1
        x,sx,_,_ = shape(f)
        assert sx<x
    remain = snew-N
    picked = []
    for c in reversed(dnew):
        if c <= remain:
            remain -= c
            picked.append(c)
    assert remain == 0 and sum(picked) == snew-N
    print('a',a,'tail',past,'M',M,'D(M)',M-s,'N',N,'excess',snew-N,'hole',H,'gap',gnew)
    print('exact excess certificate:',picked)
