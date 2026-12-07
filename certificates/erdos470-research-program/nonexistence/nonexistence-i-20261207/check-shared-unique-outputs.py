from collections import Counter
from itertools import combinations, product
from math import gcd, prod
from sympy import divisor_sigma, primerange

checked=Counter()
for H in (1,3,5,9,15,35,45,63,75,105,225,315,945):
    for x,y in combinations(primerange(3,50),2):
        if H%x==0 or H%y==0:
            continue
        for a,b in product(range(1,6),repeat=2):
            F=(x**(a+1)-1)//(x-1);G=(y**(b+1)-1)//(y-1)
            Q=gcd(F,G)
            if Q==1:continue
            V=x**a*y**b;N=H*V;E=int(divisor_sigma(H))*F*G-2*N
            if E<=0:continue
            assert (2*H+E*x*y)%Q==0
            numer=75*E*N;denom=8*F*G
            assert numer**2>denom**2*Q or numer**3*max(F,G)>denom**3*Q**3
            if 1 in (a,b):assert 15*E*N>2*Q*F*G
            if 2 in (a,b):assert numer**2>denom**2*Q
            if E<Q:assert 2*H>divisor_sigma(H) and min(x,y)<4*H
            checked['all']+=1
            if not all(Q%q for q in range(2,int(Q**0.5)+1)):checked['composite']+=1
print('actual abundant block-pair controls',dict(checked))
