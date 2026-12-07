# Control for n1min.py: the N1 class at (e,f) must be exactly the image of the pin T = T0 (mod M), M = 104 sigma(u) sigma(v),
# under N1(T) = 2600351 s(T) - 2612925 T, s(T) = (105 T u v + 157)/M; N0 = N1 at the least T in the class with N1 > 0,
# and consecutive T in the class give N1 steps of exactly P = 1365 G.
import sys; sys.set_int_max_str_digits(0)
import gmpy2
from gmpy2 import mpz
from n1min import n0, adm_e, adm_f
ok = 0; bad = 0
for e in range(4, 120):
    if not adm_e(e): continue
    for f in range(1, 120):
        if not adm_f(f): continue
        u = mpz(317)**e; v = mpz(631)**f; G = 317*u + 631*v - 1
        M = 104 * ((317*u - 1)//316) * ((631*v - 1)//630)
        a = (105*u*v) % M; g = gmpy2.gcd(a, M)
        if (-157) % g: T0 = None
        else: T0 = ((-157 // g) * gmpy2.invert(a // g, M // g)) % (M // g); M = M // g
        N0, P = n0(e, f)
        if T0 is None or N0 is None:
            ok += (T0 is None and N0 is None); bad += not (T0 is None and N0 is None); continue
        def N1(T): return 2600351 * ((105*T*u*v + 157) // M_full) - 2612925 * T
        M_full = 104 * ((317*u - 1)//316) * ((631*v - 1)//630)
        T = T0
        while N1(T) <= 0: T += M
        good = N1(T) == N0 and N1(T + M) - N1(T) == P == 1365 * G
        ok += good; bad += not good
print('pairs checked (4<=e<120, 1<=f<120):', ok + bad, 'agree:', ok, 'disagree:', bad)
