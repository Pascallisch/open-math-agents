"""E942 full-prefix-output countercontrol with one added true singleton."""
from math import prod,gcd,isqrt

def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
P=(1423,1447,1453,1471,1531,1543);x=1319;r=200023
s=79812499744854174470217209551250626224599563141
for p in (317,631,*P,x,r):assert prime(p)
assert len(set((317,631,*P,x,r,s)))==len(P)+5
G=317**4*631;sg=sum(317**j for j in range(5))*632
V=G*prod(P)*x*x;sv=sg*prod(p+1 for p in P)*(x*x+x+1)
W=V*r;sw=sv*(r+1);B=104*sw;C=105*W
assert gcd(B,C)==gcd(W,sw)==gcd(sw,105*157)==1
root=(-157*pow(C,-1,B))%B
assert s==root+32*B
formal,rem=divmod(C*s+157,B)
assert rem==0 and gcd(formal,s+1)==2
Q=W*s;sigQ=sw*(s+1);F=104*sigQ-105*Q-157;E=624*sigQ-630*Q
assert gcd(Q,sigQ)==gcd(sigQ,105*157)==1
assert F==B*((s+1)-formal)<-157 and E==942+6*F<0
print('base singleton r:',r,'true sigma(r):',r+1,'terminal s:',s)
print('W:',W,'sigma(W):',sw,'full prefix modulus:',B)
print('formal cofactor:',formal,'actual sigma(s):',s+1,'gcd: 2')
print('Q:',Q,'N:',315*Q,'sigma(Q):',sigQ,'F:',F,'actual E:',E)
print('terminal s primality requires separate ECPP certificate replay')
