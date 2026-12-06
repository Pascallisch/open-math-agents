#!/usr/bin/env python3
"""Literal small S(225) certificates and squared-completion identities."""
S={0:()}
for d in (1,3,5,9,15,25,45,75,225):
    for v,path in list(S.items()):
        S.setdefault(v+d,path+(d,))
for x in (358,304,286,340,46,28,21):
    assert x in S
    print(x, S[x])
for H in (101,1001,10001):
    for r in (3,9,15):
        p,q=H-1-r,H-1+r
        if p<=0:continue
        sp=(2*H-4)*(1+p+p*p)*(1+q)-2*H*p*p*q
        sq=(2*H-4)*(1+p)*(1+q+q*q)-2*H*p*q*q
        assert sp==(4*r*r+4*r-2)*p+(4*r*r-2*r-2)
        assert sq==(4*r*r-4*r-2)*q+(4*r*r+2*r-2)
        if r==3:assert sq==p+21*q+46
print('squared-completion identities verified')
