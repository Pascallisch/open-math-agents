"""Full-prefix forced-output E942 countercontrols beyond five blocks."""
from math import prod,gcd,isqrt
P=(1423,1447,1453,1471,1531,1543)
rows=[(1307,55,660412571291861246234149545746483876076091),
      (1319,83,1008452444380068234862487495977403538455347)]
def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
G=317**4*631;sg=sum(317**i for i in range(5))*632
for x in (317,631,*P,1307,1319):assert prime(x)
for i,(x,k,r) in enumerate(rows):
 V=G*prod(P)*x*x;sv=sg*prod(p+1 for p in P)*(x*x+x+1)
 B=104*sv;C=105*V
 assert gcd(C,B)==gcd(V,sv)==gcd(sv,105*157)==1
 root=(-157*pow(C,-1,B))%B
 assert r==root+k*B and gcd(r,V*sv)==1
 formal,rem=divmod(C*r+157,B)
 assert rem==0 and formal!=r+1
 Q=V*r;sigma=sv*(r+1);F=104*sigma-105*Q-157;E=624*sigma-630*Q
 assert F==B*(r+1-formal) and E==942+6*F
 assert gcd(Q,sigma)==gcd(sigma,105*157)==1
 if i==0:
  assert F>0 and 624*sv-630*V>0
 else:assert F<0 and E<0
 print('square base',x,'terminal',r,'CRT multiplier',k)
 print('V',V,'sigma(V)',sv,'modulus',B,'formal cofactor',formal,'actual cofactor',r+1)
 print('Q',Q,'N',315*Q,'sigma(Q)',sigma,'F',F,'actual E',E)
 print('positive prefix abundant' if i==0 else 'final candidate deficient')
print('Terminal primalities require separate PARI ECPP certificate verification.')
