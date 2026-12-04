"""Enumerate deficient multiplier seeds and exact ordinary hyperperfect controls."""
from array import array
from collections import Counter
from math import gcd, isqrt
import sys

def divisor_sums(ceiling):
    sums = array('Q', [0]) * (ceiling // 2 + 1)
    for d in range(1, ceiling + 1, 2):
        for n in range(d // 2, len(sums), d):
            sums[n] += d
    return sums

def divisors(n):
    low = [d for d in range(1, isqrt(n) + 1, 2) if n % d == 0]
    return low + [n // d for d in reversed(low) if d*d != n]

def gap_at(n, target):
    if target == 2:
        return True
    # Only the smaller of two complementary targets is relevant.
    mask = (1 << (target + 1)) - 1
    possible = 1
    for d in divisors(n):
        if d > target:
            break
        possible |= (possible << d) & mask
        if (possible >> target) & 1:
            return False
    return True

def main(bound):
    assert bound % 2
    sig = divisor_sums(bound)
    seeds = []
    controls = []
    checks = Counter()
    for n in range(3, bound + 1, 2):
        s = sig[n // 2]
        d = 2*n - s
        if 0 < d and d % 2 == 0 and s%d == 0 and s//d >= 2:
            checks['integral even-deficiency seeds'] += 1
            if gap_at(n, d):
                seeds.append((n, d, s//d, s-d))
        if s > n + 1 and (n-1)%(s-n-1)==0:
            k = (n-1)//(s-n-1)
            if k >= 2:
                controls.append((n,k,gcd(n,k+1)))
    print('inclusive odd bound',bound)
    print('eligible before gap test',checks['integral even-deficiency seeds'])
    print('seeds (c,d,k,E)',seeds)
    print('hyperperfect inputs',len(controls))
    print('coprime controls (h,k,gcd(h,k+1))',[(h,k,g) for h,k,g in controls if g==1])
    print('k=2 controls',[h for h,k,g in controls if k==2])
    for c,d,k,e in seeds:
        for h,j,g in controls:
            if j==k and gcd(h,c)==1:
                print('matched c,h,k',c,h,k)
if __name__=='__main__':
    main(int(sys.argv[1]))
