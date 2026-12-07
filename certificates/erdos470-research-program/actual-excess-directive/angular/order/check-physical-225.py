"""Director's independent enumeration of the height-two 3,5 offset sieve."""
from fractions import Fraction
from itertools import product


def square_divisor_index(*primes):
    n = 1
    s = 1
    for p in primes:
        n *= p*p
        s *= p*p+p+1
    return Fraction(s, n)


def forced_primes(t, a):
    value = 6*(a+t)**2 - (t+2)*(7-2*t)
    return (int(value % 13 == 0), int(value % 31 == 0))


def main():
    assert square_divisor_index(3, 5, 7) == Fraction(7657, 3675) > 2
    assert square_divisor_index(3, 5, 13, 31) == Fraction(20191, 10075) > 2
    assert min(square_divisor_index(3, 5, 11, p) for p in (13, 31)) > 2
    classes = [0]*4
    accepted_pairs = 0
    both_pairs = 0
    for t in range(403):
        row = [forced_primes(t, a) for a in range(403)]
        index = any(v[0] for v in row) + 2*any(v[1] for v in row)
        classes[index] += 1
        accepted_pairs += sum(any(v) for v in row)
        both_pairs += row.count((1, 1))
    assert classes == [90, 105, 96, 112]
    assert (accepted_pairs, both_pairs) == (16242, 360)
    q = 1_000_000_007
    t = q*1561
    for ell, residue in ((13, 2), (31, 12)):
        assert ((t+2)*(7-2*t)*pow(6, -1, ell)) % ell == residue
        assert residue not in {i*i % ell for i in range(ell)}
    assert forced_primes(q*6961, 198) == (1, 1)
    print('offsets modulo 403 (neither, only 13, only 31, both possible)', classes)
    print('pairs allowing at least one necessary divisor', accepted_pairs, 'both', both_pairs)
    print('1561 offset fails at both primes; 6961 offset has a residue surviving both')


if __name__ == '__main__':
    main()
