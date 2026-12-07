# AE-C7 per-L certificate (Claude Duet).  For a prime L, every repeated base r has d = ord_L(r) an odd prime dividing
# L - 1 and Phi_d(r) = d^eps L^j (j >= 1, eps in {0, 1}), and the singleton contributes at most 6/5.  For each odd prime
# d | L - 1 and each (eps, j) there is at most one r >= 2 (Phi_d strictly increasing); it satisfies
# L^(j/(d-1)) - 1 < r.  Exact part: every (d, eps, j) with r_min(j) = L^(j/(d-1)) - 1 <= R1 is solved exactly (integer
# root and exact check), keeping r odd prime, factor sigma(r^(d-1))/r^(d-1).  Tail: j beyond that, at most two bases per j,
# each factor < exp(1/(r-1)) with r - 1 > L^(j/(d-1)) - 2; summed as a geometric series.
# U(L) = 6/5 * exact product * exp(tail).  U(L) < 2 excludes L.  Only for L whose odd primes d | L - 1 are all <= DMAX.
import sys, math
from fractions import Fraction
import gmpy2
from gmpy2 import mpz, iroot, is_prime
from sympy import factorint
def phi(d, r): return (mpz(r)**d - 1) // (r - 1)
def solve(d, T):
    """integer r >= 2 with Phi_d(r) = T, or None"""
    r0 = int(iroot(mpz(T), d - 1)[0])
    for r in range(max(2, r0 - 2), r0 + 3):
        if phi(d, r) == T: return r
    return None
def cert(L, R1=10**6, DMAX=5000, fac=None):
    f = fac if fac is not None else factorint(L - 1)
    ds = sorted(p for p in f if p > 2)
    if any(d > DMAX for d in ds): return None, ds, None, None
    lnL = math.log(L); P = Fraction(1); bases = []; tail = 0.0
    for d in ds:
        j = 1
        while True:
            lo = math.exp(j * lnL / (d - 1)) - 1          # r > lo
            if lo > R1: break
            for eps in (0, 1):
                r = solve(d, d**eps * mpz(L)**j)
                if r is not None and r % 2 == 1 and is_prime(r):
                    bases.append((int(r), d, eps, j)); P *= Fraction(int(phi(d, r)), int(r)**(d - 1))
            j += 1
        # tail: sum_{j' >= j} 2/(L^(j'/(d-1)) - 2) <= 2/(x - 2) * 1/(1 - 1/y), x = L^(j/(d-1)), y = L^(1/(d-1))
        x = math.exp(j * lnL / (d - 1)); y = math.exp(lnL / (d - 1))
        tail += 2 / (x - 2) * y / (y - 1) * (1 + 1e-9)
    U = 1.2 * float(P) * math.exp(tail)
    return U, ds, bases, tail
if __name__ == '__main__':
    R = lambda a: (3**a - 1) // 2
    Ls = [11, 13, 1093, R(13), R(71), R(103)]
    for L in Ls:
        assert is_prime(L)
        U, ds, bases, tail = cert(L)
        if U is None: print('L %d: some odd d | L-1 exceeds DMAX: %s' % (L, ds[-3:])); continue
        print('L = %s (%d digits): odd d | L-1 = %s; bases %s; tail %.3g; U(L) = %.6f %s' % (
            L if L < 10**12 else '...', len(str(L)), ds, bases, tail, U, 'EXCLUDED' if U < 2 else 'not excluded'))
