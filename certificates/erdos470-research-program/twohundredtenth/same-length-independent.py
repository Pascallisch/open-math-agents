"""Different root-class enumeration and inverse prime-repunit check."""
from sympy import primerange,integer_nthroot
from math import gcd
N=15991
pall=set(primerange(3,N+1))
assert 3**9>N
shorts=[]
records=[]
for x in sorted(pall):
 for q in (3,5,7):
  A=sum(x**i for i in range(q))
  if A in pall and A>313:shorts.append((q,x,A))
for q,x,A in sorted(shorts):
 W=sum((x**q)**i for i in range(q))
 for j in range(1,q):
  r=x**j
  assert 0<r<A
  for p in range(r,N+1,A):
   if p==x or p not in pall:continue
   V=sum(p**i for i in range(q))
   assert V%A==0
   while not V%A:V//=A
   if V==1:continue
   records.append((q,x,A,p,V,gcd(V,W)))
   assert gcd(V,W)==1
   for e in range(1,V.bit_length()+1):
    B,ex=integer_nthroot(V,e)
    if not ex or B<=313:continue
    for d in primerange(3,int(B).bit_length()+1):
     y,_=integer_nthroot(B,d-1)
     if y in pall and y not in (p,x):
      assert sum(y**i for i in range(d))!=B
rows=[tuple(map(int,line.split())) for line in __import__('pathlib').Path(__file__).with_name('same-length.out').read_text().splitlines() if line[:1].isdigit()]
assert sorted(rows)==sorted(records)
assert len(shorts)==7 and len(rows)==13
print('Independent root classes and inverse repunit test match 7 short outputs and 13 residuals.')
