"""Test low exponents after the ten-prime prefix reductions."""
from array import array
from pathlib import Path
import sys
directory=Path(__file__).resolve().parent
sys.path[:0]=[str(directory),str(directory.parent),str(directory.parent/'four-prime-replay')]
import audit,search
from four import primes
from with_seven_fixed import check
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    if sys.argv[1:] == ['--third-exponent']:
        check((7,19,29),(3,))
        for fourth in (229,211,199,193,163,157,127,103,79):
            check((7,11,19,fourth),(3,))
        for fourth in (73,67,37):
            check((7,11,31,fourth),(3,))
        sys.exit(0)
    check((7,11),(2,))
    check((7,19,29),(2,))
    if '--global-only' in sys.argv[1:]:sys.exit(0)
    # 11 supplies the only factor of 3 in the cofactor divisor sum. All
    # future primes therefore equal 1 modulo 6. Each traversal fails loudly
    # if its rigorous next-prime bound extends past this table.
    bank=array('I',primes(7,18000000))
    audit.primes=bank;search.PRIMES=bank
    check((7,11,19,61),(2,3))
