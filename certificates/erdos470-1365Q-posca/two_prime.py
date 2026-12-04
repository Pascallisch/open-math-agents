"""Final-two-prime factorisation for A*sigma(Q) = B*Q + C, Q = m*p*q (p < q primes not dividing m).

With s = A*sigma(m), d = B*m - s (> 0 needed):
    s(p+1)(q+1) = B m p q + C   <=>   (d p - s)(d q - s) = s^2 + d (s - C) =: M.
For the 1365Q route: A = 64, B = 65, C = 65 (from 64 sigma(Q) = 65 (Q+1)).
A single final prime instead needs  d q = s - C,  i.e.  d | s - C.

  python3 two_prime.py control     # planted controls (small m, recovered from the factorisation)
  python3 two_prime.py obstacle    # sizes for prefixes m of 44 primes > 2730 (the 1365Q case)
"""
import sys
from math import isqrt, prod, log10
from sympy import factorint, isprime, nextprime, divisors

def sig(ps): return prod(p + 1 for p in ps)

def solve_two(ps, A, B, C, pmin, M_factors=None):
    m = prod(ps); s = A * sig(ps); d = B * m - s
    assert d > 0
    M = s * s + d * (s - C)
    out = []
    for X in divisors(M) if M_factors is None else M_factors:
        if X * X >= M: continue
        if (X + s) % d: continue
        Y = M // X
        if (Y + s) % d: continue
        p, q = (X + s) // d, (Y + s) // d
        if pmin < p < q and isprime(p) and isprime(q) and m % p and m % q:
            out.append((p, q))
    return out

def control():
    for ps, p, q in [((2741, 2749), 2753, 2767), ((2731, 2741, 2749), 3001, 1000003), ((2731,), 2741, 10**9 + 7)]:
        A, B = 64, 65
        C = A * sig(ps) * (p + 1) * (q + 1) - B * prod(ps) * p * q
        if B * prod(ps) - A * sig(ps) <= 0:
            print("skip (prefix not 65/64-deficient)", ps); continue
        got = solve_two(ps, A, B, C, max(ps))
        print("control m=%s planted=(%d,%d) C=%d recovered=%s" % (ps, p, q, C, got))
        assert (p, q) in got
    print("CONTROL OK")

def obstacle():
    # Prefixes made of 44 primes > 2730: consecutive primes, then one swap at a time.
    base, p = [], 2730
    while len(base) < 60:
        p = nextprime(p); base.append(p)
    print("prefix  log10(m)  log10(d)  d>0  log10(M)  penultimate-p window")
    for drop in range(0, 8):
        ps = [x for i, x in enumerate(base[:45]) if i != drop][:44]
        m = prod(ps); s = 64 * sig(ps); d = 65 * m - s
        if d <= 0:
            print(f"drop#{drop}: prefix already reaches 65/64 (d<=0)"); continue
        M = s * s + d * (s - 65)
        lo = s // d + 1; hi = (s + isqrt(M)) // d
        print(f"drop#{drop}: {log10(m):.1f}  {log10(d):.1f}  yes  {log10(M):.1f}  ({lo}, {hi}]")

def last_prime(ps, p, C=65):
    """Q = m p q: q is forced, q = (s' - C)/d' with s' = 64 sigma(m p), d' = 65 m p - s'."""
    m = prod(ps) * p; s = 64 * sig(ps) * (p + 1); d = 65 * m - s
    if d <= 0 or (s - C) % d: return None
    q = (s - C) // d
    return q if q > p and isprime(q) else None

def cover(drops):
    """Exact coverage: prefixes = first 44+drops eligible primes > 2730 with `drops` of them removed
    (all such choices); every prime p > max(prefix) in the abundance window is tested."""
    from itertools import combinations
    base, p = [], 2730
    while len(base) < 44 + drops:
        p = nextprime(p); base.append(p)
    nprefix = npairs = hits = 0
    for rem in combinations(range(len(base)), drops):
        ps = [x for i, x in enumerate(base) if i not in rem]
        m = prod(ps); s = 64 * sig(ps); d = 65 * m - s
        if d <= 0: continue
        M = s * s + d * (s - 65)
        hi = (s + isqrt(M)) // d
        nprefix += 1
        p = nextprime(max(max(ps), s // d))
        while p <= hi:
            if p not in ps:
                npairs += 1
                q = last_prime(ps, p)
                if q:
                    hits += 1; print("CANDIDATE", ps, p, q)
            p = nextprime(p)
    print(f"drops={drops} prefixes={nprefix} (prefix,p) pairs tested={npairs} solutions={hits}")

def control_last():
    # planted: make the last-prime test fire on a constructed C (sanity of last_prime's algebra)
    for ps, p, q in [([2741], 2749, 2753), ([2731, 2741, 2749], 3001, 1000003)]:
        C = 64 * sig(ps) * (p + 1) * (q + 1) - 65 * prod(ps) * p * q
        got = last_prime(ps, p, C)
        print("last-prime control", ps, p, "planted q", q, "recovered", got); assert got == q
    print("LAST-PRIME CONTROL OK")

if __name__ == '__main__':
    {'control': lambda: (control(), control_last()), 'obstacle': obstacle, 'cover1': lambda: cover(1), 'cover2': lambda: cover(2)}[sys.argv[1]]()
