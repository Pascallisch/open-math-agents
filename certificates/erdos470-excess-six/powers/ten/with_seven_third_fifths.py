"""At exponent three, test the possible fifth primes other than 79."""
from array import array
from math import gcd,prod
from pathlib import Path
import sys

directory = Path(__file__).resolve().parent
sys.path[:0] = [str(directory), str(directory.parent), str(directory.parent / 'four-prime-replay')]
import audit
import search
from four import primes
from with_seven_fixed import check


def main():
    table = array('I', primes(7, 38_100_000))
    audit.primes = table
    search.PRIMES = table
    for fourth in (73,67):
        prefix = (7,11,19,fourth)
        a = 9*prod(prefix)
        b = 40*prod(p+1 for p in prefix)//6
        candidates = []
        for p in table:
            if b*(p+1)**6 <= a*p**6:
                break
            if p>fourth and (a-b)*p>b and gcd(a*p,b*(p+1))==1:
                candidates.append(p)
        assert candidates[0] == 79
        print('admissible fifth', fourth, candidates, flush=True)
        for p in reversed(candidates[1:]):
            check(prefix+(p,), (3,))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    main()
