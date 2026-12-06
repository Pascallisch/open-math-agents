#!/usr/bin/env python3
"""Director replay of Dot's marked-block identities, no imported report code."""
from fractions import Fraction as F
from math import prod,isqrt
primes=(2,3,5,7,11,13,17,19,23,29,31)
cores=(1,3,9,15,29,35,61,105,1155)
abundant=old_strict=new_strict=0
def sigma(H):
    ans=0
    for d in range(1,isqrt(H)+1):
        if H%d==0:
            ans+=d
            if d!=H//d:ans+=H//d
    return ans
for H in cores:
    S=sigma(H)
    if S>=2*H:continue
    for k in range(1,5):
        for d in range(1,6):
            for start in range(len(primes)):
                ps=[p for p in primes[start:] if H%p][:k]
                if len(ps)<k:continue
                es=[d+(start+i)%3 for i in range(k)]
                As=[p**e for p,e in zip(ps,es)]
                P=prod(As);N=H*P
                E=S*prod((p*A-1)//(p-1) for p,A in zip(ps,As))-2*N
                if E<=0:continue
                abundant+=1
                C=prod(ps);D=prod(p-1 for p in ps)
                F0=S*C-2*H*D
                assert F0>=1
                shape=prod(F(1)-F(1,p*A) for p,A in zip(ps,As))
                assert F0==S*C*(1-shape)+F(E*D,P)
                B=P//C
                inv=sum((F(1,p*A) for p,A in zip(ps,As)),F(0))
                assert B<=2*N*inv+E
                X=min(As)
                if B>2*E:
                    new_strict+=1
                    assert B*min(p*A for p,A in zip(ps,As))<=4*k*N
                    exponent=F(k+1)-sum((F(1,e) for e in es),F(0))+F(1,max(es))
                    assert X**exponent.numerator<=(4*k*N)**exponent.denominator
                if P**(d-1)>(2*E)**d:
                    old_strict+=1
                    assert X**(2*d)*(P//X)**(d-1)<=(4*k*N)**d
assert abundant==634 and old_strict==2
print(f"{abundant} exact abundant controls, {old_strict} uniform-height strict cases, {new_strict} exact-product strict cases")
