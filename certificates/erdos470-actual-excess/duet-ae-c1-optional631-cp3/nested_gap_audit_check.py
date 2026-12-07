# Independent numeric checks for the audit of joint-smooth-marked-gaps.md (Existence lead, pin b4856a5).
import random
from fractions import Fraction
from sympy import divisor_sigma, primerange
random.seed(942)
sig = lambda n: int(divisor_sigma(n))
ok = True
# (1) E942 on pinned candidates (forced sigma(T) = s; sigma(vT) := sigma(v) s), k u = 26 sigma(v) s + L, d u v = 13 s F + C,
#     and the linkage 315 k F - d v (631 v - 1) = 315*317*L, with k = 8242 sigma(vT) - 8295 vT and d = 2600351 s - 2612925 T.
L = 12403; C = 3906945
assert L == 79*157 and C == 315*L
import gmpy2
for e in (4, 6, 10, 16):
    for f in (1, 3, 7, 12):
        u = 317**e; v = 631**f; su = (317*u-1)//316; sv = (631*v-1)//630; M = 104*su*sv
        T0 = int((-157*gmpy2.invert((105*u*v) % M, M)) % M)
        for j in (0, 1, 50):
            T = T0 + j*M; s = (105*T*u*v + 157)//M
            svT = sv*s; k = 8242*svT - 8295*v*T; d = 2600351*s - 2612925*T; F = 317*u + 631*v - 1
            ok &= (k*u == 26*sv*s + L) and (d*u*v == 13*s*F + C) and k > 0 and d > 0
            ok &= (315*k*F - d*v*(631*v - 1) == 315*317*L)
            ok &= (8295*v*T == (317*u - 1)*k - 317*L)
            ok &= ((k*(631*v - 1) - 317*L) % 2 == 1)
print('(1) E942 identities, linkage, vT formula and odd constant on 48 pinned candidates:', bool(ok))
# (2) general slopes on induced TRUE divisor-sum equations: pick p,q,e,f,T,a,b with c = a sigma(uvT) - b uvT > 0
ok = True; n = 0
P = list(primerange(3, 200))
while n < 400:
    p, q = random.sample(P, 2); e = random.randint(1, 4); f = random.randint(1, 3)
    T = random.choice([1, 1] + [t for t in range(2, 3000) if t % p and t % q][:500])
    u = p**e; v = q**f; a = random.randint(1, 50)
    N = u*v*T
    b = (a*sig(N)) // N - random.randint(0, 1)
    if b < 1: continue
    c = a*sig(N) - b*N
    if c <= 0: continue
    n += 1
    kp = p*a*sig(v*T) - b*(p - 1)*v*T; dpq = p*q*a*sig(T) - b*(p - 1)*(q - 1)*T
    ok &= (u*kp == a*sig(v*T) + c*(p - 1)) and (u*v*dpq == a*sig(T)*(p*u + q*v - 1) + c*(p - 1)*(q - 1))
    ok &= ((q - 1)*kp*(p*u + q*v - 1) - dpq*v*(q*v - 1) == c*p*(p - 1)*(q - 1))
    ok &= (b*(p - 1)*v*T == (p*u - 1)*kp - c*p*(p - 1))
    if (b*(q - 1)) % p: ok &= (dpq % p != 0)
print('(2) general-slope identities, linkage, fixed-(u,k_p) formula and p !| d_pq on 400 induced true equations:', bool(ok))
# (3) the exceptional ray: p=3, q=2, c=1, v=2, k_p=2, d = u = 3^e satisfies the formal linkage for every e
ok = all((2 - 1)*2*(3*3**e + 2*2 - 1) - 3**e*2*(2*2 - 1) == 1*3*2*1 for e in range(1, 60))
print('(3) formal resonance ray satisfies the linkage for e < 60:', ok)
