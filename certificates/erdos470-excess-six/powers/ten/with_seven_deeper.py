"""Replay further ten-prime cofactor prefixes with two independent terminal searches."""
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
    for prefix in ((7, 11, 31, 103), (7, 11, 31, 79), (7, 11, 37)):
        check(prefix)
    if '--second-nineteen' not in sys.argv[1:]:
        sys.exit(0)
    # The exceptional prime 29 is already present. Every later prime is
    # 1 modulo 6. Both traversals check their next-prime bound against the
    # last entry in the table before using it.
    bank = array('I', primes(7, 6_000_000))
    audit.primes = bank
    search.PRIMES = bank
    check((7, 19, 29, 31))
