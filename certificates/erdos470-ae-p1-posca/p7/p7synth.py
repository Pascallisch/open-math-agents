import sys, os, random
sys.path.insert(0, os.path.abspath('../ae5')); sys.path.insert(0, os.path.abspath('../ae'))
sys.argv = ['x', '../ae5', '0']
import p7check
from p7check import loop_steps, closed
from ae_search import sig
random.seed(7); P = [p for p in range(3, 400) if all(p % q for q in range(2, int(p**.5) + 1))]
n = dict(tot=0, Eneg=0, Epos=0, maxpos=0, maxneg=0, E0=0)
while n['tot'] < 200000:
    X = random.choice(P); A = random.randint(10**3, 10**30); B = A + random.randint(1, max(1, A // random.choice([3, 10**3, 10**6, 10**9])))
    if B % X == 0 or B * (X - 1) == A * X: continue
    if B * (X - 1) <= A * X and A * sig(X, 2) >= B * X * X: continue     # no admissible a: loop returns 0 both ways
    l, c = loop_steps(A, B, X), closed(A, B, X)
    assert l == c, (A, B, X, l, c)
    n['tot'] += 1
    if c is None: continue
    if B * (X - 1) > A * X: n['Epos'] += 1; n['maxpos'] = max(n['maxpos'], c)
    else: n['Eneg'] += 1; n['maxneg'] = max(n['maxneg'], c)
# exceptional E = 0 (needs X | B): d_a = A/(X-1) constant, B_a/d_a unbounded; the bound Y_a + 1 <= d_a + c caps a
c = 157; ok = 0
for X in P[:40]:
    for t in range(1, 30):
        A = (X - 1) * t * X; B = A * X // (X - 1)          # A X = B (X-1)
        assert B * (X - 1) == A * X and B % X == 0
        dconst = A // (X - 1); amax = 0; a = 2
        while True:
            z = X**a; dp = B * z - A * sig(X, a); assert dp == dconst
            Ya = (B * z) // dp
            if Ya + 1 > dp + c: break
            amax = a; a += 1
        # closed bound: B X^a (X-1)/A < d + c  =>  X^a < A (A/(X-1) + c) / (B (X-1))
        lim = A * (dconst + c) // (B * (X - 1)) + 1
        assert all(X**aa < lim for aa in range(2, amax + 1)); ok += 1
n['E0_cases_bounded'] = ok
print(n)
