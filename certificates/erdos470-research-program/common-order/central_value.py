"""Independent analytic rank-zero check with a rigorous positive lower bound."""
import json
import subprocess
from fractions import Fraction
from math import gcd, isqrt
from sys import argv

from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common_order import factor, verify_prime

SCALE = 10**24
CASES = (1, 41, 57, 65, 113, 265, 281, 297, 321, 345, 353, 377, 409, 465)


def symbol(x, p):
    a = pow(x % p, (p - 1) // 2, p)
    return -1 if a == p - 1 else a


def local_data(v):
    b2, b4, b6, b8 = -4, -2*v, 1+2*v, -(v+1)**2
    c4 = b2*b2 - 24*b4
    c6 = -b2**3 + 36*b2*b4 - 216*b6
    disc = -b2*b2*b8 - 8*b4**3 - 27*b6*b6 + 9*b2*b4*b6
    conductor, sign = 1, -1
    for p, multiplicity in factor(abs(disc)).items():
        assert p >= 5 and multiplicity < 12
        if c4 % p:
            conductor *= p
            sign *= -symbol(-c6, p)
        else:
            # In these cases the only additive prime is 13. All possible
            # tame additive root numbers are +1 at primes 1 modulo 12.
            assert p == 13
            conductor *= p*p
    assert sign == 1
    return conductor, disc


def bounds_for_pi():
    def atan_interval(d, k):
        partial = sum(Fraction((-1)**j, (2*j+1)*d**(2*j+1)) for j in range(k))
        end = partial + Fraction((-1)**k, (2*k+1)*d**(2*k+1))
        return min(partial, end), max(partial, end)
    a, b = atan_interval(5, 24)
    c, d = atan_interval(239, 10)
    return 16*a - 4*d, 16*b - 4*c


def exponential(t, degree):
    term = total = Fraction(1)
    for j in range(1, degree + 1):
        term *= -t/j
        total += term
    return total


def decay_bounds(conductor):
    root_floor = isqrt(conductor * SCALE**2)
    pi_low, pi_high = bounds_for_pi()
    t_low = 2*pi_low*SCALE/(root_floor+1)
    t_high = 2*pi_high*SCALE/root_floor
    low = exponential(t_high, 39) * SCALE
    high = exponential(t_low, 40) * SCALE
    return low.numerator // low.denominator, -(-high.numerator // high.denominator)


def good_reductions(v, disc, coeffs, torsion):
    groups = {}
    for p in range(3, 97, 2):
        if verify_prime(p) and disc % p:
            count = p+1+sum(symbol(1+4*(x**3-x*x-v*x+v//2), p) for x in range(p))
            assert coeffs[p-1] == p+1-count
            groups[p] = count
    first = min(groups)
    for ell in factor(first*groups[first]):
        orders = [card for p, card in groups.items() if p != ell]
        bound = gcd(*orders)
        assert factor(bound).get(ell, 0) <= factor(torsion).get(ell, 0)


def verify(r, gp):
    v = (r-1)//2
    conductor, disc = local_data(v)
    length = 3*isqrt(conductor)+100
    command = (f'e=ellinit([0,-1,1,-{v},{v//2}]);'
               f'print(ellan(e,{length}));\n')
    proc = subprocess.run([gp, '-qf'], input=command, text=True, capture_output=True, check=True)
    coeffs = json.loads(proc.stdout)
    assert len(coeffs) == length and not proc.stderr
    good_reductions(v, disc, coeffs, 5 if r == 1 else 1)
    lo, hi = decay_bounds(conductor)
    assert 0 < lo < hi < SCALE
    below = above = SCALE
    total = 0
    for n, a in enumerate(coeffs, 1):
        below = below*lo//SCALE
        above = (above*hi+SCALE-1)//SCALE
        total += a*(below if a >= 0 else above)//n
    next_above = (above*hi+SCALE-1)//SCALE
    tail = -(-(2*SCALE*next_above)//(SCALE-hi))
    lower = 2*(total-tail)
    assert lower > 0
    return (r, conductor, length, lower*1000//SCALE)


if __name__ == '__main__':
    gp = argv[1] if len(argv) > 1 else 'gp'
    print('r, conductor, coefficients, floor of 1000 times certified lower bound')
    for r in CASES:
        print(*verify(r, gp), flush=True)
