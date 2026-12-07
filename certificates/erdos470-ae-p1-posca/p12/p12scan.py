"""AE-P12 exact reductions and bounded scans for e=4 + singleton at shift -157.
   x(r)=d r^4 - A(1+r+r^2+r^3) = (dr-B)U + d,  U=(r+1)(r^2+1);  W(r)=K+Tr = AB + 157(dr-B);  j = W/x.
   Physical completion <=> x | W with r prime, s+1 = (jU + B - 157)/d, s prime, outputs ok."""
import sys, time
from math import gcd
import gmpy2
from gmpy2 import mpz
from params import cases, derived
def setup(name, Kover=None):
    D = derived(*cases[name]); D = {k: mpz(v) for k, v in D.items()}
    if Kover is not None: D['K'] = mpz(Kover)
    return D
def X(D, r): return D['d']*r**4 - D['A']*(1 + r + r*r + r**3)
def Wf(D, r): return D['K'] + D['T']*r
def last_true(pred, lo, hi):           # pred monotone True..False on [lo,hi]; largest r with pred True
    assert pred(lo)
    while pred(hi): hi *= 2
    while lo + 1 < hi:
        mid = (lo + hi)//2
        if pred(mid): lo = mid
        else: hi = mid
    return lo
def identities(D, trials=500):
    import random
    A, B, d, K, T = D['A'], D['B'], D['d'], D['K'], D['T']
    for _ in range(trials):
        r = mpz(random.randint(int(D['y']), int(D['y'])*50)); U = (r+1)*(r*r+1)
        assert X(D, r) == (d*r - B)*U + d
        assert Wf(D, r) == A*B + 157*(d*r - B)        # only for the true K
    # j*U = d(s+1) - B + 157 follows from x(s+1)=B r^4-157 and jx=W:
    print("   identities x=(dr-B)U+d and W=AB+157(dr-B) verified")
def mscan(D, N):
    """all integers r in [y, y+N): x | W ?"""
    y = D['y']; K, T, d, A = D['K'], D['T'], D['d'], D['A']; hits = []
    for r in range(int(y), int(y) + N):
        r = mpz(r); x = d*r**4 - A*(1 + r + r*r + r**3)
        if (K + T*r) % x == 0: hits.append(int(r))
    return hits
def jscan(D, J0, Rtrue):
    """for j=1..J0 the unique r>=y with j x(r) = W(r) (f_j increasing); integer roots only."""
    y = D['y']; K, T, d, A = D['K'], D['T'], D['d'], D['A']; hits = []; r = mpz(Rtrue)
    f = lambda j, r: j*(d*r**4 - A*(1 + r + r*r + r**3)) - (K + T*r)
    fp = lambda j, r: j*(4*d*r**3 - A*(1 + 2*r + 3*r*r)) - T
    for j in range(1, J0 + 1):
        # Newton from the previous root (roots decrease in j); then bracket exactly
        for _ in range(60):
            v = f(j, r)
            if v == 0: break
            step = v // fp(j, r)
            if step == 0: break
            r -= step
            if r < y: r = mpz(y)
        while f(j, r) > 0 and r > y: r -= 1
        while f(j, r + 1) <= 0: r += 1
        if r >= y and f(j, r) == 0: hits.append((j, int(r)))
    return hits, int(r)
if __name__ == '__main__':
    N, J0 = int(sys.argv[1]), int(sys.argv[2])
    for name in cases:
        D = setup(name); t = time.time()
        print(f"[{name}]"); identities(D)
        Rtrue = last_true(lambda r: X(D, r) <= Wf(D, r), D['y'], D['y'] + 1)
        Rterra = derived(*cases[name])['R']
        print(f"   exact upper end R_true = max{{r: x(r) <= W(r)}} = {Rtrue}  (Terra R = {Rterra}; ratio {Rterra/Rtrue:.3e})")
        print(f"   r range [y, R_true] has {Rtrue - int(D['y']) + 1} integers; x window [x(y), W(R_true)] = [{len(str(X(D, D['y'])))}, {len(str(Wf(D, mpz(Rtrue))))}] digits")
        jy = Wf(D, D['y']) // X(D, D['y'])
        print(f"   j(y) = floor(W/x) at r=y: {jy}")
        # coverage boundary of the j-scan: rJ = min r with W(r) < (J0+1) x(r)
        rJ = last_true(lambda r: Wf(D, r) >= (J0 + 1)*X(D, r), D['y'], D['y'] + 1) + 1
        h1 = mscan(D, N); t1 = time.time() - t
        h2, rend = jscan(D, J0, Rtrue); t2 = time.time() - t - t1
        print(f"   m-scan: every integer r in [y, y+{N}) : x|W hits = {h1}   ({t1:.1f}s)")
        print(f"   j-scan: j=1..{J0}, covers every r in [{rJ}, {Rtrue}] : integer roots = {h2}   ({t2:.1f}s; last root {rend})")
        print(f"   UNCOVERED r interval: [{int(D['y']) + N}, {rJ - 1}]  ({rJ - 1 - int(D['y']) - N + 1} integers)")
    # planted controls: K' = j0*x(r0) - T r0 so that x(r0) | K' + T r0 with quotient j0
    for name in cases:
        D0 = setup(name); y = D0['y']
        for r0, j0 in ((y + 17, None), (None, 1234)):
            if r0 is None:
                # choose r0 so that quotient ~1234 lands in j-scan: use r near the j=1234 root of the true problem
                Rtrue = last_true(lambda r: X(D0, r) <= Wf(D0, r), y, y + 1)
                _, r0 = jscan(D0, j0, Rtrue); r0 = mpz(r0) + 3
            if j0 is None: j0 = Wf(D0, r0) // X(D0, r0)
            Kp = j0*X(D0, r0) - D0['T']*r0; Dp = setup(name, Kp)
            if r0 - y < 100:
                ok = int(r0) in mscan(Dp, 100)
            else:
                Rt = last_true(lambda r: X(Dp, r) <= Wf(Dp, r), y, y + 1); hh, _ = jscan(Dp, j0 + 2, Rt); ok = (j0, int(r0)) in hh
            print(f"   planted control {name} r0=y+{int(r0 - y)} j0={j0}: found={ok}"); assert ok
    print("P12 SCAN OK")
