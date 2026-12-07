"""Exact finite seeds and margin checks for the physical denominator lifts."""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import gcd, isqrt


def divisors(number):
    small = [d for d in range(1, isqrt(number) + 1) if number % d == 0]
    return sorted(set(small) | {number // d for d in small})


def subset_sums(coins):
    bits = 1
    for coin in coins:
        bits |= bits << coin
    return {n for n in range(bits.bit_length()) if bits >> n & 1}


def two_degrees(modulus, ratio, alphabet):
    return sorted({i + j for i in alphabet for j in alphabet
                   if (ratio * i + j) % modulus == 0})


def three_degrees(modulus, r1, r2, alphabet):
    return sorted({i+j+k for i in alphabet for j in alphabet
                   for k in [(-r1*i-r2*j) % modulus] if k in alphabet})


def reaches(degrees, bound, max_gap):
    for x, y in zip(degrees, degrees[1:]):
        if x >= bound:
            return True
        if y - x >= max_gap:
            return False
    return degrees[-1] >= bound


def main():
    c45 = subset_sums(divisors(45)[:-1])
    bad45 = {}
    cyclic = 0
    for r in range(45):
        if r % 3 != 2 or gcd(r, 45) > 1:
            continue
        a = two_degrees(45, r, c45)
        phases = sorted({d % 45 for d in a})
        cyclic = max(cyclic, max(y-x for x, y in zip(phases, phases[1:] + [45])))
        starts = sorted(set(a + [d+45 for d in a] + [90]))
        gaps = [(x, y) for x, y in zip(starts, starts[1:]) if x < 45 and y-x >= 15]
        if gaps:
            bad45[r] = gaps
    assert (len(c45), cyclic, bad45) == (28, 12, {2: [(0, 24)], 23: [(0, 24)]})
    for pair, degree in [((2, 2), 23), ((2, 23), 14), ((23, 23), 24)]:
        assert three_degrees(45, *pair, c45)[1] == degree
    assert {9, 1, 4} <= c45 and (2*9+23+4) % 45 == 0
    print("45 proper alphabet", len(c45), "max cyclic gap", cyclic, "exceptions", bad45)
    c225 = subset_sums(divisors(225)[:-1])
    assert max(c225) < 225
    bad225 = []
    for r in (2, 23):
        for x, y in combinations_with_replacement(range(r, 225, 45), 2):
            a = three_degrees(225, x, y, c225)
            if not reaches(a, 120, 75):
                bad225.append((x, y, a[1]))
    assert bad225 == [(2, 2, 113), (113, 113, 113)] and 112 in c225
    print("225 first-gap survivors (two ratios, first degree)", bad225)
    assert set(range(12, 22)) <= subset_sums(divisors(45))
    for k in range(2, 5):
        m = 9*5**k
        u = subset_sums(divisors(m))
        for b in (1, 2, 3, 4):
            i = next(i for i in (1, 3, 4, 12) if (1+b*i) % 5 == 0)
            j = m-2*i
            assert i in u and j-5**(k+1) in u and ((2+b*m)*i+j) % (5*m) == 0
    for h in range(2, 7):
        m = 5*3**h
        u = subset_sums(divisors(m))
        for b in (1, 2):
            i = next(i for i in (m//3-1, m//3+1) if (1+b*i) % 3 == 0)
            j = m-2*i
            assert {i, j} <= u and ((2+b*m)*i+j) % (3*m) == 0
    print("lifting intervals confirmed for five-levels 2..4 and three-levels 2..6")
    # Totals are divided by m*q^t. Rounding an indexed i by q/2 shifts j by <=q.
    # For n>=m/5, m>=100000, individual rounded bank endpoints lose <=3/m.
    small = [(3, 7, 3), (3, 11, 5), (3, 13, 5), (5, 7, 3), (5, 11, 4), (5, 13, 5)]
    for a, q, ell in small:
        d = F(0) if a == 3 else F(1, 9)
        x = (F(ell, q)-d)/3
        lower = F(29, 90*a)*F(q,q-1)
        upper = F(22, 45*a)*(1+F(1,q))
        assert lower + F(4,100000) < x < upper - F(4,100000)
        assert F(1,5)+F(1,1000) < 2*x+d < F(1,3)-F(1,1000)
        print("small prime bank", a, q, ell, "center", x, "degree", 2*x+d)
    # Raw per-bank slack, scaled by m*q^t, for the q>=17 branch
    margin = F(7,450)-F(3,100000)
    assert F(1,6*17)+F(1,100000) < margin
    round_error = F(1,3*17)+F(1,200000)
    for a, d in ((3,F(0)), (5,F(1,9))):
        assert F(4,5*a)+d-round_error > F(6,25)
        assert F(4,5*a)*F(17,16)+d+round_error < F(31,100)
    print("all q>=17: balanced shifts have degree strictly between 6/25 and 31/100")
    # A real finite case for the proof's constructive choice (both branches).
    for m, a in [(3**5*5**4,3), (9*5**6,5)]:
        n=m//a
        left=(29*n+89)//90
        right=(22*n)//45-1
        for q in (7,11,13,17,101):
            for t in (1,2,4):
                power=q**t
                level=m*power//q
                mass=(power*q-1)//(q-1)
                delta=0 if a==3 else m*power//9
                raw=F(2*n*mass,5)
                if q<=13:
                    ell=next(ell for aa,qq,ell in small if (aa,qq)==(a,q))
                else:
                    ell=round((3*raw+delta)/level)
                center=F(ell*level-delta,3)
                for b in range(1,q):
                    res=(-ell*pow(b,-1,q))%q
                    i=res+q*round((center-res)/q)
                    j=ell*level-2*i
                    assert left*mass<=i<=right*mass and left*mass<=j-delta<=right*mass
                    assert ((2+b*level)*i+j)%(q*level)==0
                    assert F(1,5)<F(i+j,q*level)<F(1,3)
    print("representatives and congruences checked at two physical divisor banks and three heights")


if __name__ == "__main__":
    main()
