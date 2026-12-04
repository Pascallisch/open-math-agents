"""Check the exceptional cores and give exact finite controls for the symbolic proof."""
from fractions import Fraction
from itertools import combinations, product
from sympy import divisors, divisor_sigma, isprime, primerange


def power_sum(p, e):
    return (p**(e+1)-1)//(p-1)


def main():
    small = []
    for m in range(9, 65, 2):
        if isprime(m):
            continue
        s = int(divisor_sigma(m))-m
        if s < 10:
            p,q = [r for r in primerange(s+2, 32) if m % r][:2]
            bound = Fraction((m+s)*p*q,m*(p-1)*(q-1))
            assert bound < 2
            small.append((m,s,p,q,str(bound)))
    print("small-core exact ceilings (m,s,p,q,I)", small)
    assert [x[0] for x in small] == [9,15,25,49]
    checked = 0
    for m in range(9, 202, 2):
        if isprime(m):
            continue
        S = int(divisor_sigma(m))
        if S >= 2*m:
            continue
        for p,q in combinations([r for r in primerange(3,60) if m % r],2):
            for a,b in product(range(1,5),repeat=2):
                Q = p**a*q**b
                E = S*power_sum(p,a)*power_sum(q,b)-2*m*Q
                assert not S-m < E < min(m,p)
                checked += 1
    print("bounded direct two-prime-power checks",checked)
    synthetic=0
    for m in range(25, 400, 24):
        primes = list(primerange(m+1,2*m))
        for p,q in combinations(primes,2):
            for a,b in product(range(1,6),repeat=2):
                S = 2*m-3
                E = S*power_sum(p,a)*power_sum(q,b)-2*m*p**a*q**b
                Dj = S*power_sum(q,b)*p-2*m*q**b*(p-1)
                assert Dj*p**a == S*power_sum(q,b)+E*(p-1)
                assert E not in (m-2,m-1)
                synthetic+=1
    print("independent synthetic d=3 central excess decisions",synthetic)
if __name__ == "__main__":
    main()
