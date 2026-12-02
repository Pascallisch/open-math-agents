"""Certify scalar inequalities for the wide-gap outer branch of the squarefree ten-factor search."""

from itertools import combinations
from math import isqrt, prod

if not __debug__:
    raise RuntimeError("Enable assertions")

factors = (3, 5, 7, 11, 547, 1291)
m = prod(factors)
s = prod(p + 1 for p in factors)
T = s - m
L = m + 3
delta = 2 * L - 1
cap = T - 5


def prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))


def cannot_be_abundant(lower):
    return s * prod(x + 1 for x in lower) <= 2 * m * prod(lower)


assert m == 815634435 and 2 * m - s == 6 and m % 36 == 3
assert cap == m - 11
near = [p for p in range(cap + 1, m + 27) if prime(p)]
assert near == [m - 4, m + 26]
x_min, y_min = near
x_max = (4 * m) // 3
y_max = (3 * m) // 2
z_max = 2 * m - 55
assert cannot_be_abundant([x_max + 1] * 4)
assert cannot_be_abundant([x_min] + [y_max + 1] * 3)
assert cannot_be_abundant([x_min, y_min, z_max + 1, z_max + 1])
assert cannot_be_abundant([x_min, y_min, y_min, m*m])

# Certify the core interval and ordering gap using only small bitsets.
ds = sorted(prod(c) for k in range(len(factors)) for c in combinations(factors, k))
assert sum(ds) == T
total, gap, bits = 0, 0, 1
for d in ds:
    gap = max(gap, d - total)
    if total < 1000:
        bits |= bits << d
        if total + d >= 1000:
            assert all((bits >> e) & 1 for e in range(3, total + d - 2))
    else:
        assert d <= total - 5
    total += d
assert gap == 2 and len(ds) == 63

# The two interior weights a=min(m,x), b=max(m,x) satisfy a<=b<=z<a+b.
assert z_max < m + x_min
assert max(x_max - m, m - x_min) <= T - 5
assert z_max - m <= T - 5
# If z-x>=11, the remaining internal offset gap a+b-z=m+x-z<=T-5.
assert m - 11 == T - 5
assert (m - 9) % 36 == 30
assert not any((e % 36 in (6, 30)) for e in range(m - 8, L))

# All divisor layers are appended under a fixed margin L.
assert x_min > 11
# x>=m-4>T and 2*y>T. The maximum of 2xy-T(x+2y) is at the upper corner.
assert x_min > T and 2*y_min > T
assert 2*x_max*y_max + 11 <= T*(x_max + 2*y_max)
# Once the x layer is completed its extra total T*x suffices for the other two.
assert T*x_min - 2*z_max >= 10*m
# After the xy layer its contribution alone can absorb any xz or yz layer gap.
assert T*x_min >= 2*z_max
# From abundance, the top three reciprocals sum to more than 9/(4m).
assert 9*T >= 8*m
# The final prime w is <m². The complete temporary list retains gap <=6.
V_min = m + T*(1+x_min)*(1+y_min)**2
assert 6*m*m <= V_min-delta
assert T*(1+y_min) >= s+1
assert (1+x_min)*(1+y_min)**2 >= L
print("m, core gap, near primes, x/y/z upper bounds, final prime upper bound")
print(m,gap,near,x_max,y_max,z_max,m*m-1)
