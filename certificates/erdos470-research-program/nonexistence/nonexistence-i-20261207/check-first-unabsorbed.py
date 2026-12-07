"""Small exact controls for the two-interval proof and a physical first-stall digit."""
from fractions import Fraction as F
from itertools import combinations
from math import isqrt


minimum = 100_000
reciprocal_upper = F(109, 40000)
assert reciprocal_upper**2 > F(1, 9*15_000)
drift = 19*F(7, 6)**2/minimum + F(22, 45)*reciprocal_upper + F(22, 45)*7*F(7, 6)/minimum
assert drift < F(164, 100_000)
raw_lower = F(29, 90) + F(1, minimum) + drift
raw_upper = F(22, 45) - F(2, minimum)
assert raw_lower < F(324, 1000)
assert raw_upper > F(48886, 100_000)
assert raw_upper - raw_lower > F(4, 25)
small_lower = F(29, 90) + F(5, minimum) + 5*drift
small_upper = F(22, 45) - F(10, minimum)
assert small_lower < F(331, 1000)
assert small_upper > F(48878, 100_000)
assert small_lower + 5*19*F(7, 6)**2/minimum < F(1, 3)
for c in (3, 5):
    center = F(9, 20*c)
    delta = F(1, 9) if c == 5 else F(0)
    assert min(center-F(1, 3*c), small_upper/c-center) > F(1, 200)
    fee = F(31, 3*minimum) + F(1, 2*minimum)
    assert F(29, 100) < 2*center + delta - fee < 2*center + delta + fee < F(301, 1000)
print("two-bank drift <", drift, "and guaranteed wider interval width >", raw_upper-raw_lower)


def seed_interval(n):
    return (29*n+89)//90, (22*n)//45-1


