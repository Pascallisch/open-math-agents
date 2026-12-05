"""Adversarial check of two rows at a repeated largest prime, bounded by cofactor."""
from argparse import ArgumentParser
from sympy import factorint, isprime

def sigma(p, a):
    return (p**(a + 1) - 1) // (p - 1)

def subset_sum(coins, target):
    bits = 1
    mask = (1 << (target + 1)) - 1
    for d in coins:
        if d <= target:
            bits |= (bits << d) & mask
    return (bits >> target) & 1

def search(bound):
    totals = [0] * (bound + 1)
    for d in range(1, bound + 1, 2):
        for h in range(d, bound + 1, 2*d):
            totals[h] += d
    primitive = relevant = 0
    for h in range(3, bound + 1, 2):
        total = totals[h]
        deficiency = 2*h - total
        if deficiency <= 0:
            continue
        q, rem = divmod(2*h, deficiency)
        if not rem or q <= 2 or not isprime(q):
            continue
        fac = factorint(h)
        if max(fac) >= q:
            continue
        power, b = q, 1
        excess = total - q*deficiency
        assert excess < 0
        while excess < 0:
            excess = q*excess + total
            b += 1
            power *= q
        if not excess:
            continue
        n = h*power
        if any(totals[h//p]*sigma(q,b) >= 2*(n//p) for p in fac):
            continue
        primitive += 1
        if excess < q*q:
            continue
        relevant += 1
        divisors = [1]
        for p, a in fac.items():
            divisors = [v*p**j for v in divisors for j in range(a+1)]
        if not subset_sum(divisors+[q*v for v in divisors], excess):
            all_rows = (d*q**j for j in range(b+1) for d in divisors)
            semiperfect = bool(subset_sum(all_rows, excess))
            print('counterexample to two rows',h,q,b,n,excess,semiperfect, flush=True)
            if not semiperfect:
                raise SystemExit('Odd weird candidate requires independent verification.')
    print('cofactor bound',bound,'primitive crossings',primitive,'with excess >= q^2',relevant)

if __name__ == '__main__':
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('bound',type=int)
    search(parser.parse_args().bound)
