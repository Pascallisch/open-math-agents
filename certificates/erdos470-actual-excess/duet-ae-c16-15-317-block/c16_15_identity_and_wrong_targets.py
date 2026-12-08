"""C16.15 (part 2).
(a) The 317-block identity.  For Q = 317^e R (317 not dividing R), P = 317^e, s = sigma(317^e), F = 104 sigma(Q) - 105 Q:
        F - 157 = 4 P s (m' - m),   m = (105 R + 49769)/(4 s),   m' = (26 sigma(R) + 12403)/P      (rationals).
    Checked here with exact fractions on random R (any integers, sigma computed honestly) for e = 4..40.
    Consequences: s | F - 157 iff s | 105 R + 49769 (the 317 output passes); P | F - 157 iff P | 26 sigma(R) + 12403;
    the equation F = 157 iff m = m'.
(b) Physical wrong targets with the 317 output passing, at e = 4, 10, 16, 22, 28: Q = 317^e K X where K is a run of
    admissible primes from 947 upward making 317^e K abundant past 105/104, and X is the least admissible prime
    above them in the class R = K X = -49769 / 105 (mod s) (Dirichlet).  Every R372 support and side condition is
    checked from the factorization; F > 157, s | F - 157.  So the 317-block output congruence is no obstruction at any
    exponent; these are wrong targets, not solutions."""
import random
from fractions import Fraction
from math import gcd, prod
from sympy import factorint, isprime, nextprime, divisor_sigma
def sig(n): return int(divisor_sigma(n))
rng = random.Random(20261208)
for e in range(4, 41, 2):
    P = 317**e; s = (317*P - 1)//316
    for _ in range(5):
        R = rng.randrange(1, 10**12)
        if R % 317 == 0: continue
        Q = P*R; F = 104*s*sig(R) - 105*Q
        m = Fraction(105*R + 49769, 4*s); mp = Fraction(26*sig(R) + 12403, P)
        assert F - 157 == 4*P*s*(mp - m)
        assert ((F - 157) % s == 0) == ((105*R + 49769) % s == 0)
        assert ((F - 157) % P == 0) == ((26*sig(R) + 12403) % P == 0)
print("(a) identity F - 157 = 4 P s (m' - m): exact on 95 random R, e = 4..40 (even): OK")
def ok_prime(p, used): return p > 942 and gcd(p + 1, 105*157*317) == 1 and all(gcd(p + 1, q) == 1 and (q + 1) % p for q in used)
for e in (4, 10, 16, 22, 28):
    P = 317**e; s = (317*P - 1)//316
    K = []; A = Fraction(317*P - 1, 316*P); p = 941
    while A*(1 + Fraction(1, 10**7)) <= Fraction(105, 104):     # leave room for the last prime
        p = nextprime(p)
        if ok_prime(p, K + [317]) and s % p: K.append(p); A *= Fraction(p + 1, p)
    Kp = prod(K)
    r = (-49769)*pow(105, -1, s) % s; x0 = r*pow(Kp, -1, s) % s
    X = x0
    while X <= max(K): X += s
    while True:
        if isprime(X) and ok_prime(X, K + [317]) and gcd(X, Kp*s) == 1 and all((q + 1) % X for q in K):
            R = Kp*X; Q = P*R; f = factorint(Q)
            sQ = prod((q**(a+1) - 1)//(q - 1) for q, a in f.items())
            if gcd(Q, sQ) == 1 and gcd(sQ, 105*157) == 1: break
        X += s
    F = 104*sQ - 105*Q
    assert all(q > 942 or q == 317 for q in f) and f[317] == e and F > 157 and (F - 157) % s == 0
    print("(b) e = %2d: Q = 317^%d * K * X, K = %d primes %d..%d, X = %d (%d digits); F = %.4e > 157, sigma(317^%d) | F - 157; "
          "317^%d | F - 157: %s" % (e, e, len(K), K[0], K[-1], X, len(str(X)), F, e, e, (F - 157) % P == 0))
# (c) Two-sided: both 317-block congruences hold (317^e sigma(317^e) | F - 157, m and m' integers) but F != 157.
# R = K X Y: X is the next admissible prime after K; Y is the least admissible prime in the CRT class
#   K X Y = -49769/105 (mod s),  sigma(K)(X + 1)(Y + 1) = -12403/26 (mod P),  K X Y = 3 (mod 4).
print("(c) two-sided controls: Q = 317^e K X Y with both 317-block congruences, F - 157 = 4 P s (m' - m), m' != m")
for e in (4, 10, 16):
    P = 317**e; s = (317*P - 1)//316
    K = []; A = Fraction(317*P - 1, 316*P); p = 941
    while A <= Fraction(105, 104):
        p = nextprime(p)
        if ok_prime(p, K + [317]) and s % p: K.append(p); A *= Fraction(p + 1, p)
    Kp = prod(K); sK = prod(q + 1 for q in K)
    X = nextprime(K[-1])
    while not (ok_prime(X, K + [317]) and s % X and all((q + 1) % X for q in K)): X = nextprime(X)
    r = (-49769)*pow(105, -1, s) % s; a = r*pow(Kp*X, -1, s) % s                     # Y mod s
    c = (-12403)*pow(26, -1, P) % P; b = (c*pow(sK*(X + 1), -1, P) - 1) % P           # Y mod P
    d = 3*pow(Kp*X, -1, 4) % 4                                                       # Y mod 4
    from sympy.ntheory.modular import crt
    y0, Mod = crt([s, P, 4], [a, b, d]); y0 = int(y0); Mod = int(Mod)
    Y = y0
    while True:
        if Y > X and isprime(Y) and ok_prime(Y, K + [317, X]) and gcd(Y, Kp*X*s) == 1 and all((q + 1) % Y for q in K + [X]):
            R = Kp*X*Y; Q = P*R; f = factorint(Q)
            sQ = prod((q**(a_+1) - 1)//(q - 1) for q, a_ in f.items())
            if gcd(Q, sQ) == 1 and gcd(sQ, 105*157) == 1: break
        Y += Mod
    sR = sQ//s; F = 104*sQ - 105*Q
    m = Fraction(105*R + 49769, 4*s); mp = Fraction(26*sR + 12403, P)
    assert m.denominator == 1 and mp.denominator == 1 and F - 157 == 4*P*s*(mp - m) and F != 157
    assert all(q > 942 or q == 317 for q in f)
    print("    e = %2d: K = %d primes %d..%d, X = %d, Y = %d digits; m = %d digits, m' - m = %s; F - 157 = %.4e, "
          "divisible by 4 * 317^%d * sigma(317^%d): %s" % (e, len(K), K[0], K[-1], X, len(str(Y)), len(str(m.numerator)),
          "%.4e" % float(mp - m), F - 157, e, e, (F - 157) % (4*P*s) == 0))