def smooth_represent(n, target):
    """Return distinct divisors of a 45-multiple 3,5-smooth n summing to target."""
    if n == 45:
        proper = (1, 3, 5, 9, 15)
        for k in range(len(proper)+1):
            for group in combinations(proper, k):
                if sum(group) == target:
                    return list(group)
        raise ValueError(f"missing seed digit {target}")
    if (n//45) % 3 == 0:
        p = 3
        digits = ((), (1,), (5,))
    else:
        p = 5
        digits = ((), (1,), (3, 9), (3,), (1, 3))
    low = digits[target % p]
    top_target, remainder = divmod(target-sum(low), p)
    assert remainder == 0
    return list(low) + [p*d for d in smooth_represent(n//p, top_target)]


def nearest_class(center, residue, q):
    return residue + q*round((center-residue)/q)


# A square formal carrier. q exceeds the entire three-row mass of the bare P alphabet.
# At t=1 and the designated b the old low q-level would have to be empty.
P = 3**2 * 5**6
A = 3**6
q = 1_000_003
assert q > 3*(1+3+9)*sum(5**j for j in range(7))
assert all(q % i for i in range(2, isqrt(q)+1))
D = P*q**4
carrier = A*D
assert isqrt(carrier)**2 == carrier
n_prime = 45
while n_prime < 6*(q+2):
    n_prime *= 3 if (A*P//n_prime) % 3 == 0 else 5
assert A*P % n_prime == 0 and n_prime < 30*(q+2)
lo, hi = seed_interval(n_prime)
C = lo + q-1
assert C <= min(hi, 19*q)
L, R = seed_interval(P//5)


def actual_digits(t, target):
    original = target
    numerators = []
    for j in range(t):
        rep = lo+(target-lo) % q
        target, rem = divmod(target-rep, q)
        assert rem == 0
        numerators.extend(q**j*d for d in smooth_represent(n_prime, rep))
    assert L <= target <= R
    numerators.extend(q**t*d for d in smooth_represent(P//5, target))
    assert len(numerators) == len(set(numerators)) and sum(numerators) == original
    return numerators


count = 0
for t in (1, 2, 4):
    V = P*q**(t-1)
    Q = q*V
    delta = Q//9
    center = F(9*Q, 100)
    ell = round((3*center+delta)/V)
    equal_mod_q_b = -pow(P, -1, q) % q
    for b in (1, 193, q-1, equal_mod_q_b):
        i = nearest_class(F(ell*V-delta, 3), -ell*pow(b, -1, q) % q, q)
        j = ell*V-2*i
        bank_lo = q**t*L+C*((q**t-1)//(q-1))
        assert bank_lo <= i <= q**t*R and bank_lo <= j-delta <= q**t*R
        first = actual_digits(t, i)
        second = actual_digits(t, j-delta)
        assert delta not in second
        second.append(delta)
        for row in (first, second):
            core_coins = [D//Q*d for d in row]
            assert len(core_coins) == len(set(core_coins))
            assert all(carrier % coin == 0 for coin in core_coins)
        ratio = 2+b*V
        if t == 1 and b == equal_mod_q_b:
            assert ratio % P == 2 and ratio % q == 1
        assert (ratio*sum(first)+sum(second)) % Q == 0
        assert F(29, 100) < F(sum(first)+sum(second), Q) < F(301, 1000)
        count += 1
print("literal square-carrier controls", count, "P", P, "q", q, "auxiliary smooth divisor", n_prime)


def vp(n, p):
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


# Test the square-tail valuation identities on the genuine odd deficient-perfect core.
# Threshold q^4>=U is unnecessary to replay the identities once the tail is already square.
K = 3003**2
head = 9
tail = (7, 11, 13)
sigma_head = 13
sigma_K = sigma_head
for r in tail:
    sigma_K *= 1+r+r*r
deficiency = 2*K-sigma_K
normalized = K//deficiency
assert deficiency == 819 and normalized*deficiency == K
assert sum(r%3 == 1 for r in tail) == vp(sigma_K, 3)-vp(sigma_head, 3)
assert vp(sigma_K, 5) == vp(sigma_head, 5)
assert normalized*sigma_head % 11**2 == 0
print("square-tail identities at actual core", K, "A", normalized, "D", deficiency)

from math import gcd

tail_square = K//head
sigma_tail = sigma_K//sigma_head
B = tail_square//gcd(tail_square, sigma_tail)
A_below = normalized
for r in tail:
    while A_below % r == 0:
        A_below //= r
A_above = normalized//A_below
P_below = head//A_below
assert B % A_above == 0 and A_above*sigma_head % B == 0
assert F(sigma_tail, tail_square) == F((2*normalized-1)*P_below, A_above*sigma_head)
assert B < 2*normalized*P_below
print("true tail index denominator", B, "A at or above the cutoff", A_above)

# Finite graph check for a three-base tail after applying the primary pair lemmas.
# Exponents on arrows are capped at 2, matching the input squares.
from itertools import product

arrows = tuple((i, j) for i in range(3) for j in range(3) if i != j)
survivors = set()
mutual_shapes = set()
for choice in product(range(3), repeat=len(arrows)):
    edge = dict(zip(arrows, choice))
    if any(edge[i, j] == 2 and j > i for i, j in arrows):
        continue
    received = [sum(edge[i, j] for i in range(3) if i != j) for j in range(3)]
    if sum(max(2-v, 0) for v in received) != 1:
        continue
    mutual = [(i, j) for i, j in arrows if i < j and edge[i,j] and edge[j,i]]
    if len(mutual) > 1:
        continue
    if not mutual:
        survivors.add(choice)
        continue
    x, y = mutual[0]
    z = 3-x-y
    if (edge[x,y], edge[y,x]) != (1,1) or (edge[x,z] and edge[y,z]):
        continue
    if not edge[x,z]:
        x, y = y, x
    assert edge[x,z] == 2 and edge[z,y] >= 1
    assert not edge[z,x] and not edge[y,z]
    mutual_shapes.add(choice)
assert survivors == {(0, 1, 2, 0, 0, 2)}
assert mutual_shapes
assert F(8,5)*F(135,2) == 108
print("square-tail graph: one nonreciprocal triangle;", len(mutual_shapes),
      "labeled reciprocal capacity patterns eliminated by the odd multiple of 9")
