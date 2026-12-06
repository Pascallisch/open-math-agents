"""Check exact safe thresholds on formal terminal and actual small divisor sums."""
from math import gcd
from itertools import combinations

# Formal assigned S=2R−d, not assumed literal sigma(R).
safe=[0,0,0]
unsafe_late=[0,0,0]
for R in range(3,1200,2):
 for u in (3,5,7,11,13,17,19,23):
  if gcd(R,u)!=1: continue
  for e in range(2,6):
   U=u**e
   P=sum(u**i for i in range(e))
   for d in range(max(1,2*R//u-4), min(2*R,2*R//u+5)):
    j=2*R-u*d
    Delta=(2*R-d)*(P+U)-2*R*U
    D=abs(Delta); sign=(Delta>0)-(Delta<0)
    c=3 if sign>0 else 2
    assert j!=0 and j*P==d+Delta and j*U==2*R-d+Delta*(u-1)
    if c*D**e<=R**(e-1):
     assert D*u<R
     safe[sign+1]+=1
    if D*u>=R:
     assert c*D**e>R**(e-1)
     unsafe_late[sign+1]+=1
assert safe[0] and safe[2] and unsafe_late[0] and unsafe_late[2]
print(safe,"formal safe negative,zero,positive controls;",unsafe_late,"formal events at/after marker")

# Literal divisors for a bounded arithmetic check, not a weird-number search.
top=180_000
sigma=[0]*(top+1)
fac=[[] for _ in range(top+1)]
for d in range(1,top+1,2):
 for x in range(d,top+1,2*d): sigma[x]+=d
for p in range(3,top+1,2):
 if fac[p]:continue
 for x in range(p,top+1,2*p): fac[x].append(p)
literal=[0,0,0]
for N in range(3,top+1,2):
 Delta=sigma[N]-2*N; D=abs(Delta)
 sign=(Delta>0)-(Delta<0); c=3 if sign>0 else 2
 blocks=[]
 for u in fac[N]:
  if N%(u*u):continue
  e=2
  while N%(u**(e+1))==0:e+=1
  R=N//(u**e)
  if c*D**e<=R**(e-1):
   assert D*u<R
   blocks.append((u,e))
 for k in range(1,len(blocks)+1):
  for selected in combinations(blocks,k):
   M=N
   for u,e in selected:M//=u**e
   B=12*k+1
   assert B*N <= (B*M)**(4**k-k*2**k)
   literal[sign+1]+=1
assert literal[0] and literal[2]
print(literal,"actual qualifying marked decompositions of odd N<=180000 by sign")
