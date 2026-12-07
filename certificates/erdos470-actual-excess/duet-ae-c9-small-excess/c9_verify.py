# Independent replay of the four AE-C9 controls with sympy divisor lists (no sieve).
from sympy import divisors, factorint
def s(n): return sum(divisors(n))
def v(p, n):
    k = 0
    while n % p == 0: n //= p; k += 1
    return k
for N in (1575, 20881875, 6601725, 9181575):
    f = factorint(N); a = f[3]; M = N // 3**a
    tauM = 1
    for p, b in f.items():
        if p != 3: tauM *= b + 1
    prim = s(N) > 2 * N and all(s(d) < 2 * d for d in divisors(N)[:-1])
    E = s(N) - 2 * N
    S1 = a + 1 <= tauM
    S2 = v(3, s(M) + 4) >= a
    S2exact = v(3, s(M) + 4) == a
    gcd1 = all(s(N) % p for p in f)
    twoad = v(2, s(N)) == 1 + v(2, N + 1)
    blocks = {p: v(p, s(N // p**b) + 2 * (p - 1)) >= b for p, b in f.items() if p != 3}
    print(N, f, "E=%d" % E, "primitive" if prim else "NOT", "S1" if S1 else "-", "S2" if S2 else "-",
          "v3exact" if S2exact else "v3>a", "nosupplier" if gcd1 else "supplier", "2adic" if twoad else "not2adic", "blocks:", blocks)
