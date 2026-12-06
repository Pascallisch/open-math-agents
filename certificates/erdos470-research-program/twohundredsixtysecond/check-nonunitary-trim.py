"""Exact small controls for the nonunitary gain and signed identities."""
from fractions import Fraction as Q
from math import isqrt, prod

def divisors(n):
    return sorted({j for a in range(1,isqrt(n)+1) if n%a==0 for j in (a,n//a)})
def factor(n):
    ans={}
    for p in range(3,isqrt(n)+1,2):
        while n%p==0:
            ans[p]=ans.get(p,0)+1
            n//=p
    if n>1:ans[n]=1
    return ans
S={n:sum(divisors(n)) for n in range(1,2400,2)}
I={n:Q(S[n],n) for n in S}
counts=[0,0,0,0]
for N in range(3,2400,2):
    ff=factor(N)
    Qmax=max(p**e for p,e in ff.items())
    root=min(I[N]/I[N//p]-1 for p in ff)
    assert Q(2,3*Qmax)<=root<=Q(1,Qmax)
    E=S[N]-2*N
    for M in divisors(N)[:-1]:
        d=2*M-S[M]
        if d<=0:continue
        ffM=factor(M)
        overlap=0
        cost=0
        T=N//M
        theta=I[N]/I[M]-1
        assert theta==(d+Q(E,T))/S[M]
        xx=[]
        for p,big in ff.items():
            a=ffM.get(p,0)
            if a==big:continue
            b=big-a
            xx.append((1-Q(1,p**b))/(p**(a+1)-1))
            if a: overlap+=1; cost+=1
            else: cost+=b
        assert 1+theta==prod(1+x for x in xx)
        assert sum(xx)<=theta and N*theta**cost>=Q(2,3)**overlap
        counts[0]+=1
        if overlap>=2:
            assert M<=1000*(d+Q(max(E,0),T))**3
            counts[1]+=1
        if overlap==cost==1:
            p=next(p for p in ff if ff[p]!=ffM.get(p,0))
            A=M//(p**ffM[p]); a=ffM[p]; b=ff[p]-a
            K=2*A-p*(2*A-S[A])
            assert K*p**a*sum(p**j for j in range(b))==d+E!=0
            assert N<=(d+abs(E))**4
            counts[2]+=1
        if M>Q(3,2)*(d+abs(E))*isqrt(N) and (2*M)**2>9*(d+abs(E))**2*N and N>(d+abs(E))**4:
            assert overlap==0 and cost==1
            counts[3]+=1
print('Exact checked deficient divisor splits / double overlaps / pure overlap identities / threshold examples',counts)
