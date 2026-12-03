"""Exact checks for the divisor sums of 3^a 7^b and the prime conditions."""
from itertools import combinations
from math import gcd, isqrt
from fractions import Fraction

F = (2, 5, 6, 14, 15, 18, 23, 26, 42, 45, 54, 126, 135)
M0 = 3969
T0 = 2928


def prime(q):
    return q >= 2 and all(q % j for j in range(2, isqrt(q)+1))


def proper(a, b):
    return sorted(3**i*7**j for i in range(a+1) for j in range(b+1) if (i,j)!=(a,b))


def sum_bits(ds):
    bits = 1
    for x in ds:
        bits |= bits << x
    return bits


def check_base():
    ds = proper(4,2)
    T = sum(ds)
    assert (3**4*7**2,T) == (M0,T0)
    bits = sum_bits(ds)
    bad = {z for z in range(T+1) if bits >> z & 1 == 0}
    assert bad == set(F) | {T-z for z in F}
    running = 0
    gap = 0
    for x in ds:
        gap=max(gap,x-running)
        running+=x
    assert gap==3
    assert 3*(T0-271) >= 2*M0
    # Normalize M to 189 units. The smallest central width is at least 126.
    assert 126 >= 81 and 126+81 >= 189
    assert 126 >= 49 and 126+49 >= 147 and 126+49+147 >= 189 and 126+49+147+189 >= 441
    print('proper divisor count',len(ds),'total',T,'gap',gap,'low holes',F)


def allowed_small():
    sets={}
    for E in F:
        allowed=[]
        possible=[q for q in range(5,E+1) if q!=7 and prime(q) and E-q in F]
        for q in possible:
            # Every divisor at most E uses just the two fixed bases, or this prime.
            small=[d for d in range(1,E+1) if M0*q % d==0]
            if (sum_bits(small) >> E)&1==0:
                allowed.append(q)
        assert all(3*q>E for q in allowed)
        assert all(p+q>E for p,q in combinations(allowed,2))
        sets[E]=tuple(allowed)
    print('low allowed primes',sets)
    assert sets=={2:(),5:(),6:(),14:(),15:(13,),18:(13,),23:(17,),26:(11,),
                  42:(19,37),45:(19,31,43),54:(31,),126:(103,),135:(109,)}
    return sets


def check_high():
    primes=[p for p in range(2600,12000) if prime(p)]
    counts={}
    for z in F:
        if z % 3:continue
        E=T0-z
        allowed=[p for p in primes if p>E or E-p in F]
        u,v=6897,M0
        for k,p in enumerate(allowed,1):
            u*=p;v*=p-1
            if u>2*v:break
        else:raise ArithmeticError('Prime list too short')
        counts[z]=k
        for p in range(5,136):
            if p==7 or not prime(p) or z+p not in F:continue
            c=1
            while z+c*p<=135:c*=3
            assert c<=81 and 136<=z+c*p<=405<=T0-136
    assert counts=={6:794,15:791,18:791,42:784,45:782,54:779,126:760,135:753}
    assert 8*1071<=8841-270
    print('reflected lower bounds by z at a=4,b=2',counts)


def rank_floor(a,b):
    M=3**a*7**b
    S=((3**(a+1)-1)//2)*((7**(b+1)-1)//6)
    G=gcd(M,S)
    D=G if S%2 else 2*G
    assert all(f%G for f in F)
    return G,D,int(Fraction(D*(S-M-271),6*M))+1


if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions are required.')
    check_base();allowed_small();check_high()
    examples={(a,b):rank_floor(a,b) for a,b in [(41,2),(293,3),(11,26),(4,80)]}
    assert examples=={(41,2):(147,294,37),(293,3):(343,686,86),(11,26):(189,378,48),(4,80):(81,81,11)}
    print('all-excess cofactor-rank examples (gcd,minimum deficiency,rank lower bound)',examples)
