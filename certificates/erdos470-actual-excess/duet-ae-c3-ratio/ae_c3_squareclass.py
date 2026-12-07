# AE-C3 first lemma (Claude Duet): squareclass of the raw gap ratio.
# Product form (from c G = N1 x y - K2):  m_x m_y = c^2 - N1 c + N1 K2,  m_x = N1 x - c, m_y = N1 y - c,
# hence  (2c - N1)^2 - 4 m_x m_y = -N1 (4 K2 - N1).
# Write m_y / m_x = s/t in lowest terms, m_x = t w, m_y = s w (w = gcd(m_x, m_y)); then
#   X^2 - s t W^2 = -N1 (4 K2 - N1),  X = 2c - N1, W = 2w.
# Lemma: for every odd prime l not dividing s t with v_l(N1 (4K2 - N1)) odd, (s t | l) = +1.
# (Proof: if l | W then l | X and l^2 divides out; repeat until l does not divide W; the right side still has l to an
#  odd power >= 1, so s t = (X/W)^2 mod l.)  Raw ratio r = k_p/k_q = 2*79*317 m_y/(315*631 m_x), so the squareclass of
# s t is that of r times 2*79*317*315*631 (= 2*79*317*5*7*631 up to squares).
import sys
from sympy import factorint, legendre_symbol
K2 = 200027 * 3906945
for N1 in map(int, sys.argv[1:] or ['17']):
    M = N1 * (4 * K2 - N1)
    fm = factorint(M)
    odd = sorted(l for l, k in fm.items() if l > 2 and k % 2 == 1)
    print('N1 =', N1, ' N1(4K2 - N1) =', M, '=', fm)
    print('  odd primes to an odd power (each forces (st | l) = +1 unless l | st):', odd)
# check on the formal both-free controls of n1_control.py (they satisfy the product identity)
from sympy.ntheory.modular import crt
from math import gcd
from sympy import divisors
N1 = 17; c0 = int(crt([2600351, 2612925], [0, 17])[0])
c = c0; R = c * c - 17 * c + 17 * K2; ok = True; n = 0
M = 17 * (4 * K2 - 17); odd = [l for l, k in factorint(M).items() if l > 2 and k % 2]
for m1 in divisors(R, generator=True):
    m2 = R // m1
    if (m1 + c) % 17 or (m2 + c) % 17: continue
    g = gcd(m1, m2); t, s = m1 // g, m2 // g
    X, W = 2 * c - 17, 2 * g
    ok &= (X * X - s * t * W * W == -M)
    for l in odd:
        if (s * t) % l: ok &= legendre_symbol((s * t) % l, l) == 1
    n += 1
print('lemma holds on all', n, 'divisor-pair controls at c =', c, ':', ok)
