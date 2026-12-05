"""Exact arithmetic controls for final-prime replay and direct recovery."""
from fractions import Fraction
from math import prod
from sympy import isprime
Y=29169504045
S=58339008000
D=2*Y-S
t=Fraction(S,D);F=8;c=2*F-1
assert D==90
def check(p,q,r,T):
    a=(p,q,r,T)
    assert list(a)==sorted(a) and all(isprime(v) for v in a)
    B=p*q*r
    Z=Y*B
    s=S*prod(v+1 for v in a[:-1])
    H=2*Z-s
    assert H>0
    WB=s-S*B-c
    M=max(D,D*p-S)
    N=Z*T
    E=s-T*H
    scales=[1]
    for v in a:scales.extend(v*x for x in scales[:])
    scales=sorted(scales)[1:-1]
    return B,Z,H,WB,M,N,E,scales
p,q,r,T=1037137961,2139096989,9006720487,13245545440101928463
B,Z,H,WB,M,N,E,V=check(p,q,r,T)
assert T>t*B/p**2 and T*M<=WB and any(v>t*u for u,v in zip(V,V[1:]))
assert E==861781340716492035674596834764787396590
print('First control: internal density fails, exact replay width succeeds.')
p,q,r,T=1490885777,1620528359,3923381369,12373550239016590277
B,Z,H,WB,M,N,E,V=check(p,q,r,T)
assert E==271773550433348973671727421566989490690
assert H==22727563255028013030 and H+c<B
assert T>t*B/p**2 and T*M>WB and B>=max(2*c,5*D*p*p)
assert N==3421250734158081102283576848951140788109276543184940454655
A=[269053002270917477856507416066006437899,2574669311789024907399665349969794145,
145601420795119936504329261551064985,271160538366405993407021100576071,
6000193312197517574006787075111,242730782380715935873441746065,24062021583200343127137278031,
2187456507563667557012479821,115129289871771976684867359,19719114380772871871128319,
545661191990392614625423,16822765932386394353109,1000232605214899969923,
7629539247541542507,231198159016410379,20366225128344555,865085974957655,37252506098655,
4139167344295,341931483749,9723168015,511745685,15507445,1455201,36081,171,3,33]
assert len(set(A))==len(A)==28 and sum(A)==E and all(0<v<N and N%v==0 for v in A)
print('Second control exceeds both budgets, proper top restores:', 'D3',H,'E',E,'coins',len(A))
