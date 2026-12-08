"""Exact P28 reduction for the specified H_b, with small complete boundary intervals."""
from contextlib import redirect_stdout
from fractions import Fraction
from io import StringIO
from math import gcd
from pathlib import Path
from runpy import run_path
from sympy import integer_nthroot

with redirect_stdout(StringIO()):
    inputs = run_path(str(Path(__file__).with_name("p28-mixed-uniform-bounds.py")))
V, S, x = (inputs[k] for k in ("V", "S", "x"))
SMALL_INTERVAL = 1_000_000


def implied_prime(h, s, r):
    f = (2*h - s)*r - s
    assert f > 6
    return s*(r + 1)//f + 1


def height_test(h, s, p, a, r):
    geometric = (p**(a+1)-1)//(p-1)
    return 2*h*p**a*r - s*geometric*(r+1) == 6


def boundary_check(h, s, a, floor_t, upper, fixed):
    width = max(0, upper - floor_t)
    if width > SMALL_INTERVAL:
        return None
    hits = []
    for value in range(floor_t+1, upper+1):
        if value % 2 == 0 or value % 3 == 0:
            continue
        if fixed == 'r':
            if value % 3 != 1:  # P28 physical mod-nine lemma
                continue
            p, r = implied_prime(h, s, value), value
        else:
            p = value
            z = (p**(a+1)-1)//(p-1)
            denominator = 2*h*p**a - s*z
            if denominator <= 0:
                continue
            r, rem = divmod(s*z+6, denominator)
            if rem:
                continue
        if p > 1 and r > 1 and height_test(h, s, p, a, r):
            hits.append((p,r))  # composites too: any exact equality needs review
    assert not hits, (h,a,fixed,hits)
    return width


assert implied_prime(5,6,7) == 3 and height_test(5,6,3,2,7)
closed, left = [], []
for b,a in sorted(inputs['pairs']):
    h = V*x**b
    s = S*((x**(b+1)-1)//(x-1))
    d = 2*h - s
    t = Fraction(2*h,d)
    floor_t, small = int(t), int(2*t)
    assert d>6 and gcd(2*h,s)==6
    modulus = s//6
    m0 = pow(h//3,-1,modulus)
    assert m0>0 and (2*h*m0-6)%s==0

    def opposite_bound(lower):
        assert lower > t
        return int(t + t*t/(lower-t))

    common_cap = opposite_bound(floor_t+1)
    assert s>6*common_cap
    # If p <= floor(2T), then lower bounds on r follow from p^a*r >= m0
    # and p^a < s(r+1). The hyperbola turns these into an upper bound on p.
    r_lower = max(floor_t+1, (m0+small**a-1)//small**a, (floor_t+1)**a//s)
    p_upper = min(small, opposite_bound(r_lower),
                  int(integer_nthroot(s*(common_cap+1)-1,a)[0]))
    # If p > floor(2T), then r <= floor(2T). p^a*r >= m0 gives p_lower.
    p_lower = max(small+1, 1+int(integer_nthroot((m0-1)//small,a)[0]))
    r_upper = min(small, opposite_bound(p_lower))
    if p_lower**a >= s*(small+1):
        r_upper = floor_t

    p_check = boundary_check(h,s,a,floor_t,p_upper,'p')
    r_check = boundary_check(h,s,a,floor_t,r_upper,'r')
    if p_check is not None and r_check is not None:
        closed.append((b,a))
    else:
        left.append((b,a))
    print(b,a,*[max(0,hi-floor_t) for hi in (p_upper,r_upper)],
          'closed' if (b,a) in closed else 'open')
print('closed',len(closed),closed)
print('remaining',len(left),left)
assert len(left)+len(closed)==33 and all(a!=2 for b,a in left)
