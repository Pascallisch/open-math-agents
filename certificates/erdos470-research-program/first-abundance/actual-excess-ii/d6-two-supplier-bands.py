from math import gcd,isqrt,prod
H=7342932460058674499064847886545578558309897230761555231105065
SH=14685864920117348851400778377823407739133798515858330806648832
x=88494327859513;V=H//x;SV=SH//(x+1)
def valuation(n,p):
 a=0
 while n%p==0:a+=1;n//=p
 return a
assert valuation(SV,2)==32 and valuation(SV,3)==1
assert (V%24,x%24)==(9,1)
assert gcd(V//3,SV//6)==gcd(x,SV//6)==1
assert (x%5,x%7)==(3,2)
assert [pow(3,j,5) for j in range(1,5)]==[3,4,2,1]
assert [pow(2,j,7) for j in range(1,4)]==[2,4,1]
low=[1,3,5,7,9,15,21,35,45,63,105];y={0}
for c in low:y|={c+t for t in y}
assert sum(low)==309 and sorted(set(range(310))-y)==[2,307]
assert all(H%c==0 for c in low)
print('sigma(V) valuations at 2,3:',valuation(SV,2),valuation(SV,3),'low sum',sum(low),'missing 2,307')
print('sigma(V)/6',SV//6,'unit gcd checks passed')
# An actual strictly primitive, semiperfect d=6/two-tail control; not a multiple of H.
P=1155;q=389;r=397
for p in [q,r]:assert all(p%i for i in range(2,isqrt(p)+1))
D=[d for d in range(1,P+1) if P%d==0];SP=sum(D)
N=P*q*r;SN=SP*(q+1)*(r+1);E=SN-2*N
assert (SP,2*P-SP,N,E)==(2304,6,178370115,886650)
assert q>P//3 and r>q and gcd(P,SP)==3
for p in (3,5,7,11,q,r):
 fs=[(3,1),(5,1),(7,1),(11,1),(q,1),(r,1)]
 snp=prod(t+1 for t,e in fs if t!=p)
 assert snp<2*(N//p)
w=[105,11,3]+[q*d for d in D if d not in (1,3,21)]
assert len(w)==len(set(w)) and sum(w)==E and all(N%d==0 and d<N for d in w)
print('physical control N',N,'E',E,'strict primitive; actual witness',w)
