"""AE-P1 one-repeat terminals (Posca / Grok Bot / Team Existence, E470-P1).
Target: 104 sigma(Q) = 105 Q + 157, 317^4 || Q, 631 does not divide Q, every exterior prime > 942.
General form for controls: alpha*sigma(Q) - beta*Q = c with c > 0 (target: 104, 105, 157).

Local facts (target only): sigma(Q) = 2 (mod 3); gcd(sigma(Q), 3*5*7*157*317) = 1 (gcd(sigma,105) | 157,
gcd(sigma,Q) | 157, and 157 does not divide Q).  Every block sigma(p^e) must be coprime to BAD = 3*5*7*157*317.
A singleton s therefore has s = 1 (mod 3) and gcd(s+1, BAD) = 1.

Exact terminal identity.  For a prefix with A = alpha*sigma(H), B = beta*H and a last prime v of exponent b,
put d = B - A.  If b = 1:  A(v+1) = Bv + c  <=>  v = (A - c)/d.
If b >= 2:  A sigma(v^b) = B v^b + c  <=>  sigma(v^(b-1)) * (B - d v) = d + c   (use v^b = (v-1)sigma(v^(b-1)) + 1).
Then k = B - d v is a positive integer, and k < d because d + c < d sigma(v^(b-1)) whenever c < d*v (v > c).
So v = floor(B/d), k = B mod d != 0, k | d + c, and sigma(v^(b-1)) = (d + c)/k fixes b (pure-power test).
Necessary: d > 0 (if A >= B the left side exceeds the right side by more than c).

LANE M (independent reconstruction of mixed-terminal-rank-nine.md at 3d5e176):
  Q = 317^4 r^h s_1...s_7, h >= 2 unbounded, r anywhere > 942, s_1 < ... < s_7.  Prefix = s_1..s_6 sorted.
  Prefix bound (exact): next singleton s with m = 7 - i singletons left (all >= s) and r^h (factor < 947/946):
      947 A (s+1)^m > 946 B s^m.   Prefix must be deficient (A < B).
  Terminal {r^h, q = s_7}: smaller base u = min(r, q) satisfies A u^2 > B (u-1)^2 (saturation).
    q < r (singleton first): A' = A(q+1), B' = Bq, d' > 0, then r, h from the identity above (b = h >= 2).
    r < q (repeated first): z = r^h, j = r d - B, eta = A + c(r-1):  q (j z + A) = r A z - eta.
       j = 0 impossible (r | B).  j < 0: z <= (A-1)/(-j).  j > 0: q <= K = max{x <= (rA-1)/j, x = 1 mod 6},
       discard if K <= max(r, s_6); else z <= (A K + eta)/(r A - j K).  Each power tested by exact division.
LANE RT (open case of Q = 317^4 r^2 t^4 s_1..s_6 where r or t is among the two largest primes):
  Eight primes sorted ascending, labels = permutation of 'rt111111' whose last two labels are not both '1'
  (26 patterns; the 30 with two singleton tops were closed in commit 3e479d1).  Prefix = first six primes.
  Prefix bounds as in ae_rt.py (deficiency by bisection, exact reachability over remaining labels).
  Terminal {u < v}: u from the first deficient value (A sigma(u^a) < B u^a) while A sigma(u^a) u > B u^a (u-1)
  (sigma(v^b)/v^b < v/(v-1) < u/(u-1)); v from the exact identity.  No factorisation, no sieve window.
  python3 ae_one.py units M|RT  |  control  |  run M|RT OUT
"""
import sys, os, time
from math import gcd
from itertools import permutations
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ae'))
from ae_search import sig, nextp, isprime
BAD = 3 * 5 * 7 * 157 * 317
UCAP = 5 * 10**7                       # max integers in a u-window before logging GAP
EXP = {'r': 2, 't': 4, '1': 1}; MOD3 = {'r': 2, 't': 1, '1': 1}
RT_PATTERNS = sorted(p for p in set(permutations('rt111111')) if not (p[6] == '1' and p[7] == '1'))
def okblock(p, e): return gcd(sig(p, e), BAD) == 1
def newstats():
    return dict(prefixes=0, u=0, singleton_first=0, repeated_first=0, jneg=0, jpos=0, Kdiscard=0, powers=0,
                quot=0, idhits=0, GAP=0, Umax=0)
def verify(fac, alpha=104, beta=105, c=157):
    Q = 1; S = 1
    for p, e in fac: assert isprime(p); Q *= p**e; S *= sig(p, e)
    assert len(set(p for p, _ in fac)) == len(fac)
    return Q, S, alpha * S, beta * Q + c, alpha * S == beta * Q + c
