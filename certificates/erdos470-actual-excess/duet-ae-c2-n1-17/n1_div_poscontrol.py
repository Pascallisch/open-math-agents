# Positive control for n1_div_fast.py: at a pinned formal candidate (e,f) (checkpoint 1's T0, forced s), set
# N1 := 2600351 s - 2612925 T0.  Then G | N1 x y - K2 holds by Lemma S and the (A),(B) sieve must keep (e mod 1260, f mod 420).
import gmpy2, subprocess
from gmpy2 import mpz
for e, f in ((4, 1), (6, 3), (10, 7)):
    u = mpz(317)**e; v = mpz(631)**f; su = (317*u-1)//316; sv = (631*v-1)//630; M = 104*su*sv
    T0 = (-157*gmpy2.invert((105*u*v) % M, M)) % M; s = (105*T0*u*v+157)//M
    N1 = int(2600351*s - 2612925*T0)
    out = subprocess.run(['python3', 'n1_div_fast.py', str(N1), str(e), str(e)], capture_output=True, text=True).stdout
    print((e, f), 'N1 =', N1, '->', out.strip().replace('\n', ' | '))
