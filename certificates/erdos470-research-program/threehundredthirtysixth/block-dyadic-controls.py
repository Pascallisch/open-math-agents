"""Direct factorization and divisor-sum controls for the block congruences."""
from collections import Counter
from math import isqrt

B=700_000
s=[0]*(B//2+1)
for d in range(1,B,2):
    for k in range(d,B,2*d): s[k//2]+=d
SPF=[0]*(B//2+1)
for p in range(3,isqrt(B)+1,2):
    if SPF[p//2]: continue
    for k in range(p*p,B,2*p):
        if not SPF[k//2]: SPF[k//2]=p
counts=Counter()
examples=[]
for N in range(3,B,2):
    E=s[N//2]-2*N
    if E<=0: continue
    counts['abundant integers']+=1
    if E==6: examples.append(N)
    H=N
    while H>1:
        p=SPF[H//2] or H
        a=0;Q=1
        while H%p==0: H//=p; a+=1;Q*=p
        M=N//Q
        F=s[Q//2];S=s[M//2]
        C=p*S-2*(p-1)*M
        assert C>0 and F*C==2*M+p*E and Q*C==S+(p-1)*E
        counts['all unitary prime blocks']+=1
        if E%2:
            assert a%2==0 and C%2
            counts['odd excess']+=1
        elif E%4==0:
            assert (a%2==0 and C%4==2) or (a%2==1 and C%2 and F%4==2)
            counts['excess 0 mod 4']+=1
        elif a%2==0:
            assert C%4==0
            counts['excess 2 mod 4 even height']+=1
        if E%8==6:
            m=E//2
            counts['excess 6 mod 8 prime blocks']+=1
            if C%4==2:
                assert p%4==1 and a%4==3
                counts['dyadic two actual profiles']+=1
            if a%2 and C%2:
                assert (p%8==3 and a%4==1) or (p%4==1 and a%8==7)
                counts['square M actual profiles']+=1
            if a%2==0 and (C//4)%2==(p+1)//2%2:
                c=C//4
                assert S%8==4 and M%8==3 and (F*c-(p*m+3)//2)%4==0
                counts['even height valuation-two branch']+=1
assert counts['dyadic two actual profiles'] and counts['square M actual profiles']
# Pure residue validation for the new c-floor pruning. This deliberately uses
# composite unit representatives too. It is a test of periodic formula logic.
lift=Counter()
for p in (r for r in range(1,40,2) if r%5 and r%4==1):
    for a in range(2,82,2):
        F=sum(pow(p,j,40) for j in range(a+1))%40
        # At c=1, the condition Fc=3*(p+1)/2 modulo 4 must hold.
        if (p%8==1 and a%4==0) or (p%8==5 and a%4==2):
            assert (F-3*(p+1)//2)%4
            lift[2]+=1
        if (p%40==1 and a%20==16) or (p%40==21 and a%20==6):
            assert (F-3*(p+1)//2)%4 and (4*F-3*p)%5==0
            lift[3]+=1
print(dict(sorted(counts.items())))
print('positive excess six controls',examples)
print('periodic c-floor tests',dict(sorted(lift.items())))

assert 57**14>3*10**24 and 17**46>3*10**24
for p in (17,41):
    F=sum(p**j for j in range(8))
    M=(F-6*p)//2
    assert F%2==0 and isqrt(M)**2<M<(isqrt(M)+1)**2
    print('dominant repeated arithmetic control',p,7,M,isqrt(M))
