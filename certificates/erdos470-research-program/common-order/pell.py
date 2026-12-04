"""Find one negative-Pell witness and check an Aurifeuillean obstruction."""
from math import gcd, isqrt


def find_witness(d):
    root = isqrt(d)
    assert root * root < d
    p_prev, p = 0, 1
    q_prev, q = 1, 0
    offset, denominator, partial = 0, 1, root
    for index in range(1, 10001):
        p_prev, p = p, partial * p + p_prev
        q_prev, q = q, partial * q + q_prev
        offset = denominator * partial - offset
        denominator, remainder = divmod(d - offset * offset, denominator)
        assert not remainder and denominator > 0
        # The norm of a convergent has absolute value the next complete
        # denominator. Check the full integer identity whenever it can be -1.
        if denominator == 1 and p * p - d * q * q == -1:
            return index, p, q
        partial = (root + offset) // denominator
    raise AssertionError("No certificate found in the prescribed range")


def check():
    ell = 4462921
    assert ell % 132 == 1
    assert all(ell % n for n in range(2, isqrt(ell) + 1))
    index, u, v = find_witness(ell)
    assert u > 0 and v > 0 and gcd(u, v) == 1
    assert u*u - ell*v*v == -1
    assert (index, u % 132, v % 132) == (4483, 60, 13)
    assert (u + v) % 132 == 73 and pow(-33, 36, 73) == 72
    print("negative Pell identity verified", index, "residues", u % 132, v % 132,
          "bit lengths", u.bit_length(), v.bit_length())


if __name__ == "__main__":
    check()
