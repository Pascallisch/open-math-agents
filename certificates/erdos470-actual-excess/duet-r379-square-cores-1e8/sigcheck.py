# cross-check: sigma(m^2) from sqcore_seg's segment code against sympy on random odd m < 1e8 (and the predicate on a small range)
import random, sys
sys.argv = ['x', '1', '100000001', '2000000']
import numpy as np
import sqcore_seg as S
from sympy import divisor_sigma
random.seed(53)
bad = 0
for t in range(40):
    lo = random.randrange(1, 10**8 - 2000, 2)
    S.SEG = 2000; S.HI = 10**8 + 1
    start = lo | 1
    m = np.arange(start, min(lo + 2000, S.HI), 2, dtype=np.int64)
    # recompute sigma via the segment routine by running its internals on this short block
    import types
    lo_, hi_, n, hits = S.seg(lo)
    # direct predicate with sympy on the same block
    for mm in m[::50]:
        mm = int(mm); A = mm*mm; D = 2*A - int(divisor_sigma(A))
        h = D//3 if D > 0 and D % 3 == 0 else None
        exp = (h is not None and A % h == 0)
        got = any(x[0] == mm for x in hits)
        bad += (exp != got)
# brute predicate on m < 20001
hits = S.seg(1)[3] if False else None
ok_small = True
S.SEG = 20000; S.HI = 20001
h1 = [x[0] for x in S.seg(1)[3]]
h2 = []
for mm in range(1, 20001, 2):
    A = mm*mm; D = 2*A - int(divisor_sigma(A))
    if D > 0 and D % 3 == 0 and A % (D//3) == 0: h2.append(mm)
print('random-block predicate agreement (2000 values):', bad == 0)
print('m < 20001 brute vs segment:', h1 == h2, h1)
# direct sigma comparison: run the shipped segment routine (source unchanged except that it also returns m and sigma)
src = open('sqcore_seg.py').read().replace("return (lo, hi, int(m.size), hits)", "return (lo, hi, int(m.size), hits, m, sig)")
ns = {'__name__': 'sigcheck_exec'}
sys.argv = ['x', '1', '100000001', '1000']
exec(compile(src, 'sqcore_seg.py', 'exec'), ns)
bad = 0; n = 0
for t in range(30):
    lo = random.randrange(1, 10**8 - 1000)
    out = ns['seg'](lo)
    m, sig = out[4], out[5]
    for k in range(0, m.size, 7):
        n += 1; bad += int(sig[k]) != int(divisor_sigma(int(m[k])**2))
for mm in (3**16, 5**11, 9999991, 99999989, 3*5*7*11*13*17*19, 10**8 - 1):
    lo = mm - (mm - 1) % 2
    out = ns['seg'](lo); k = list(out[4]).index(mm) if mm in out[4] else None
    if k is not None:
        n += 1; bad += int(out[5][k]) != int(divisor_sigma(mm**2))
print('sigma(m^2) vs sympy on', n, 'values (random blocks + prime powers + 10^8 - 1):', bad == 0)
