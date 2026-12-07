"""AE-P6 variant (base 317^4 * 631, four singletons; all bounds as below with 6 -> NS = 4).
AE-P5: exact two-repeat terminal and rank nine Q = 317^4 X^a Y^b s_1...s_6 (Posca / Grok Bot / Team Existence).
Scope: eight distinct primes > 942 (631 absent), six singletons s_1 < ... < s_6, two repeated primes X < Y with
arbitrary exponents a, b >= 2, placed anywhere relative to the singletons.  Target alpha sigma(Q) - beta Q = c
(104, 105, 157); controls use alpha = sigma(Q)^-1 mod Q, c = 1.

Prefix (exact): H = 317^4 s_1..s_i.  A = alpha sigma(H), B = beta H.  Node needs A < B.  Next singleton s with
m = 6 - i singletons left (all >= s) and two repeated blocks (each sigma(p^e)/p^e < p/(p-1) <= 947/946):
    947^2 A (s+1)^m > 946^2 B s^m.     Filters: s = 1 (mod 3), gcd(s+1, 3*5*7*157*317) = 1 (exact, from target).

Terminal at the six-prefix (A, B, d = B - A > 0):
 (1) Saturation: A sigma(X^a) sigma(Y^b) > B X^a Y^b and X < Y give A X^2 > B (X-1)^2: X in [947, U] (finite).
 (2) For fixed X and a: A' = A sigma(X^a), B' = B X^a, d' = B' - A'.  d' > 0 is necessary, and then (b >= 2)
     sigma(Y^(b-1)) (B' - d' Y) = d' + c forces Y = Y_a := floor(B'/d')  (0 < B' - d'Y < d').
     r_a = A'/B' increases strictly with a, to L = A X / (B (X-1)) (L != 1: else X | 105 H).
       L > 1: r_a >= 1 from some a on, so only finitely many a have d' > 0.
       L < 1: B'/d' = 1/(1 - r_a) increases to Yinf = B(X-1)/(B(X-1) - A X); Y_a is nondecreasing, bounded by
       Ystar = largest integer < Yinf, and equals Ystar for all a >= a0.  The loop runs until Y_a = Ystar.
     So the possible Y for this X form an explicit finite set  {Y_a} U {Ystar}.
 (3) Fixed pair (X, Y): with z = X^a, w = Y^b,
     A (Xz-1)(Yw-1) = B (X-1)(Y-1) z w + c (X-1)(Y-1)   <=>   (D z - A Y)(D w - A X) = R,
     D = A X Y - B (X-1)(Y-1),   R = A^2 X Y + D (c (X-1)(Y-1) - A).
     D <= 0 is impossible (left side D zw <= 0 < A X z + A Y w - A + c(X-1)(Y-1)).
     R > 0: both factors > 0 (each <= R) or both < 0  ->  z <= (R + A Y)/D.
     R < 0: opposite signs  ->  z < A Y / D  or  w < A X / D.
     R = 0: ZERO_RESULTANT (logged; z = AY/D or w = AX/D tested).
     Every bounded power is tested and the other coordinate is found by exact division.
 No direction is left unbounded; a loop cap (AMAX iterations) would be logged as GAP.
   python3 ae_two.py units | selftest | control | run OUT
"""
import sys, os, time, random
from math import gcd
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ae'))
from ae_search import sig, nextp, isprime
BASEFAC = [(317, 4), (631, 1)]            # AE-P6 shape: Q = 317^4 * 631 * X^a Y^b s_1..s_4
NS = 4
BAD = 3 * 5 * 7 * 157 * 317 * 631          # gcd(sigma(Q), 105) | 157 and gcd(sigma(Q), Q) | 157
H0 = 1; S0 = 1
for _p, _e in BASEFAC: H0 *= _p**_e; S0 *= (_p**(_e + 1) - 1) // (_p - 1)
AMAX = 5000
def okS(s): return s % 3 == 1 and gcd(s + 1, BAD) == 1
def newstats():
    return dict(prefixes=0, X=0, Xskip=0, a_steps=0, pairs=0, pair_powers=0, idY=0, R0=0, GAP=0, Umax=0, amax=0, OPEN5=0, OPEN_DEEP=0)
def powers_upto(p, lim):
    z, e = p * p, 2
    while z <= lim: yield z, e; z *= p; e += 1
def logp(n, p):
    e = 0
    while n % p == 0: n //= p; e += 1
    return e if n == 1 else None
