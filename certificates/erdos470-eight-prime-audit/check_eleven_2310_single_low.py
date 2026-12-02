"""Exclude six high primes in the two single-low eleven-factor excess-2310 families."""
from argparse import ArgumentParser
from collections import Counter
from pathlib import Path
import sys

library = Path(__file__).resolve().parent
sys.path.insert(0, str(library))
from check_eleven_2310_high_primes import exclude, prime_list
import audit_eleven_2310_products as product_audit

def audit(z, sigma, last, count, primes, stats):
    stats[count] += 1
    if count == 2:
        product_audit.final_product(z, sigma, last, stats)
        return
    for p in product_audit.next_primes(z, sigma, count, last, primes):
        if product_audit.admissible(z*p, sigma*(p+1), count-1, p, primes):
            audit(z*p, sigma*(p+1), p, count-1, primes, stats)

def run(first, use_product):
    primes = product_audit.sieve(1_000_000) if use_product else prime_list(1_000_000)
    total = Counter()
    for q in primes:
        if q < 2311:
            continue
        if q > 2593:
            break
        z, sigma = first*q, (first+1)*(q+1)
        if use_product:
            audit(z, sigma, q, 5, primes, total)
        else:
            exclude(z, sigma, 5, q, total, primes)
    print(first, 'counts for 5/4/3/2 primes left', *(total[i] for i in (5,4,3,2)),
          'direct integers',total['direct integers'],'products',total['candidate products'],flush=True)
    expected = {1153: (35, 2728, 123759, 2), 1163: (35, 2661, 117024, 1)}
    assert tuple(total[i] for i in (5, 4, 3, 2)) == expected[first]

if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--products', action='store_true',
                        help='use independent prime traversal and terminal product check')
    parser.add_argument('--first', type=int, choices=(1153,1163))
    args = parser.parse_args()
    for first in ((args.first,) if args.first else (1153,1163)):
        run(first, args.products)
