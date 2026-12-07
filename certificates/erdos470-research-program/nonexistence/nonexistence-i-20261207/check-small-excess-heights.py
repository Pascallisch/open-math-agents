from itertools import combinations, product
from math import gcd, prod
from fractions import Fraction

from sympy import Rational, Symbol, binomial, expand, simplify

r = Symbol("r", integer=True, positive=True)
variance_coefficient = (-1 / r - Rational(1, 2)
                        + (r + 1) * (r + 2) / (2 * r))
assert simplify(variance_coefficient - (r + 2) / 2) == 0
print("all-equal balancing coefficient", simplify(variance_coefficient))

def grow_profiles(prefix, rank):
    if len(prefix) == rank:
        yield tuple(prefix)
        return
    low = prefix[-1] if prefix else 1
    high = sum(prefix) + rank - len(prefix) - 1
    for height in range(low, high + 1):
        yield from grow_profiles(prefix + [height], rank)

profiles = list(grow_profiles([], 3))
assert len(profiles) == 10 and max(map(sum, profiles)) == 10
print("rank-three height profiles", profiles)

checked = 0
coprime = 0
for primes in ((13, 17, 19), (37, 41, 43), (107, 109, 127)):
    for heights in product(range(1, 6), repeat=3):
        S = (sum(primes) // 9) + 1
        blocks = [sum(p**j for j in range(v+1)) for p,v in zip(primes, heights)]
        T = prod(p**v for p,v in zip(primes, heights))
        e = S*prod(blocks) - (S+1)*T
        factors_ok = all(blocks[i] % primes[j] != 0 for i,j in product(range(3), repeat=2) if i != j)
        assert (gcd(T,e) == 1) == (gcd(S,T) == 1 and factors_ok)
        coprime += gcd(T,e) == 1
        for size in range(1,4):
            for free in combinations(range(3), size):
                frozen = [i for i in range(3) if i not in free]
                P = prod(primes[i] for i in free)
                L = prod(primes[i]-1 for i in free)
                TJ = prod(primes[i]**heights[i] for i in free)
                U = T//TJ
                V = prod(blocks[i] for i in frozen)
                delta = S*V*P - (S+1)*U*L
                finite = prod(1 - Fraction(1,primes[i]**(heights[i]+1)) for i in free)
                assert delta == Fraction(e*L, TJ) + S*V*P*(1-finite)
                checked += 1
print("exact partial saturation controls", checked, "coprime profiles", coprime)
