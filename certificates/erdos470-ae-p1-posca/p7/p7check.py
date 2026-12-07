"""AE-P7 check: closed-form stabilisation index vs the actual a-loop of ae_two.terminal.
For prefix (A, B), prime X (X not dividing B), E = B(X-1) - A X:
  E < 0: loop steps = #{a >= 2 : X^a (-E) < A}                       (d_a > 0 iff X^a(-E) < A)
  E > 0: Ystar = floor((B(X-1)-1)/E), rho = B(X-1) - Ystar E in [1, E];
         Y_a = Ystar iff X^a rho >= Ystar A; loop steps = a0 - 1, a0 = max(2, least a with X^a rho >= Ystar A)
         (loop skipped when Ystar <= X)
  E = 0: impossible for X not dividing B.
usage: p7check.py <dir with ae_two.py> <max prefixes>"""
import sys, os, time
sys.path.insert(0, os.path.abspath(sys.argv[1])); sys.path.insert(0, os.path.abspath(os.path.join(sys.argv[1], '..', 'ae')))
import ae_two as T
from ae_search import sig, nextp
NMAX = int(sys.argv[2])
def loop_steps(A, B, X):          # verbatim logic of ae_two.terminal's a-loop
    num, den = B * (X - 1), B * (X - 1) - A * X
    Ystar = (num - 1) // den if den > 0 else None
    if Ystar is not None and Ystar <= X: return None
    a = 2; z = X * X; s = X * X + X + 1; steps = 0
    while True:
        dp = B * z - A * s
        if dp <= 0: break
        Ya = (B * z) // dp; steps += 1
        if Ystar is not None and Ya == Ystar: break
        z *= X; s = s * X + 1; a += 1
    return steps
def closed(A, B, X):
    E = B * (X - 1) - A * X
    assert E != 0
    if E < 0:
        n = 0; z = X * X
        while z * (-E) < A: n += 1; z *= X
        return n
    Ystar = (B * (X - 1) - 1) // E
    if Ystar <= X: return None
    rho = B * (X - 1) - Ystar * E
    assert 1 <= rho <= E
    a = 2; z = X * X
    while z * rho < Ystar * A: a += 1; z *= X
    return a - 1
stats = dict(prefixes=0, X=0, agree=0, Eneg=0, Epos=0, maxsteps=0, maxpos=0, maxneg=0, E0=0)
argmax = None
def check(hs, A, B):
    global argmax
    stats['prefixes'] += 1; used = set(hs) | {p for p, _ in getattr(T, 'BASEFAC', [(317, 4)])}
    X = 947
    while A * X * X > B * (X - 1)**2:
        if X not in used:
            if B * (X - 1) == A * X: stats['E0'] += 1
            l, c = loop_steps(A, B, X), closed(A, B, X)
            assert l == c, (hs, X, l, c)
            stats['X'] += 1; stats['agree'] += 1
            if c is not None:
                if B * (X - 1) > A * X: stats['Epos'] += 1; stats['maxpos'] = max(stats['maxpos'], c)
                else: stats['Eneg'] += 1; stats['maxneg'] = max(stats['maxneg'], c)
                if c > stats['maxsteps']: stats['maxsteps'] = c; argmax = (hs, X)
        X = nextp(X)
NS = getattr(T, 'NS', 6); H0 = getattr(T, 'H0', 317**4); S0 = getattr(T, 'S0', sig(317, 4))
class Done(Exception): pass
def rec(hs, A, B):
    if A >= B: return
    if len(hs) == NS:
        check(hs, A, B)
        if stats['prefixes'] >= NMAX: raise Done
        return
    i = len(hs)
    if 947 * 947 * A >= 946 * 946 * B: return
    m = NS - i; s = nextp(hs[-1] if hs else 942)
    while 947 * 947 * A * (s + 1)**m > 946 * 946 * B * s**m:
        if T.okS(s): rec(hs + [s], A * (s + 1), B * s)
        s = nextp(s)
if __name__ != "__main__": NMAX = 0
t = time.time()
if __name__ == '__main__':
  try: rec([], 104 * S0, 105 * H0)
  except Done: pass
  print(sys.argv[1], stats, 'argmax', argmax, f"{time.time()-t:.1f}s")
