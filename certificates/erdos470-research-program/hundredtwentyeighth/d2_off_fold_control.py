"""Exact d=2 lattice control and targeted inverse-prefix replay."""
from sympy import divisors,divisor_sigma,primerange,isprime,prevprime
from math import gcd,prod
for M in (15,105,1155):
 S=int(divisor_sigma(M));s=S-M;bits=1
 for v in divisors(M):
  if v<M:bits|=bits<<int(v)
 assert S%3==M%3==0
 assert all((bits>>v)&1 for v in range(0,s+1,3))
 if M==15:assert s//3+1==4 and 7>4
 if M==1155:
  assert S==2304 and 2*M-S==6 and s==1149
  miss=((1<<(s+1))-1)^bits
  assert miss==(1<<2)|(1<<1147)
 print('lattice complete M, normalized deficiency:',M,(2*M-S)//3)
# Targeted singleton inverse over the explicitly bounded factor template.
hits=[]
for a in range(1,9):
 for b in range(1,7):
  H=3**a*5**b;SH=((3**(a+1)-1)//2)*((5**(b+1)-1)//4)
  for r0 in primerange(7,200):
   r=int(r0)
   for e in (1,2,3):
    X=H*r**e; SX=SH*((r**(e+1)-1)//(r-1));d=2*X-SX
    if d<=0 or (SX+6)%d:continue
    q=(SX+6)//d
    if q<=r or not isprime(q) or X%q==0:continue
    hits.append((X*q,a,b,r,e,q))
assert hits==[(1155,1,1,7,1,11)]
print('inverse template hits (M,a,b,r,e,q):',hits)
M=1155;p,q,r=1009,1013,1601
assert all(isprime(t) and t>M//3 for t in (p,q,r))
X=M*p*q;SX=2304*(p+1)*(q+1);d=2*X-SX
assert d==1471710 and int(prevprime((SX-1)//d+1))==r
N=X*r;E=SX*(r+1)-2*N
assert N==1890052761135 and E==3410850
cert=[1170015,1165395,233079,168105,167145,166485,106365,52833,33621,33429,33297,21273,21189,15195,15135,4803,3039,231,165,33,15,3]
assert len(cert)==len(set(cert)) and sum(cert)==E and all(N%x==0 and x<N for x in cert)
for l in (3,5,7,11,p,q,r):
 assert int(divisor_sigma(N//l))<2*(N//l)
print('strict abundant semiperfect N,E:',N,E)
print('exact excess proper-divisor certificate:',cert)
