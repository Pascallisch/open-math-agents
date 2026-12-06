"""Independent exact controls for Dot's circular-inverse and joined target budget."""
from fractions import Fraction as F
from math import gcd,ceil

def gap(u,q,K):
    p=sorted((q*j)%u for j in range(K+1))
    return max(b-a for a,b in zip(p,p[1:]+[p[0]+u]))

units=failed=strict=0
for u in range(2,51):
    for K in range(1,u):
        L=F(u,K+1); qs=[q for q in range(1,u) if gcd(q,u)==1]
        gaps={q:gap(u,q,K) for q in qs}
        for B in range(u):
            if B+1<=L:continue
            end=F(u,B+1-L)
            J=min(K,ceil(end)-1)
            strict+=min(K,int(end))!=J
            bad=[q for q in qs if gaps[q]>B+1]
            units+=len(qs);failed+=len(bad)
            assert len(bad)<=2*int(L)*J
            for q in bad:
                assert any(0<min(m*q%u,(-m*q)%u)<=L for m in range(1,J+1))
assert units==885065 and failed==84792 and strict==404
print(units,failed,strict,'inverse units, failures and strict-cap controls')
stats={}
for u in range(2,36):
    for B in range(1,u):
        direct=(1<<(B+1))-1
        r0=0
        for x in range(B+1):r0|=direct<<(u*x)
        for q in range(u+1,2*u+1):
            if gcd(u,q)!=1:continue
            bits=0
            for y in range(B+1):bits|=r0<<(q*y)
            tot=(1+u+q)*B
            for K in range(B+1):
                if gap(u,q,K)>B+1:continue
                room=(u+1)*B-q*K+1
                # The K=B special case needs no shifted lane.
                if room < (q if K<B else 1):continue
                t=q*K;w=tot-2*t+1
                assert w>=1
                assert ((bits>>t)&((1<<w)-1))==(1<<w)-1
                key=('zero' if K==0 else 'full' if K==B else 'interior')
                n,c=stats.get(key,(0,0));stats[key]=(n+1,c+w)
print(stats)
assert stats['interior']==(57989,51641874)

H=105;u=67;q=149;B=51;g=18;t=10359
tot=(1+u+q)*B
size=min(t,tot-t)
K=min(B-1,((u+1)*B+1)//q-1,size//q)
assert K==4 and gap(u,q,K)<=B+1 and gap(u,q,2)==37
assert not 18*q<=t<=tot-18*q and 2*q<=t<=tot-2*q
# Exact rational budget tests, including composite anchor choices.
n=0
for u in (10**4,10**5,4*10**5,10**6):
    for B in (u//9,u//5,u//3,u//2):
        for Q in (u,3*u,11*u,101*u):
            for lam in (F(2),F(101,8),F(B*(B+1),4*Q)):
                if not 2<=lam<=F(B*(B+1),4*Q):continue
                K=ceil(lam*u/(B+1))-1;L=F(u,K+1)
                assert 1<=K<B and L<=F(B+1,1)/lam
                assert 2*Q*(K+1)<=(u+1)*B+1
                assert 2*int(L)*(ceil(F(u,B+1-L))-1)<4*F(u,1)/lam
                n+=1
print(n,"rational budget gates; literal normalized control K=2 and maximal joined K=4")
