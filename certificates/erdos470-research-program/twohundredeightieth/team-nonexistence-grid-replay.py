from fractions import Fraction as F
from math import isqrt,prod
pr=lambda n:n>1 and all(n%d for d in range(2,isqrt(n)+1))
P=F(8128,4455)
print('7',P/F(7,6)/(1-F(14,108)))
print('3,m4',P/F(3,2)/(1-F(3,10)))
G=[]
for a in range(1,18):
 for c in range(1,12):
  x=2**a*3**c
  if x<=100000:G.append((x,pr(x-1)))
R=[(x,x-1) for x,ok in sorted(G) if ok]
V=prod((F(p,p-1) for x,p in R),start=F(1))
S=F(100000,99998)*(F(1,2)-sum((F(1,x) for x,_ in G),F(0)))
cap=P/F(3,2)*V/(1-S)
print('grid',len(G),'prime counts',len(R),'tail',S,'cap',float(cap),'R primes',[p for x,p in R])
forced=[p for x,p in R if cap/F(p,p-1)<2]
print('forced',forced)
for p in [5,7,11,17,23,31,47,53,71,107,127]:print(p,cap/F(p,p-1)<2)
