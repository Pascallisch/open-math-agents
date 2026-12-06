"""Verify symmetric elimination on exact abundant inputs, not hypothetical coverage."""
from collections import Counter
from itertools import combinations

CAP=2_000_000
sigma=[0]*(CAP+1)
for d in range(1,CAP+1,2):
    for n in range(d,CAP+1,2*d):
        sigma[n]+=d
counts=Counter()
P=[p for p in range(3,95,2) if all(p%i for i in range(3,p,2))]
for p,q in combinations(P,2):
    t=p*q
    for A in range(1,1+CAP//(t*t),2):
        if A%p==0 or A%q==0:
            continue
        N=A*t*t
        S=sigma[A]
        d=2*A-S
        E=sigma[N]-2*N
        if d<=0 or E<=0:
            continue
        s=p+q
        C=s*s+s+1
        B=t*(s-1)+C
        K=d*t-S*(s-1)
        m=d*s-K
        assert S*B==d*t*t+E and K*t==S*C-E
        assert m*B==d*(s*C-t*(2*s+1))+E*(s-1) and m>0
        l,u=2*d+m,d-m
        L=l*s+u
        R=(m*m+d*m+d*d)**2+d*E*l*l
        assert L>0 and S*L==(d*s-m)**2+d*E and R%L==0 and R>0
        if E<=p*p:
            counts['E <= p²']+=1
        else:
            counts['E > p²']+=1
assert sum(counts.values())>0
print(f'Exact symmetric equation and remainder through {CAP:,}: {dict(counts)}')
