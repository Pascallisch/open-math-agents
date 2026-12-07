# Controls for checkpoint 51 on every odd solution M <= 10^8 of 2 sigma(M) = 3(M + 1) (sieveM.out, from checkpoint 50):
#  T4  M = Q n^2 (Q squarefree), M + 1 = Q n^2 + 1 = Norm(1 + n sqrt(-Q)); every prime q | M + 1 (q = 2 included) has
#      (-Q/q) = +1 (Kronecker), so Q = 7 (mod 8) in the nonsquare branch; every prime q >= 5 of sigma(M) divides M + 1;
#      hence for every block, sigma(l^a) with 2s and 3s removed has Jacobi symbol (-Q | .) = +1.
#  T4b for odd-exponent p and q >= 5 with q | sigma(p^a) and q | p + 1: (Q/p | q) = +1.
#  P1  one odd-exponent prime (k = 1), M = p^a n^2: p = 7 (mod 8), v2(p+1) + v2(a+1) = v2(M+1); for a = 1,
#      p = (2s - 3)/(3n^2 - 2s) with s = sigma(n^2).
#  T5  (5 not dividing M) v5(sigma(M)) = v5(M + 1); 5 | sigma(l^a) iff (l=1 mod 5, 5|a+1), (l=4, a odd) or (l=2,3, 4|a+1).
from sympy import factorint, divisor_sigma, jacobi_symbol
from sympy.functions.combinatorial.numbers import legendre_symbol
from math import isqrt
def v(p, n):
    c = 0
    while n % p == 0: n //= p; c += 1
    return c
def kron(a, q):
    if q == 2: return 1 if a % 8 in (1, 7) else (-1 if a % 8 in (3, 5) else 0)
    return legendre_symbol(a % q, q)
def strip(n):
    while n % 2 == 0: n //= 2
    while n % 3 == 0: n //= 3
    return n
for line in open('sieveM.out'):
    if line.startswith('count'): continue
    M = int(line.split()[0]); f = factorint(M); s = int(divisor_sigma(M))
    Q = 1
    for l, a in f.items():
        if a % 2: Q *= l
    n = isqrt(M // Q); assert Q*n*n == M
    split = all(kron(-Q, q) == 1 for q in factorint(M + 1))
    sig_in = all((M + 1) % q == 0 for q in factorint(s) if q >= 5)
    blocks = all(jacobi_symbol((-Q) % strip(int(divisor_sigma(l**a))), strip(int(divisor_sigma(l**a)))) == 1
                 for l, a in f.items() if strip(int(divisor_sigma(l**a))) > 1)
    out = [M, f, 'Q=%d' % Q, 'Q%%8=%d' % (Q % 8), 'T4 split', split, 'sigma primes | M+1', sig_in, 'block Jacobi', blocks]
    odd = [(l, a) for l, a in f.items() if a % 2]
    t4b = all(kron(Q // p, q) == 1 for p, a in odd for q in factorint(int(divisor_sigma(p**a)))
              if q >= 5 and (p + 1) % q == 0)
    out += ['T4b', t4b]
    if len(odd) == 1:
        (p, a), = odd; t = v(2, M + 1)
        P1 = p % 8 == 7 and v(2, p + 1) + v(2, a + 1) == t
        if a == 1:
            ss = int(divisor_sigma(n*n)); P1 = P1 and (2*ss - 3) % (3*n*n - 2*ss) == 0 and (2*ss - 3)//(3*n*n - 2*ss) == p
        out += ['P1(k=1)', P1]
    if M % 5:
        T5 = v(5, s) == v(5, M + 1) and all(((l % 5 == 1 and (a + 1) % 5 == 0) or (l % 5 == 4 and a % 2 == 1)
              or (l % 5 in (2, 3) and (a + 1) % 4 == 0)) == (int(divisor_sigma(l**a)) % 5 == 0) for l, a in f.items())
        out += ['T5', T5]
    print(*out)
