"""Clear the last second-prime-19 branch and the fourth primes 229 and 211 after 7,11,19."""
from array import array
from pathlib import Path
import sys

directory = Path(__file__).resolve().parent
sys.path[:0] = [str(directory), str(directory.parent), str(directory.parent / 'four-prime-replay')]
import audit
import search
from four import primes
from with_seven_fixed import check


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    # Each prefix already contains the unique prime that is 2 modulo 3.
    # The subsequent primes are all 1 modulo 6. Both searches check their
    # largest required prime index against this table.
    for prefix, ceiling in (((7, 19, 29, 31), 6_000_000), ((7, 11, 19, 229), 12_000_000), ((7, 11, 19, 211), 12_000_000)):
        table = array('I', primes(7, ceiling))
        search.PRIMES = table
        audit.primes = table
        check(prefix)
