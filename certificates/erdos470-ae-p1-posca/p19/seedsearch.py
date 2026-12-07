"""Find supported deficient seeds G_b = 317^4 * (distinct primes in [943,3000], optional 631), not containing G0,
whose 1/eps = B/(B-A) lies just below a prime r0 >= 943 (gap Delta in [lo,hi])."""
from math import gcd, prod
from fractions import Fraction
from gmpy2 import is_prime, next_prime
BAD=3*5*7*157*317
ps=[p for p in range(943,3001) if is_prime(p) and gcd(p+1,BAD)==1]
G0=set([967,991,997,1033,1051])
S317=sum(317**j for j in range(5))
res=[]
import itertools, sys
for k in (4,5):
  for opt631 in (False,True):
    base_ps=ps[:40] if k==5 else ps[:120]
    for combo in itertools.combinations(base_ps,k):
        if G0.issubset(combo): continue
        P=list(combo)+([631] if opt631 else [])
        G=317**4*prod(P); S=S317*prod(p+1 for p in P)
        A=104*S;B=105*G
        if A>=B: continue
        inv=Fraction(B,B-A)
        if inv<943: continue
        r0=int(next_prime(int(inv)))
        Delta=r0-inv
        if not (0.002<=Delta<=0.2): continue
        if r0 in P: continue
        if gcd(G,S)!=1 or gcd(S,105*157)!=1: continue
        res.append((float(Delta),r0,P,float(inv)))
res.sort()
print(len(res))
for x in res[:15]: print(x)
for x in [r for r in res if 0.01<=r[0]<=0.05][:15]: print('mid',x)
