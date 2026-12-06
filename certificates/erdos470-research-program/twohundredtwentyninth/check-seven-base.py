from fractions import Fraction as F
from itertools import combinations
from math import gcd, isqrt, prod

def isprime(n):
    return n >= 2 and all(n % d for d in range(2,isqrt(n)+1))

def sat(B):
    return prod(F(r,r-1) for r in B)

def exact(r,e):
    return F(sum(r**j for j in range(e+1)),r**e)

def rep(r,e):
    return sum(r**j for j in range(e+1))

P=tuple(p for p in range(5,81,2) if isprime(p))
assert P[:6]==(5,7,11,13,17,19)
for S, X, L in [
    ((5,11,13,17,19),F(46189,27648),F(12,7)),
    ((5,7,11,17,19),F(24871,13824),F(24,13)),
    ((5,7,11,13,17),F(17017,9216),F(36,19)),
]:
    assert sat(S)==X<L
S6=sat(P[:6])
assert S6==F(323323,165888) and 2/(2-S6)==F(331776,8453)<40
B13=(5,7,11,17,19)
B19=(5,7,11,13,17)
R=(23,29,31,37)
expected={7:[],13:[B13+(r,) for r in R],19:[B19+(r,) for r in R],31:[P[:6]],37:[]}
for p in (7,13,19,31,37):
    L,U=F(2*p-2,p),F(2*p*p,p*p+p+1)
    pool=tuple(r for r in P if gcd(r,p*(p*p+p+1))==1)
    if p in (7,37):
        assert sat(pool[:6])<L
    top=sat(pool[:5])
    assert top<L and L/(L-top)<80
    result=[B for B in combinations((r for r in pool if r<L/(L-top)),6) if sat(B)>L]
    assert result==expected[p]
    for B in result:
        def floor(**h): return prod(exact(r,h.get(str(r),2)) for r in B)
        m=prod(B)*p
        r=B[-1]
        if p==31 or r==31:
            assert gcd(rep(5,2),m)>1 and gcd(rep(5,4),m)>1
            assert floor(**{'5':6})>U
        elif r==23:
            assert floor()>U
        else:
            assert gcd(rep(7,2),m)>1
            assert gcd(rep(11,2),m)>1 and gcd(rep(11,4),m)>1
            if r==29:
                assert floor(**{'7':4,'11':6})>U
            else:
                assert r==37 and gcd(rep(5,4),m)>1
                assert exact(5,2)*sat(B[1:])<L
                assert floor(**{'5':6,'7':4,'11':6})>U
    print(f"supplier {p}: {len(result)} saturated supports; all excluded")
