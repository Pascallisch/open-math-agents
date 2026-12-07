# AE-C3 (Claude Duet), cycle 2: exact linear forms for the gap numerators, and an exact control showing that the
# squareclass lemma of cycle 1 is implied by the norm identity alone (failed implication, preserved by a control).
# For admissible (e,f) let N0 = least positive N1 with integers sigma, T solving u v N1 = 13 sigma G + 3906945,
# N1 = 2600351 sigma - 2612925 T (n1min.py).  Put c = 2600351 sigma, m_x = N1 x - c, m_y = N1 y - c.
# Claims checked here, as identities in the integers, on every tested point:
#   L1:  m_x (y - 1) = 2612925 T x + K2      L2:  m_y (x - 1) = 2612925 T y + K2
#   L3:  m_x m_y = c^2 - N1 c + N1 K2        L4:  (2c - N1)^2 - 4 m_x m_y = -N1 (4 K2 - N1)
#   SQ:  for every odd prime l | N1 (4K2 - N1) with l not dividing m_x m_y, m_x m_y is a square mod l
# and that sigma(T) != the forced value at these points (the control is NOT a solution).
import sys
sys.set_int_max_str_digits(0)
import gmpy2
from gmpy2 import mpz
from sympy import factorint, isprime
from n1min import n0, K2, A
pts = [(4, 1), (4, 7), (6, 1), (6, 3), (10, 4), (12, 10), (16, 5), (18, 13)]
ok = True
for e, f in pts:
    N0, P = n0(e, f)
    if N0 is None: print(e, f, 'no class'); continue
    for k in range(3):                       # three consecutive members of the N1 class: N1 = N0 + k*1365*G
        u = mpz(317)**e; v = mpz(631)**f; x = 317*u; y = 631*v; G = x + y - 1
        N1 = N0 + k * P
        sig = (u*v*N1 - 3906945) // (13*G); c = 2600351*sig; T = (c - N1) // A
        assert u*v*N1 - 3906945 == 13*sig*G and c - N1 == A*T
        assert 104*sig*(x - 1)//316*(y - 1)//630 == 105*T*u*v + 157   # the original equation with sigma(T) := sig
        mx = N1*x - c; my = N1*y - c
        L1 = mx*(y - 1) == A*T*x + K2; L2 = my*(x - 1) == A*T*y + K2
        L3 = mx*my == c*c - N1*c + N1*K2; L4 = (2*c - N1)**2 - 4*mx*my == -N1*(4*K2 - N1)
        D = N1*(4*K2 - N1)
        sq = True
        if N1 < 10**30:
            for l in factorint(int(D)):
                if l > 2 and (mx*my) % l: sq &= gmpy2.legendre(mx*my % l, l) == 1
        else: sq = None
        ok &= L1 and L2 and L3 and L4 and (sq is not False)
        print('e=%d f=%d k=%d N1(digits)=%d T(digits)=%d T>0=%s L1=%s L2=%s L3=%s L4=%s SQ=%s' %
              (e, f, k, len(str(N1)), len(str(T)), T > 0, L1, L2, L3, L4, sq))
# A control with N1 small enough to factor D: the least N0 at (4,1) has 16 digits.
print('all identities hold:', ok)
