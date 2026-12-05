from itertools import combinations
from math import gcd,isqrt,prod

def prime(n):return n>1 and all(n%d for d in range(2,isqrt(n)+1))
def v3(n):
 v=0
 while n%3==0:n//=3;v+=1
 return v
small=[3,7,11,17,19,23,29];primes=[p for p in range(101,2000,2) if prime(p) and all((p+1)%r for r in small if r!=3)]
A=prod(small);B=prod(x+1 for x in small);count=good=strong=0
for tail in combinations(primes,3):
 if any((q+1)%p==0 for p,q in combinations(tail,2)):continue
 N=A*prod(tail);S=B*prod(p+1 for p in tail)
 if S<=2*N:continue
 count+=1
 if gcd(N,S)!=3 or v3(S)!=v3(2*N+6):continue
 good+=1
 if (S-2*N-6)%(3**12)==0:
  strong+=1;print('mod3^12 survivor',small+list(tail),'N',N,'sigma',S,'difference',S-2*N)
 if good<=3:print('support',small+list(tail),'N',N,'sigma',S,'gcd',gcd(N,S),'v3',v3(S),'difference',S-2*N)
print('small prefix',small,'eligible tails',len(primes),'abundant compatible triples',count,'3adic survivors',good,'mod3^12 survivors',strong)
