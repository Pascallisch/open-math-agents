# AE-C2 compatible controls for the residual system at N1 = 17:
#   G = x + y - 1 divides 17 x y - K2,  c = (17xy - K2)/G > 0,  c = 0 (mod 2600351),  c = 17 (mod 2612925).
# We keep one coordinate a true prime power and let the other be any positive integer, via divisors d of
# W = 17 x(x-1) + K2 (then y = d - x + 1, and G = d).  Each control satisfies every congruence and the exact
# divisibility, and fails only the power condition on the free coordinate (and, as printed, sigma(T)).
from sympy import factorint, divisors, divisor_sigma
K2 = 200027 * 3906945
def controls(x, label, limit=3):
    W = 17 * x * (x - 1) + K2
    found = 0
    for d in divisors(W, generator=True):
        y = d - x + 1
        if y <= 1: continue
        c = (17 * x * y - K2)
        if c % d: continue
        c //= d
        if c <= 0 or c % 2600351 or (c - 17) % 2612925: continue
        T = (c - 17) // 2612925
        if T <= 1: continue
        found += 1
        sT = int(divisor_sigma(T)) if T < 10**30 else None
        print(label, 'free coordinate =', y, 'factor', factorint(y) if y < 10**40 else '?',
              '| c =', c, '| T =', T, '| sigma(T) == c/2600351:', (sT == c // 2600351) if sT else 'not factored')
        if found >= limit: break
    print(label, 'controls found:', found)
for e in (4, 6):
    controls(317**(e + 1), 'x = 317^%d:' % (e + 1))

# Both coordinates free: choose c with c = 0 (mod 2600351), c = 17 (mod 2612925); then the residual system is
# equivalent to (17x - c)(17y - c) = c^2 - 17c + 17 K2 with 17x - c, 17y - c > 0.  Enumerate divisor pairs.
from sympy.ntheory.modular import crt
c0 = int(crt([2600351, 2612925], [0, 17])[0]); step = 2600351 * 2612925
shown = 0
for t in range(0, 40):
    c = c0 + t * step
    R = c * c - 17 * c + 17 * K2
    for m1 in divisors(R, generator=True):
        m2 = R // m1
        if m1 > m2: continue
        if (m1 + c) % 17 or (m2 + c) % 17: continue
        x = (m1 + c) // 17; y = (m2 + c) // 17
        G = x + y - 1
        assert (17 * x * y - K2) % G == 0 and (17 * x * y - K2) // G == c
        T = (c - 17) // 2612925
        print('both free: c =', c, 'x =', x, factorint(x), 'y =', y, factorint(y), '| T =', T, factorint(T),
              '| sigma(T) == c/2600351:', int(divisor_sigma(T)) == c // 2600351)
        shown += 1
        if shown >= 3: break
    if shown >= 3: break
print('both-free controls shown:', shown)
