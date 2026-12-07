from sympy import divisors,divisor_sigma,factorint,isprime
from math import gcd
N=1062765;E=8550;K=171;x=5;y=113
ds=list(map(int,divisors(K)));P={0}
for d in ds:P|={x+d for x in P}
assert 2*K-divisor_sigma(K)==82 and divisor_sigma(N)-2*N==E
assert all(2*(N//p)>divisor_sigma(N//p) for p in factorint(N))
for coins in ((3,19,495,285,855,113,339,6441),(9,57,171,1243,5,285,339,6441)):
 assert len(coins)==len(set(coins)) and sum(coins)==E and all(N%d==0 and d<N for d in coins)
assert [b for b in (59,60,61) if b in P]==[60,61]
assert [b for b in (59,60,61) if 6915-113*b in P]==[59,61]
assert not any(8550-118*b-1243*k in P for b in P if b>0 for k in P if k>0)
print('T19 actual E and both sparse physical witnesses verified; matched diagonal empty')
q=11;v=-7;t=23;C=3409;a=1000002;A=333350000263;r=47621428609;B=157**2;L=3812444
assert isprime(r) and A==7*r and gcd(A,15*q)==1
assert t==2-3*v and C==v+v*(v-1)*(5-8*v)
assert 18*A==6*(a+t)**2+2*t*t-3*t-5
assert L==a+3-2*v+75*q*C and 0<L<=A//6
W=18*A*B-3*L*B
S=403*(1+157+B);maxx=12*8*S
assert W%r==3809775186 and maxx==959733216 and W%r>maxx
assert W<maxx*(r+1) and r>5*B
p=6*A-L+75*q*C;u=6*A-3+2*v;z=u+a+2*t
assert isprime(p) and isprime(u) and z==192497*10390297
print('formal shaped target',W,'residue',W%r,'non-r layer maximum',maxx)
print('formal p,u,z:',p,u,z,'z factors',factorint(z),'7|A:',A%7==0)