def pair_solve(A, B, c, X, Y, stats, log, tag):
    """all (a, b), a, b >= 2 with A sigma(X^a) sigma(Y^b) = B X^a Y^b + c."""
    out = set()
    D = A * X * Y - B * (X - 1) * (Y - 1)
    if D <= 0: return out
    stats['pairs'] += 1
    K0 = -A + c * (X - 1) * (Y - 1)
    R = A * A * X * Y + D * (c * (X - 1) * (Y - 1) - A)
    def from_z(z, a):
        den = D * z - A * Y
        if den == 0: return
        num = A * X * z + K0
        if num % den == 0:
            w = num // den
            if w > 1:
                b = logp(w, Y)
                if b is not None and b >= 2: out.add((a, b))
    def from_w(w, b):
        den = D * w - A * X
        if den == 0: return
        num = A * Y * w + K0
        if num % den == 0:
            z = num // den
            if z > 1:
                a = logp(z, X)
                if a is not None and a >= 2: out.add((a, b))
    if R > 0:
        for z, a in powers_upto(X, (R + A * Y) // D): stats['pair_powers'] += 1; from_z(z, a)
    elif R < 0:
        for z, a in powers_upto(X, (A * Y - 1) // D): stats['pair_powers'] += 1; from_z(z, a)
        for w, b in powers_upto(Y, (A * X - 1) // D): stats['pair_powers'] += 1; from_w(w, b)
    else:
        stats['R0'] += 1; log(f"ZERO_RESULTANT {tag} X={X} Y={Y}")
        if (A * Y) % D == 0:
            a = logp(A * Y // D, X)
            if a and a >= 2: log(f"ZERO_RESULTANT_FAMILY {tag} X={X}^{a} Y any power")
        if (A * X) % D == 0:
            b = logp(A * X // D, Y)
            if b and b >= 2: log(f"ZERO_RESULTANT_FAMILY {tag} Y={Y}^{b} X any power")
    for a, b in out:     # exact re-check
        assert A * sig(X, a) * sig(Y, b) == B * X**a * Y**b + c
    return out
def terminal(hs, A, B, c, stats, hits, log, alpha, beta, only_X=None):
    used = set(hs) | {p for p, _ in BASEFAC}; tag = f"prefix={hs}"
    X = 947 if only_X is None else only_X
    while A * X * X > B * (X - 1)**2:
        if only_X is not None and X != only_X: break
        stats['X'] += 1
        if X in used: X = nextp(X); continue
        num, den = B * (X - 1), B * (X - 1) - A * X      # Yinf = num/den when den > 0 (L < 1)
        Ystar = (num - 1) // den if den > 0 else None
        if Ystar is not None and Ystar <= X: stats['Xskip'] += 1; X = nextp(X); continue
        Ys = set(); a = 2; z = X * X; s = X * X + X + 1; steps = 0
        while True:
            Ap, Bp = A * s, B * z; dp = Bp - Ap
            if dp <= 0: break
            Ya = Bp // dp; Ys.add(Ya); steps += 1
            if Ystar is not None and Ya == Ystar: break
            if steps > AMAX: stats['GAP'] += 1; log(f"GAP a-loop {tag} X={X}"); break
            z *= X; s = s * X + 1; a += 1
        stats['a_steps'] += steps; stats['amax'] = max(stats['amax'], steps)
        if Ystar is not None: Ys.add(Ystar)
        for Y in sorted(Ys):
            if Y <= X or Y in used: continue
            stats['idY'] += 1
            if not isprime(Y): continue
            for a, b in pair_solve(A, B, c, X, Y, stats, log, tag):
                fac = sorted(BASEFAC + [(x, 1) for x in hs] + [(X, a), (Y, b)])
                Q = 1; S = 1
                for p, e in fac: Q *= p**e; S *= sig(p, e)
                L, Rr = alpha * S, beta * Q + c
                hits.append(tuple(fac))
                log(f"VERIFIED_HIT factorization={fac} Q={Q} sigma(Q)={S} lhs={L} rhs={Rr} equal={L == Rr}")
        X = nextp(X)
    stats['Umax'] = max(stats['Umax'], X)
def tree(alpha, beta, c, stats, hits, log, h1=None, h2=None, fixed=None):
    def rec(hs, H, Sg):
        i = len(hs); A, B = alpha * Sg, beta * H
        if A >= B: return
        if i == NS:
            stats['prefixes'] += 1; terminal(hs, A, B, c, stats, hits, log, alpha, beta); return
        m = NS - i; s = nextp(hs[-1] if hs else 942)
        lim = fixed[i] if fixed is not None and i < len(fixed) else (h1 if i == 0 else h2 if i == 1 else None)
        if 947 * 947 * A >= 946 * 946 * B:
            # next-singleton bound fails: s_{i+1} is not bounded by the prefix inequality.
            if i < NS - 1:
                stats['OPEN_DEEP'] += 1; log(f"OPEN_DEEP prefix={hs} (two or more free singletons)"); return
            # i = NS - 1: the smallest of {s6, X, Y} satisfies A (u/(u-1))^3 > B -> u <= U1.  Cover s6 <= U1 exactly;
            # s6 > U1 forces X <= U1 < s6 (three-block class), logged as OPEN.
            U1 = s
            while A * U1**3 > B * (U1 - 1)**3: U1 += 1
            U1 -= 1
            stats['OPEN5'] += 1; log(f"OPEN5 prefix={hs} covered s6<={U1}; open: s6>{U1} with X<={U1}<s6")
            while s <= U1:
                if (lim is None or s == lim) and okS(s): rec(hs + [s], H * s, Sg * (s + 1))
                s = nextp(s)
            return
        while 947 * 947 * A * (s + 1)**m > 946 * 946 * B * s**m:
            if (lim is None or s == lim) and okS(s): rec(hs + [s], H * s, Sg * (s + 1))
            if lim is not None and s >= lim: return
            s = nextp(s)
    rec([], H0, S0)
def units():
    out = []; A, B = 104 * S0, 105 * H0; s = 947
    while 947**2 * A * (s + 1)**NS > 946**2 * B * s**NS:
        if okS(s):
            A1, B1 = A * (s + 1), B * s; t = nextp(s)
            while 947**2 * A1 * (t + 1)**(NS - 1) > 946**2 * B1 * t**(NS - 1):
                if okS(t): out.append((s, t))
                t = nextp(t)
        s = nextp(s)
    return out
def selftest(n=3000):
    """pair_solve recovers random planted (a, b) for random A < B and small primes; c computed."""
    random.seed(470); P = [p for p in range(3, 200) if isprime(p)]; ok = 0
    while ok < n:
        X, Y = sorted(random.sample(P, 2)); a, b = random.randint(2, 6), random.randint(2, 6)
        A = random.randint(10**6, 10**9); B = A + random.randint(1, A // 3)
        c = A * sig(X, a) * sig(Y, b) - B * X**a * Y**b
        if c <= 0: continue
        st = newstats(); sols = pair_solve(A, B, c, X, Y, st, lambda m: None, 'self')
        assert (a, b) in sols, (A, B, c, X, Y, a, b); ok += 1
    print(f"selftest: pair_solve recovered {ok}/{n} random planted (a,b)"); return ok
def control():
    from sympy import mod_inverse
    n = 0
    def nx(x, ok=okS):
        x = nextp(x)
        while not ok(x): x = nextp(x)
        return x
    base = [nx(942)]
    while len(base) < NS: base.append(nx(base[-1]))
    anyp = lambda x: x not in base
    plans = [(nx(942, anyp), 2, nx(base[3], anyp), 2),          # X < s1, X < Y inside prefix range
             (nx(base[2], anyp), 3, nx(base[-1] * 2, anyp), 5),  # X inside, Y > s6
             (nx(base[-1] * 2, anyp), 2, nx(base[-1] * 5, anyp), 4),  # both > s6
             (nx(base[-1] * 3, anyp), 4, nx(base[-1] * 4, anyp), 2),
             (nx(990, anyp), 7, nx(base[-1] * 3, anyp), 3)]
    for X, a, Y, b in plans:
        fac = BASEFAC + [(s, 1) for s in base] + [(X, a), (Y, b)]
        Q = 1; S = 1
        for p, e in fac: Q *= p**e; S *= sig(p, e)
        if gcd(S, Q) != 1: print("skip (gcd)", X, a, Y, b); continue
        al = mod_inverse(S, Q); be = (al * S - 1) // Q
        for head in (NS, NS - 1):
            st = newstats(); hits = []
            tree(al, be, 1, st, hits, lambda m: None, fixed=base[:head])
            ok = tuple(sorted(fac)) in hits
            print(f"control X^a={X}^{a} Y^b={Y}^{b} head={head} found={ok} {st}", flush=True); assert ok; n += 1
    X, a, Y, b = plans[1]
    fac = BASEFAC + [(s, 1) for s in base] + [(X, a), (Y, b)]
    Q = 1; S = 1
    for p, e in fac: Q *= p**e; S *= sig(p, e)
    al = mod_inverse(S, Q); be = (al * S - 1) // Q; st = newstats(); hits = []
    tree(al, be, 2, st, hits, lambda m: None, fixed=base)
    assert not hits; print("negative control: planted case with c=2 -> no hit"); n += 1
    print("controls passed:", n); print("CONTROL OK")
def work(u):
    st = newstats(); hits = []; lines = []; t = time.time()
    tree(104, 105, 157, st, hits, lines.append, h1=u[0], h2=u[1])
    return u, st, hits, lines, time.time() - t
if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'units': print(len(units()))
    elif cmd == 'selftest': selftest()
    elif cmd == 'control': control()
    elif cmd == 'one':
        u = (int(sys.argv[2]), int(sys.argv[3])); r = work(u); print(r[1], r[3], f"{r[4]:.1f}s", r[2])
    elif cmd == 'run':
        from multiprocessing import Pool
        OUT = sys.argv[2]; us = units(); done = set()
        if os.path.exists(OUT):
            for l in open(OUT):
                if l.startswith('UNIT_DONE'): a = l.split()[1].split(','); done.add((int(a[0]), int(a[1])))
        todo = [u for u in us if u not in done]
        print(f"units={len(us)} done={len(done)} todo={len(todo)}", flush=True)
        with Pool(4) as pool, open(OUT, 'a') as f:
            for u, st, hits, lines, secs in pool.imap_unordered(work, todo, chunksize=1):
                for l in lines: f.write(l + "\n")
                f.write(f"UNIT_DONE {u[0]},{u[1]} secs={secs:.1f} stats={st} hits={len(hits)}\n"); f.flush()
                if hits: print("HIT", u, flush=True)
        print("ALL DONE", flush=True)
