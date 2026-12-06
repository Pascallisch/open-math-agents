"""Exact small controls for saturation, full block sorting and the first-crossing bound."""
from fractions import Fraction as F
from itertools import combinations
from collections import Counter
from math import prod

limit=15000
s=[0]*(limit+1)
for p in range(1,limit+1,2):
    for n in range(p,limit+1,2*p):
        s[n]+=p

def blocks(n):
    ans=[];p=3
    while p*p<=n:
        q=1
        while n%p==0:
            q*=p;n//=p
        if q>1:ans.append((p,q))
        p+=2
    if n>1:ans.append((n,n))
    return ans

c=Counter()
for N in range(3,limit+1,2):
    E=s[N]-2*N
    if E<=0:continue
    Qs=blocks(N)
    for k in range(1,len(Qs)+1):
        B=k*2**(k+2);u=2**k-1
        for row in combinations(Qs,k):
            R=prod(q for p,q in row)
            A=N//R
            qstar=min(q for p,q in row)
            if s[A]==2*A:
                c['perfect']+=1;continue
            if s[A]>2*A:
                assert R<=E
                c['abundant_core']+=1;continue
            J=F(s[A],A);D=A
            for j,(p,q) in enumerate(row,1):
                assert J<2 and (2-J)*D>=1
                assert p-1<=B*D and p-1<=(B*A)**(2**(j-1))
                J*=F(p,p-1);D*=p-1
                assert J!=2
                if J>2:break
            assert J>2 and F(s[N],N)>=J*prod(1-F(1,p*q) for p,q in row[:j])
            assert 1<=D*(F(E,N)+J*sum(F(1,p*q) for p,q in row[:j]))
            U=(B*A)**(2**j-1)
            assert 1<=U*(F(E,qstar**k)+F(B,qstar))
            assert qstar<=2*B*U or qstar**k<=2*E*U
            c['deficient_core_crossing',k,j]+=1
print('Exact abundant control splits through',limit)
for key,value in sorted(c.items(),key=lambda r:str(r[0])):print(key,value)
