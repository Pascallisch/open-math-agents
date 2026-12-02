"""Check an excess interval in the eleven-factor case divisible by 1155."""
from argparse import ArgumentParser
from bisect import bisect_left, bisect_right
from collections import Counter
from itertools import combinations
from math import gcd, prod
from pathlib import Path
import sys

directory = Path(__file__).resolve().parent
if not (directory / 'audit_next_excess.py').is_file():
    raise RuntimeError('Place beside audit_next_excess.py')
sys.path.insert(0, str(directory))
from audit_next_excess import PRIMES, SIZE, visit

CORE = 1155
core_sums = {0}
for divisor in range(1, CORE+1):
    if CORE % divisor == 0:
        core_sums |= {s+divisor for s in core_sums}

def retained_primes(excess):
    # Every divisor of 1155p belongs either to 1155 or to p times its divisors.
    # Thus the attainable sums are exactly x+py with x,y in core_sums.
    e = excess // 6
    first = bisect_left(PRIMES, 389)
    end = bisect_right(PRIMES, excess)
    for p in PRIMES[first:end]:
        if e % gcd(385*p,384*(p+1)):
            continue
        if all(excess-p*y not in core_sums
               for y in range(excess//p+1) if y in core_sums):
            yield p

def verify(excess):
    e = excess // 6
    small = list(retained_primes(excess))
    stats = Counter()
    # At least one small prime occurs: the fifth prime is at most 2297.
    for number in range(1, min(7, len(small))+1):
        for factors in combinations(small, number):
            if factors[0] > 2297:
                continue
            z = prod(factors)
            a = 384*prod(p+1 for p in factors)
            b = 385*z
            if e % gcd(a,b):
                continue
            if number == 7:
                assert a != b+e or CORE*z < SIZE
            elif a < b:
                if number == 6:
                    last,remainder = divmod(a-e,b-a)
                    assert remainder or last <= excess or CORE*z*last < SIZE
                else:
                    visit(z,a,excess,7-number,e,stats)
    print(excess, 'small primes', small, 'terminal prefixes', stats[2],
          'direct integers', stats['direct'], 'discriminants', stats['discriminants'],flush=True)
    return stats

if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('low', type=int)
    parser.add_argument('high', type=int)
    args = parser.parse_args()
    assert 2310 <= args.low <= args.high < 10000
    total = Counter()
    tested = 0
    for e in range((args.low+5)//6,args.high//6+1):
        if gcd(e,6)==1:
            total.update(verify(6*e))
            tested += 1
    print('Excluded',tested,'eligible excesses in',args.low,args.high,'with',
          total[2],'terminal prefixes,',total['direct'],'direct integers and',
          total['discriminants'],'discriminants.')