def last_prime(A, B, b, c):
    """exact: all (v, b') with A sigma(v^b') = B v^b' + c; b = fixed exponent or None (any >= 2). Returns list."""
    d = B - A
    if d <= 0: return []
    if b == 1:
        if (A - c) % d: return []
        return [((A - c) // d, 1)]
    v, k = divmod(B, d)
    if k == 0 or (d + c) % k or v < 2: return []
    s = (d + c) // k; out = []
    # sigma(v^(e)) = s for e = b-1 (fixed) or any e >= 1
    t = 1 + v; e = 1; pw = v
    while t < s: pw *= v; t += pw; e += 1
    if t == s and (b is None or e + 1 == b): out.append((v, e + 1))
    return out
# ------------------------------------------------------------------ lane M
def m_tree(alpha, beta, c, stats, hits, log, h1=None, h2=None, fixed=None, counts=None):
    H0, S0 = 317**4, sig(317, 4)
    def rec(hs, H, Sg):
        i = len(hs); A, B = alpha * Sg, beta * H
        if A >= B: return
        if counts is not None: counts[i] = counts.get(i, 0) + 1
        if i == 6:
            stats['prefixes'] += 1; m_terminal(hs, H, Sg, alpha, beta, c, stats, hits, log); return
        m = 7 - i
        s = nextp(hs[-1] if hs else 942)
        while 947 * A * (s + 1)**m > 946 * B * s**m:
            take = True
            if fixed is not None and i < len(fixed): take = (s == fixed[i])
            elif i == 0 and h1 is not None: take = (s == h1)
            elif i == 1 and h2 is not None: take = (s == h2)
            if take and s % 3 == 1 and gcd(s + 1, BAD) == 1:
                rec(hs + [s], H * s, Sg * (s + 1))
            if fixed is not None and i < len(fixed) and s >= fixed[i]: return
            if i == 0 and h1 is not None and s >= h1: return
            if i == 1 and h2 is not None and s >= h2: return
            s = nextp(s)
    rec([], H0, S0)
def m_terminal(hs, H, Sg, alpha, beta, c, stats, hits, log):
    A, B = alpha * Sg, beta * H; d = B - A; s6 = hs[-1]; used = set(hs) | {317}
    u = 947
    if B * (u - 1)**2 >= A * u * u: return
    # upper end of u: largest with A u^2 > B (u-1)^2  -> u < B/(d') approx; walk primes
    while A * u * u > B * (u - 1)**2:
        stats['u'] += 1
        if u not in used:
            # (a) q = u singleton smaller, r > q
            if u > s6 and u % 3 == 1 and gcd(u + 1, BAD) == 1:
                stats['singleton_first'] += 1
                for r, h in last_prime(A * (u + 1), B * u, None, c):
                    stats['idhits'] += 1
                    if r > u and isprime(r) and r not in used:
                        report(hs, [(r, h), (u, 1)], alpha, beta, c, hits, log, 'M')
            # (b) r = u repeated smaller, q > max(r, s6)
            stats['repeated_first'] += 1
            r = u; j = r * d - B; eta = A + c * (r - 1)
            if j < 0:
                stats['jneg'] += 1; zmax = (A - 1) // (-j)
            elif j > 0:
                stats['jpos'] += 1
                K = (r * A - 1) // j; K -= (K - 1) % 6
                if K <= max(r, s6): stats['Kdiscard'] += 1; zmax = 0
                else: zmax = (A * K + eta) // (r * A - j * K)
            else: zmax = 0
            z = r * r; h = 2
            while z <= zmax:
                stats['powers'] += 1
                num, den = r * A * z - eta, j * z + A
                if den > 0 and num > 0:
                    stats['quot'] += 1
                    if num % den == 0:
                        q = num // den; stats['idhits'] += 1
                        if q > max(r, s6) and q % 3 == 1 and isprime(q) and q not in used:
                            report(hs, [(r, h), (q, 1)], alpha, beta, c, hits, log, 'M')
                z *= r; h += 1
        u = nextp(u)
    stats['Umax'] = max(stats['Umax'], u)
def report(hs, tail, alpha, beta, c, hits, log, lane, labels=None):
    if labels is None: fac = [(317, 4)] + [(s, 1) for s in hs] + tail
    else: fac = [(317, 4)] + [(s, EXP[l]) for s, l in zip(hs, labels)] + tail
    if len(set(p for p, _ in fac)) != len(fac): return
    Q, S, L, R, ok = verify(fac, alpha, beta, c)
    if ok:
        hits.append(tuple(sorted(fac)))
        log(f"VERIFIED_HIT lane={lane} factorization={sorted(fac)} Q={Q} sigma(Q)={S} lhs={L} rhs={R} equal={ok}")
def m_units():
    out = []; A, B = 104 * sig(317, 4), 105 * 317**4
    s = 947
    while 947 * A * (s + 1)**7 > 946 * B * s**7:
        if s % 3 == 1 and gcd(s + 1, BAD) == 1:
            A1, B1 = A * (s + 1), B * s; t = nextp(s)
            while 947 * A1 * (t + 1)**6 > 946 * B1 * t**6:
                if t % 3 == 1 and gcd(t + 1, BAD) == 1: out.append(('M', s, t))
                t = nextp(t)
        s = nextp(s)
    return out
# ------------------------------------------------------------------ lane RT
def first_def(A, B, e, h):
    f = lambda x: A * sig(x, e) - B * x**e
    if f(h) < 0: return h
    a, b = h, 2 * h
    while f(b) >= 0: a, b = b, 2 * b
    while b - a > 1:
        m = (a + b) // 2
        if f(m) >= 0: a = m
        else: b = m
    return nextp(a)
def reach(A, B, h, rem):
    for e in rem: A *= sig(h, e); B *= h**e
    return A > B
def admissible(h, lab): return h % 3 == MOD3[lab] and okblock(h, EXP[lab]) and h != 631
def rt_tree(pat, alpha, beta, c, stats, hits, log, h1=None, fixed=None):
    exps = [EXP[x] for x in pat]
    def rec(hs, H, Sg):
        i = len(hs); A, B = alpha * Sg, beta * H
        if A >= B: return
        if i == 6:
            stats['prefixes'] += 1; rt_terminal(pat, hs, H, Sg, alpha, beta, c, stats, hits, log); return
        lab = pat[i]; e = EXP[lab]; rem = exps[i:]
        h = first_def(A, B, e, nextp(hs[-1] if hs else 942))
        while reach(A, B, h, rem):
            take = True
            if fixed is not None and i < len(fixed): take = (h == fixed[i])
            elif i == 0 and h1 is not None: take = (h == h1)
            if take and admissible(h, lab): rec(hs + [h], H * h**e, Sg * sig(h, e))
            if fixed is not None and i < len(fixed) and h >= fixed[i]: return
            if i == 0 and h1 is not None and h >= h1: return
            h = nextp(h)
    rec([], 317**4, sig(317, 4))
def rt_terminal(pat, hs, H, Sg, alpha, beta, c, stats, hits, log):
    A, B = alpha * Sg, beta * H; la, lb = pat[6], pat[7]; a, b = EXP[la], EXP[lb]; used = set(hs) | {317}
    u = first_def(A, B, a, nextp(hs[-1])); u0 = u
    while A * sig(u, a) * u > B * u**a * (u - 1):
        if u - u0 > UCAP:
            stats['GAP'] += 1; log(f"GAP pattern={''.join(pat)} prefix={hs} u>{u}"); return
        stats['u'] += 1
        if u not in used and admissible(u, la):
            for v, bb in last_prime(A * sig(u, a), B * u**a, b, c):
                stats['idhits'] += 1
                if v > u and admissible(v, lb) and v not in used and isprime(v):
                    report(hs, [(u, a), (v, b)], alpha, beta, c, hits, log, 'RT', labels=pat[:6])
        u = nextp(u)
    stats['Umax'] = max(stats['Umax'], u)
def rt_units():
    out = []; A, B = 104 * sig(317, 4), 105 * 317**4
    for pat in RT_PATTERNS:
        e = EXP[pat[0]]; exps = [EXP[x] for x in pat]
        h = first_def(A, B, e, 943)
        while reach(A, B, h, exps):
            if admissible(h, pat[0]): out.append((''.join(pat), h))
            h = nextp(h)
    return out
# ------------------------------------------------------------------ controls
def planted(fac):
    from sympy import mod_inverse
    Q = 1; S = 1
    for p, e in fac: Q *= p**e; S *= sig(p, e)
    assert gcd(S, Q) == 1
    al = mod_inverse(S, Q); be = (al * S - 1) // Q
    return al, be
def nxt(x, ok):
    x = nextp(x)
    while not ok(x): x = nextp(x)
    return x
def control():
    n = 0; okS = lambda x: x % 3 == 1 and gcd(x + 1, BAD) == 1
    # lane M: both orderings (r < q, q < r), r anywhere relative to the prefix
    base = [nxt(942, okS)]
    while len(base) < 6: base.append(nxt(base[-1], okS))
    cases = []
    for r, h in ((947, 2), (nxt(base[2], lambda x: True), 3), (nxt(base[-1] * 2, lambda x: True), 2)):
        q = nxt(max(r, base[-1]) * 3, okS); cases.append((r, h, q))      # r < q
    q = nxt(base[-1] * 2, okS); r = nxt(q * 5, lambda x: True); cases.append((r, 2, q))   # q < r
    q = nxt(base[-1] * 3, okS); r = nxt(q * 2, lambda x: True); cases.append((r, 5, q))
    for r, h, q in cases:
        fac = [(317, 4)] + [(s, 1) for s in base] + [(r, h), (q, 1)]
        try: al, be = planted(fac)
        except AssertionError: continue
        for head in (6, 5):
            st = newstats(); hits = []
            m_tree(al, be, 1, st, hits, lambda m: None, fixed=base[:head])
            ok = tuple(sorted(fac)) in hits
            print(f"M control r^h={r}^{h} q={q} {'r<q' if r < q else 'q<r'} head={head} found={ok} {st}", flush=True)
            assert ok; n += 1
    # lane RT: every terminal label pair (r1, 1r, t1, 1t, rt, tr)
    for tail in ('r1', '1r', 't1', '1t', 'rt', 'tr'):
        pat = next(p for p in RT_PATTERNS if ''.join(p[6:]) == tail); hs = []; x = 950
        for l in pat[:6]: x = nxt(x, lambda y, l=l: admissible(y, l)); hs.append(x)
        u = nxt(hs[-1] * 3, lambda y: admissible(y, pat[6])); v = nxt(u * 2, lambda y: admissible(y, pat[7]))
        fac = [(317, 4)] + [(s, EXP[l]) for s, l in zip(hs, pat[:6])] + [(u, EXP[pat[6]]), (v, EXP[pat[7]])]
        al, be = planted(fac)
        for head in (6, 4):
            st = newstats(); hits = []
            rt_tree(pat, al, be, 1, st, hits, lambda m: None, fixed=hs[:head])
            ok = tuple(sorted(fac)) in hits
            print(f"RT control pattern={''.join(pat)} prefix={hs[:head]} planted ({u}^{EXP[pat[6]]},{v}^{EXP[pat[7]]}) found={ok} {st}", flush=True)
            assert ok; n += 1
    # negative controls: perturbed c misses; congruence-violating label is pruned
    fac = [(317, 4)] + [(s, 1) for s in base] + [cases[0][:2], (cases[0][2], 1)]
    al, be = planted(fac); st = newstats(); hits = []
    m_tree(al, be, 2, st, hits, lambda m: None, fixed=base)
    assert not hits; print("negative control: M planted with c=2 instead of 1 -> no hit"); n += 1
    st = newstats(); hits = []
    rt_tree(RT_PATTERNS[0], 104, 105, 157, st, hits, lambda m: None, fixed=[967] if RT_PATTERNS[0][0] == 'r' else [971])
    assert st['prefixes'] == 0; print(f"negative control: pattern {''.join(RT_PATTERNS[0])} with inadmissible first prime -> 0 prefixes"); n += 1
    print("controls passed:", n); print("CONTROL OK")
# ------------------------------------------------------------------ driver
def work(u):
    st = newstats(); hits = []; lines = []; t = time.time()
    if u[0] == 'M': m_tree(104, 105, 157, st, hits, lines.append, h1=u[1], h2=u[2])
    else: rt_tree(tuple(u[0]), 104, 105, 157, st, hits, lines.append, h1=u[1])
    return u, st, hits, lines, time.time() - t
if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'units':
        us = m_units() if sys.argv[2] == 'M' else rt_units(); print(len(us))
    elif cmd == 'control': control()
    elif cmd == 'counts':
        cnt = {}; st = newstats(); m_tree(104, 105, 157, st, [], print, counts=cnt); print(cnt, st)
    elif cmd == 'run':
        from multiprocessing import Pool
        lane, OUT = sys.argv[2], sys.argv[3]
        us = m_units() if lane == 'M' else rt_units(); done = set()
        key = lambda u: ','.join(map(str, u))
        if os.path.exists(OUT):
            for l in open(OUT):
                if l.startswith('UNIT_DONE'): done.add(l.split()[1])
        todo = [u for u in us if key(u) not in done]
        print(f"lane={lane} units={len(us)} done={len(done)} todo={len(todo)}", flush=True)
        with Pool(4) as pool, open(OUT, 'a') as f:
            for u, st, hits, lines, secs in pool.imap_unordered(work, todo, chunksize=1):
                for l in lines: f.write(l + "\n")
                f.write(f"UNIT_DONE {key(u)} secs={secs:.1f} stats={st} hits={len(hits)}\n"); f.flush()
                if hits: print("HIT", u, flush=True)
        print("ALL DONE", flush=True)
