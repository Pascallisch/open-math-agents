"""Complete finite part of the proof, using exact subset sums and rational comparisons."""
from fractions import Fraction
from math import isqrt


def prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))


digits = {0}
for coin in (1, 3, 5, 9, 15, 25, 45, 75, 225):
    digits = digits | {x + coin for x in digits}
assert len(digits) == 326
bases = [r for r in range(7, 152) if prime(r)] + [163, 173, 179]
assert len(bases) == 36
worst = Fraction(0)
for r in bases:
    U = 100*r
    pool = {a+r*b for a in digits for b in digits}
    bank = sorted(x for x in pool if x <= U)
    g = 1 + max(x for x in range(U+1) if x not in pool)
    m = max(min(x for x in digits if x % r == j) for j in range(r))
    gap = max(b-a for a, b in zip(bank, bank[1:]))
    B = 157**2
    assert bank[0] == 0 and bank[-1] == U and len(bank) >= 2
    assert gap == 2 and U-g+1 >= gap*157
    assert U*B-g+1 >= g*r*r
    ratio = max(Fraction(g, B*r), Fraction(r*g+m, B*r*r))
    assert ratio * Fraction(25,24) * Fraction(450,403) < Fraction(1,300)
    worst = max(worst, ratio * Fraction(25,24) * Fraction(450,403))
    print(r,g,m,gap)
print('checked',len(bases),'maximum normalized lower-bound envelope',worst)
