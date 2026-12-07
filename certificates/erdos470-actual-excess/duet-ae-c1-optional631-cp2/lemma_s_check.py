# AE-C1 checkpoint 2: numeric check of Lemma S and of N1 parity on pinned candidates
import gmpy2
from gmpy2 import mpz
K2 = 200027*3906945; ok = True
for e in (4, 6, 10, 100):
    for f in (1, 3, 7, 99):
        if (f+1) % 3 == 0 or (f+1) % 5 == 0 or (f+1) % 7 == 0: continue
        u = mpz(317)**e; v = mpz(631)**f; su = (317*u-1)//316; sv = (631*v-1)//630; M = 104*su*sv
        T0 = (-157*gmpy2.invert((105*u*v) % M, M)) % M
        for j in (0, 3, 777):
            T = T0 + j*M; s = (105*T*u*v + 157)//M; N1 = 2600351*s - 2612925*T
            x = 317*u; y = 631*v; G = x + y - 1
            mx = x*N1 - 2600351*s; my = y*N1 - 2600351*s
            ok &= mx*G == N1*x*(x-1) + K2 and my*G == N1*y*(y-1) + K2 and mx > 0 and my > 0
            ok &= N1 % 2 == (s + T) % 2 and T % 8 in (3, 5)
print('K2 =', K2)
print('Lemma S identities, m_x, m_y > 0, N1 = s + T (mod 2), T = 3 or 5 (mod 8) on pinned candidates:', bool(ok))
