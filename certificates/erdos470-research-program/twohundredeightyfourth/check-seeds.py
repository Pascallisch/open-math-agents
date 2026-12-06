#!/usr/bin/env python3
"""Finite algebraic controls for the local pair classification, not a proof."""
from math import gcd
for M in (8,16,24,32,40,48,56,72,120,168):
    units=[a for a in range(M) if gcd(a,M)==1]
    squares={a*a%M for a in units}
    families=[{} for _ in range(3)]
    for p in units:
        a=p*p%M
        families[0].setdefault(a,set()).add(gcd(p*p+p+1,M))
        for q in units:
            a=p*q*q%M
            families[1].setdefault(a,set()).add(gcd((p+1)*(q*q+q+1),M))
            a=p*q%M
            families[2].setdefault(a,set()).add(gcd((p+1)*(q+1),M))
    for a in units:
        for b in range(M):
            permitted=(
                (b%2==0 or a in squares)
                and (b%4!=2 or a%4==1)
                and (b%8!=4 or a%8!=7)
                and (M%3!=0 or a%3!=2 or b%3==0)
            )
            family=0 if b%2 else (1 if b%8 in (2,4,6) else 2)
            constructible=any(b%d==0 for d in families[family].get(a,()))
            assert permitted==constructible,(M,a,b,permitted,constructible)
    print(M, 'units',len(units),'all local pairs agree')
