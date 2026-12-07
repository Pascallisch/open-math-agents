# unit tests for ae_pin.classify and the exact identities used in AE-C1 (numeric, random T)
import sys, random
NT = int(sys.argv[1]); sys.argv = ['x', '100000', '1', '4', '1']
import ae_pin as P
from gmpy2 import mpz
from sympy import nextprime, divisor_sigma
random.seed(470); NTRIAL = NT
# (a) classify never rejects a true (T, sigma(T)) with all primes > 941
bad = 0
for trial in range(NTRIAL):
    k = random.randint(1, 9); T = mpz(1)
    ps = set()
    while len(ps) < k:
        ps.add(nextprime(random.choice([random.randint(942, 10**5), random.randint(10**5, 10**12)])))
    for p in ps: T *= mpz(p)**random.choice([1, 1, 1, 2, 3])
    s = mpz(1)
    for p in ps:
        a = 0; t = T
        while t % p == 0: t //= p; a += 1
        s *= P.sig_pp(mpz(p), a)
    tag = P.classify(T, s)[0]
    if tag not in ('HIT', 'UNRESOLVED'): bad += 1
    # a wrong target must not be called HIT
    if P.classify(T, s + 2)[0] == 'HIT': bad += 1; print('wrong-target HIT', T, s)
print(f"(a) classify sound on {NTRIAL} planted (T, sigma(T)), wrong target never HIT:", bad == 0)
# (b) Lemma E: uv*N1 = 13 sigma(T)(317u+631v-1) + 3906945 on the forced pair (T, s), N1 = 2600351 s - 2612925 T,
#     and step formula N1_j = N1_0 + 1365 j (317u + 631v - 1)
ok = True
for e in (4, 6, 10):
    for f in (1, 3, 7):
        u = mpz(317)**e; v = mpz(631)**f; su = (317*u-1)//316; sv = (631*v-1)//630
        M = 104*su*sv
        import gmpy2
        T0 = (-157*gmpy2.invert((105*u*v) % M, M)) % M
        for j in (0, 1, 5, 999):
            T = T0 + j*M; s = (105*T*u*v + 157)//M
            assert 104*s*su*sv == 105*T*u*v + 157
            N1 = 2600351*s - 2612925*T
            ok &= (u*v*N1 == 13*s*(317*u + 631*v - 1) + 3906945)
            N10 = 2600351*((105*T0*u*v+157)//M) - 2612925*T0
            ok &= (N1 == N10 + 1365*j*(317*u + 631*v - 1))
            D = 104*s*317*631 - 105*T*316*630
            ok &= (D == 8*N1) and N1 >= 1
            ok &= (N1 % 13 != 0) and all(N1 % p for p in (3, 5, 7, 317, 631))
print('(b) Lemma E identity, Delta = 8 N1 >= 1, step formula, gcd(N1, 3*5*7*13*317*631) = 1:', bool(ok))
