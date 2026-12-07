"""Exact CRT-class invariants for the extended E942 countercontrol."""
from math import prod,gcd
P=(1423,1447,1453,1471,1531,1543);x=1319;r=200023
s=79812499744854174470217209551250626224599563141
G=317**4*631;sg=sum(317**j for j in range(5))*632
V=G*prod(P)*x*x;sv=sg*prod(p+1 for p in P)*(x*x+x+1)
W=V*r;sw=sv*(r+1);B=104*sw;C=105*W;D=C-157
L=4*B*D*105*157*W
assert B<C and D>0 and gcd(s,L)==1
f0,rem=divmod(C*s+157,B)
assert rem==0 and gcd(f0,s+1)==2
assert gcd(W,sw)==gcd(sw,105*157)==1
assert gcd(s,W*sw)==gcd(s+1,105*157*W)==1
for k in range(11):
 t=s+k*L;ft,rem=divmod(C*t+157,B)
 assert rem==0 and gcd(ft,t+1)==2
 assert gcd(t,W*sw)==gcd(t+1,105*157*W)==1
 formalF=B*(t+1)-C*t-157
 assert formalF<-157
print('gcd(sample, class modulus)=1; class modulus digits:',len(str(L)))
print('fixed prefix deficiency C-B:',C-B,'sample terminal gcd:',gcd(f0,s+1))
print('11 integer representatives checked; only prime representatives have sigma(t)=t+1')
print('Dirichlet and exact congruences supply infinitely many prime representatives')
