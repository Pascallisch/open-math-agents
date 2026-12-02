"""Test moderate excesses at eleven prime factors and 5 dividing the number."""
from argparse import ArgumentParser
from collections import Counter
from math import gcd
from pathlib import Path
import sys

directory = Path(__file__).resolve().parent
sys.path.insert(0, str(directory))
from audit_eleven_excess_range import CORE, SIZE, core_sums, retained_primes, visit
from general_excess import explore

def check(excess, method, verbose=False):
    scaled = excess // 6
    small_primes = list(retained_primes(excess))
    totals = Counter()
    allowed = (1 << (excess + 1)) - 1
    target = 1 << excess
    base = sum(1 << v for v in core_sums)

    def choose(index, left, z, a, sums):
        for i in range(index, len(small_primes)):
            p = small_primes[i]
            if left == 7 and p > 2297:
                break
            # All unchosen factors are at least p. Their abundancy ratios
            # decrease with p, so every later choice fails this bound too.
            if a*(p+1)**left <= 385*z*p**left:
                break
            product = z*p
            successor_product = a*(p+1)
            b = 385*product
            if scaled % gcd(successor_product,b):
                continue
            # n is squarefree. The product of two small primes exceeds E.
            # The new divisors up to E are p times distinct divisors of 1155.
            new_sums = sums
            for y in range(1,excess//p+1):
                if y in core_sums:
                    new_sums |= (sums << (y*p)) & allowed
            if new_sums & target:
                continue
            if left == 1:
                assert successor_product != b+scaled or CORE*product < SIZE
                continue
            if successor_product >= b:
                continue
            if left == 2:
                last, remainder = divmod(successor_product-scaled,b-successor_product)
                assert remainder or last <= excess or CORE*product*last < SIZE
            elif method == 'products':
                visit(product,successor_product,excess,left-1,scaled,totals)
            else:
                explore(product,successor_product//384,excess,left-1,scaled,totals)
            choose(i+1,left-1,product,successor_product,new_sums)

    choose(0,7,1,384,base)
    prefixes = totals[2] if method == 'products' else totals['visited',2]
    if verbose:
        print(excess,'final prefixes',prefixes,flush=True)
    return prefixes

if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('low', type=int)
    parser.add_argument('high', type=int)
    parser.add_argument('--method', choices=('sums','products'), required=True)
    parser.add_argument('--verbose',action='store_true',help='show one line per excess')
    args = parser.parse_args()
    assert 2310 <= args.low <= args.high < 100000
    cases = 0
    total = 0
    for e in range((args.low+5)//6,args.high//6+1):
        if gcd(e,6)==1:
            cases += 1
            total += check(6*e,args.method,args.verbose)
    print('Excluded',cases,'admissible excesses in the interval',args.low,args.high,
          'across',total,'final prefixes.')
