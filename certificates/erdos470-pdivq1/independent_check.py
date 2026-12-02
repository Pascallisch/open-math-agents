"""Independent cross-check of sqfree_weird_search.c (pure Python + SymPy).

Re-implements the prefix tree separately and, for every deficient core m with
k-1 primes, tests EVERY prime q in (P+(m), sigma(m)/D) directly: mq is
semiperfect iff E = sigma(mq) - 2mq is a sum of distinct divisors of mq.
The subset sums of the divisors of m are an exact Python big-int bitset, so
no gap/interval logic is shared with the C program.

  python3 independent_check.py K [--even] [--max-q-count N]

Prints one line per weird number found and a summary.  Cores whose q-range has
more than N primes are listed as SKIPPED (no claim is made for them).
"""
import sys
from math import prod, isqrt
from sympy import nextprime, primerange

def subset_bits(primes):
    divs = [1]
    for p in primes:
        divs += [d * p for d in divs]
    b = 1
    for d in divs:
        b |= b << d
    return b

def cores(K, even):
    """All sorted prime tuples of length K-1 whose prefixes (incl. itself) are
    deficient and which can still become abundant with ONE more prime."""
    out = []
    def go(pr, m, S):
        r = K - len(pr)
        if r == 1:
            out.append((tuple(pr), m, S)); return
        last = pr[-1] if pr else (1 if even else 2)
        p = nextprime(last)
        if r == 2:
            D = 2 * m - S
            # need q > p with S(p+1)(q+1) > 2 m p q, i.e. (Dp-S)(Dq-S) < S(S+D)
            while True:
                if D * p > S:  # m p deficient
                    if (D * p - S) ** 2 >= S * (S + D):
                        break
                    go(pr + [p], m * p, S * (p + 1))
                p = nextprime(p)
            return
        while True:
            w = [p]
            for _ in range(r - 1):
                w.append(nextprime(w[-1]))
            # exact: can r primes >= p make it abundant?
            if S * prod(x + 1 for x in w) <= 2 * m * prod(w):
                break
            if S * (p + 1) < 2 * m * p:
                go(pr + [p], m * p, S * (p + 1))
            p = nextprime(p)
    go([], 1, 1)
    return out

def main():
    K = int(sys.argv[1]); even = '--even' in sys.argv
    maxc = 10**7
    if '--max-q-count' in sys.argv:
        maxc = int(sys.argv[sys.argv.index('--max-q-count') + 1])
    cs = cores(K, even)
    nweird = nq = skipped = 0
    for pr, m, S in cs:
        D = 2 * m - S
        P = pr[-1]
        qmax = (S - 1) // D           # D q < S
        if qmax <= P:
            continue
        est = qmax  # rough count guard
        if qmax - P > maxc * 20:
            print("SKIPPED", pr, "qmax", qmax); skipped += 1; continue
        A = subset_bits(pr)
        for q in primerange(P + 1, qmax + 1):
            nq += 1
            E = S - D * q
            if A >> E & 1:
                continue
            ok = False
            c = 1
            while c * q <= E:
                if (A >> c & 1) and (A >> (E - c * q) & 1):
                    ok = True; break
                c += 1
            if not ok:
                n = m * q
                print("WEIRD", pr + (q,), "n", n, "E", E); nweird += 1
    print(f"K={K} even={even} cores={len(cs)} primes_q_tested={nq} weird={nweird} skipped_cores={skipped}")

if __name__ == '__main__':
    main()
