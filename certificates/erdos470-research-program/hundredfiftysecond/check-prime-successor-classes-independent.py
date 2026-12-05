# Exact independent replay, using explicit polynomials and Legendre pow.
from math import gcd
from itertools import product
P=(89,97); D=(1,2,3,4,6,12)
def f(d,x,p):
 return {1:x-1,2:x+1,3:x*x+x+1,4:x*x+1,6:x*x-x+1,12:x**4-x*x+1}[d]%p
def fp(d,x,p):
 return {1:1,2:1,3:2*x+1,4:2*x,6:2*x-1,12:4*x**3-2*x}[d]%p
def chi(x,p):
 x%=p
 return 0 if not x else (1 if pow(x,(p-1)//2,p)==1 else -1)
base=[]
for a,b in product(range(1,89),range(1,97)):
 if all(chi(f(d,a,89),89)!=0 and chi(f(d,a,89),89)==chi(f(d,b,97),97) for d in D[1:]):base.append((a,b))
assert len(base)==203
bad=[]; zcases=0
for u in range(1,1056):
 if gcd(u,1056)!=1:continue
 tables={}
 for p in P:
  for x in range(1,p):
   xp=pow(x,u,p); row=[]
   for d in D:
    den=f(d,x,p);num=f(d,xp,p)
    if den:row.append((chi(num*den,p),False))
    else:
     assert num==0 and fp(d,x,p) and fp(d,xp,p)
     row.append((chi(fp(d,xp,p)*fp(d,x,p),p),True));zcases+=1
   tables[p,x]=row
 for e89,e97 in product((-1,1),repeat=2):
  ok=False
  for a,b in base:
   aa=tables[89,a];bb=tables[97,b]
   if all(sa and sb and sa*(e89 if za else 1)==sb*(e97 if zb else 1) for (sa,za),(sb,zb) in zip(aa,bb)):
    ok=True;break
  if not ok:bad.append((u,e89,e97))
assert len(bad)==588
for u in (5,7):
 assert all((u,a,b) in bad for a,b in product((-1,1),repeat=2))
print('base pairs',len(base),'bad classes',len(bad),'derivative entries',zcases,'all four signs forbidden for u=5,7')
