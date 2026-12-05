from math import isqrt, prod
C=585; F=36; Q,R=437,873; d2=3; PC=13
D=sorted(d for d in range(1,C+1) if C%d==0); S=sum(D); s=S-C; U=s-F;W=U-F+1
A=1;tot=0;dl=[]
for d in D[:-1]:
    A|=A<<d;dl.append(d-tot);tot+=d
assert (S,s,U,W,max(dl))==(1092,507,471,436,2)
assert all(A>>i&1 for i in range(F,U+1))
assert S*Q**29<=2*C*(Q-1)**29 and R-Q<=W
m_min=30; k0=14
assert R-2*k0*(m_min-k0)<=W
assert W+2*k0*(m_min-k0)>=R
beta_num=R+(m_min-1)*Q
assert beta_num>=PC*R and (S-1)*beta_num>=R*R*max(1,max(dl))
assert 2*Q>=R and d2==D[1] and all(y<=PC*x for x,y in zip(D,D[1:]))
pr=lambda p:p>1 and all(p%d for d in range(2,isqrt(p)+1))
L=[p for p in range(Q,R+1,2) if pr(p) and C%p]
P=[]; sig=S; N=C
for q in L:
    P.append(q);sig*=q+1;N*=q
    if sig>2*N:break
assert len(P)==38 and P[0]==439 and P[-1]==673
E=sig-2*N; upper=F+k0*R
assert upper==12258 and E>=upper and N>=upper
# Numeric startup check at the smallest actual merging cardinality, for comparison.
z=[0]
for p in P:z.append(z[-1]+p)
k=next(k for k in range((len(P)+1)//2) if z[k+1]-(z[-1]-z[len(P)-k])<=W)
print('actual C,S,F,U,W,Delta:',C,S,F,U,W,max(dl))
print('arbitrary-exponent shell floor rank',m_min,'uniform excess cutoff',upper)
print('actual abundant singleton shell: rank',len(P),'first/last',P[0],P[-1],'excess decimal digits',len(str(E)))
print('exact merging cardinality for control',k,'start',F+z[k],'semiperfect by theorem')

# Uniform sharper result: use every admissible prime, not the numerical floor alone.
assert len(L)==66 and S*prod(L[:37]) < 2*C*prod(p-1 for p in L[:37])
worst,j=max((L[i]+L[i+1]-L[i+37],i) for i in range(len(L)-37))
assert (worst,L[j],L[j+37])==(373,617,863) and worst<=W
assert W+36*Q>=C and W+36*Q>=d2*R
Amax=F+L[-38]; assert Amax==653
from math import gcd
d=gcd(S,2*C); assert d==78
small=list(range(d,Amax,d));assert small==[78,156,234,312,390,468,546,624]
assert all(A>>x&1 for x in small[:6])
assert 624==C+39 and 39 in D[:-1]
assert (S//d,2*C//d,546//d)==(14,15,7) and all(p%7 for p in L)
print('sharper exact pool',len(L),'rank floor 38, worst D(1)',worst,'radius ceiling',Amax)
print('all small excesses represented or impossible:',small,'E=546 requires 7|B')
print('full shell: every abundant completion of 585 is semiperfect')
