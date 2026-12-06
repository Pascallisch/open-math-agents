"""Check the expanding-dimension local counts against residue products.

Use direct multiplicative-order calculation and, independently of the
closed product formula, push the joint sign/trigger distribution through
a four-state convolution. Compare with literal tuple counts when small.
"""
from itertools import product
from math import prod
from random import Random


def factor(n):
    f = []
    p = 2
    while p*p <= n:
        if n % p == 0:
            f.append(p)
            while n % p == 0:
                n //= p
        p += 1
    return f + ([n] if n > 1 else [])


def order(x, p, prime_factors):
    d = p-1
    for f in prime_factors:
        while d % f == 0 and pow(x, d // f, p) == 1:
            d //= f
    return d


def controls():
    rng = Random(470299)
    records = literal = 0
    for p in (5, 7, 11, 17, 31, 61, 127, 257, 1009, 4099, 12289, 65537):
        factors = factor(p-1)
        classes = {x: order(x, p, factors) for x in range(1,p)}
        orders = sorted(set(classes.values()) - {1})
        square = {pow(x, 2, p) for x in range(1,p)}
        chi = {x: (1 if x in square else -1) for x in classes}
        for k in (2,3,6,16,64,127):
            for repeat in range(5):
                odd = {0, 1} | {i for i in range(2,k) if rng.randrange(2)}
                menus = [set(rng.sample(orders,rng.randrange(len(orders)+1))) for i in range(k)]
                queues = [set(x for x,d in classes.items() if d in menu) for menu in menus]
                r = [len(s) for s in queues]
                expected_any = (p-1)**k - prod(p-1-x for x in r)
                # The sign sum on the entire unit box is zero.
                expected_character = -prod(-sum(chi[x] for x in queues[i]) if i in odd
                                          else p-1-r[i] for i in range(k))
                dist = {(1, False): 1}
                for i in range(k):
                    local = {}
                    for x in classes:
                        key = (chi[x] if i in odd else 1, x in queues[i])
                        local[key] = local.get(key,0)+1
                    out = {}
                    for (s,t), n in dist.items():
                        for (u,v), m in local.items():
                            key = (s*u,t or v)
                            out[key] = out.get(key,0)+n*m
                    dist = out
                fixed = [(expected_any+s*expected_character)//2 for s in (1,-1)]
                assert fixed == [dist.get((s,True),0) for s in (1,-1)]
                varying = expected_any * (p-1)//2
                assert varying == sum(fixed)*(p-1)//2
                zero = p**k - (p-1)**k
                assert abs(zero * p - k * p**k) <= k*k*p**(k-1)
                for epower,cnt in [(0,zero+x) for x in fixed]+[(1,zero*p+varying)]:
                    dim=k+epower
                    assert abs(2*cnt-(2*k+sum(r))*p**(dim-1)) <= 4*(k+sum(r))**2*p**(dim-2)
                    records += 1
                if p <= 17 and k <= 3:
                    exact = [0,0]
                    for v in product(classes, repeat=k):
                        if any(x in queues[i] for i,x in enumerate(v)):
                            exact[prod(chi[v[i]] for i in odd)==-1] += 1
                    assert exact == fixed
                    literal += 1
    return records,literal


if __name__ == '__main__':
    records, literal = controls()
    print(f'{records} exact local density controls, of which {literal} menu cells also counted from literal tuples')
