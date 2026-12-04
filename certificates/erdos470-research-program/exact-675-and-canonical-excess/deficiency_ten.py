"""Solve 2m - sigma(m) = 10 for m=675 p^a q^b at fresh odd primes p<q."""
from fractions import Fraction
from math import isqrt

CORE = 675
SIGMA_CORE = 1240
TARGET = 10


def primes(lo, hi):
    return [p for p in range(lo, hi + 1)
            if p >= 2 and all(p % d for d in range(2, isqrt(p)+1))]


def geometric(p, e):
    return (p**(e+1)-1)//(p-1)


def solve(p, q, target):
    # If 2 - limiting index is positive, we are too deficient as soon
    # as even the smallest product times the limiting deficit exceeds target.
    cap = Fraction(SIGMA_CORE, CORE)*Fraction(p,p-1)*Fraction(q,q-1)
    if cap < 2 and CORE*p*q*(2-cap) > target:
        return 0, []
    assert cap != 2  # q cannot divide 2*CORE*(p-1)*(q-1).
    # Fix one small exponent. If cap>2 both exponents above a common cutoff
    # force abundance. Otherwise the limiting deficit grows linearly in m.
    M = 1
    while True:
        if cap > 2:
            lower = Fraction(SIGMA_CORE*geometric(p,M)*geometric(q,M),CORE*p**M*q**M)
            if lower >= 2:
                break
        elif CORE*(p*q)**M*(2-cap) > target:
            break
        M += 1
    solutions = set()
    axes = 0
    for r,s in ((p,q),(q,p)):
        for e in range(1,M):
            axes += 1
            m = CORE*r**e
            S = SIGMA_CORE*geometric(r,e)
            D = 2*m-S
            # (D(s-1)-S) s^f = target(s-1)-S.
            den, num = D*(s-1)-S, target*(s-1)-S
            assert den != 0  # s fresh and odd, so s cannot divide 2m.
            if num % den:
                continue
            power = num//den
            f = 0
            while power > 1 and power % s == 0:
                f += 1
                power //= s
            if power==1 and f:
                a,b = (e,f) if r==p else (f,e)
                assert 2*CORE*p**a*q**b-SIGMA_CORE*geometric(p,a)*geometric(q,b)==target
                solutions.add((p,a,q,b))
    return axes,sorted(solutions)


def run():
    # p<=23: at p>=29 both remaining index factors are less than 29/28.
    # q<=310: with p>=13, I(675 p^a)<I(675)*13/12.
    # These comparisons use the least product CORE*p*q in the deficit bound.
    min_product = CORE*13*17
    for first, second in [(29,29),(13,311)]:
        index = Fraction(SIGMA_CORE,CORE)*Fraction(first,first-1)*Fraction(second,second-1)
        assert (2-index)*min_product > TARGET
    axes = pairs = 0
    hits = []
    for p in primes(13,23):
        for q in primes(p+1,310):
            count,results=solve(p,q,TARGET)
            pairs+=1
            axes+=count
            hits.extend(results)
    print('D=10 on exact 675 with two further prime powers:',pairs,'base pairs,',
          axes,'fixed-exponent equations, solutions',hits)
    assert not hits
    # Plant a genuine deficient completion to check the signed terminal equation.
    p,q,a,b=13,181,1,2
    target=2*CORE*p**a*q**b-SIGMA_CORE*geometric(p,a)*geometric(q,b)
    assert target>0
    assert (p,a,q,b) in solve(p,q,target)[1]
    print('Planted solution', p,a,q,b,'deficiency',target)


if __name__=='__main__':
    run()
