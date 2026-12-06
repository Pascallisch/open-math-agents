# Square-successor blocks p^(q^2-1) in the exactly-three-even two-large-output family, p<=15991, q in {3,5,7}.
# Unramified: Phi_q(p)=R_q(p) must be a prime l_i>313 (small-base Nagell-Ljunggren), Phi_{q^2}(p) a power of one prime l_j=1 mod 2q^2.
import time
from sympy import isprime, primerange, perfect_power, factorint, n_order
R = lambda p, m: (p**m - 1)//(p - 1)
def phi_q2(p, q): return R(p**q, q)
P = list(primerange(3, 15992)); out = []
t0 = time.time()
for q in (3, 5, 7):
    n = 0
    for p in P:
        a = R(p, q)
        if a <= 313 or not isprime(a): continue
        b = phi_q2(p, q)
        if p % q == 1: continue  # q would ramify (third output)
        pw = perfect_power(b); base, e = (pw if pw else (b, 1))
        if isprime(base) and base > 313 and base % (2*q*q) == 1:
            out.append((q, p, a, base, e)); n += 1
    print('q=%d: square-successor blocks with prime R_q(p) and prime-power Phi_{q^2}(p): %d  (%.0fs)' % (q, n, time.time() - t0))
for t in out[:20]: print('  q=%d p=%d  l_i=R_q(p)=%d  l_j=%d^%d (digits %d)' % (t[0], t[1], t[2], t[3], t[4], len(str(t[3]))))
# Compatibility: the other two even blocks have support in {l_i,l_j}; neither is pure at l_i (Goormaghtigh). Test
# (a) l_j a prime repunit at a base <=15991, (b) a dual base p'<=15991 with ord_{l_i}(p') = ord_{l_j}(p') odd prime.
res = []
for (q, p, li, lj, e) in out:
    pj = [(b, m) for b in P if b != p for m in primerange(3, 400) if R(b, m) == lj] if lj < 10**80 else 'skipped'
    fi = factorint(li - 1)
    duals = []
    for b in P:
        if b == p or b % li in (0, 1) or b % lj in (0, 1): continue
        o = n_order(b, li)
        if o > 2 and isprime(o) and pow(b, o, lj) == 1 and (lj - 1) % o == 0:
            duals.append((b, o))
    res.append((q, p, li, lj, pj, duals))
    print('q=%d p=%d: pure partner at l_j %s; dual partners (common odd prime order) %s' % (q, p, pj, duals[:5]))
