"""Independent first/middle coverage and saturation audit, no plateau search."""
from pathlib import Path
from runpy import run_path
from math import isqrt
from sympy import primerange, isprime
Z=run_path(str(Path(__file__).with_name("abundance-control.py")))
P=Z['bases'];T,S=Z['verify'](P);used=set(P)|{3,5,7,11,67}
first=[];cross=[];middle=qualified=joint=diagonal=0;maxm=0;cross_data=[]; maxk=0
for u in P:
 t=T//u**2;s=S//(u*u+u+1);A=77*t;B=64*s;D=A-B;assert D>0
 for v in primerange(13,504):
  p=int(v)
  if p in used or B%p==0 or A*p<=B*(p+1):continue
  # Independently verify the director's necessary first-prime cap.
  if D*p>=3*A:continue
  first.append((u,p))
  h=A*(p-1)-B*p
  assert h
  if h<0:
   cross.append((u,p));a=1
   while A*p**a>B*(p**(a+1)-1)//(p-1):
    Ah=A*p**a;Bh=B*(p**(a+1)-1)//(p-1);d=Ah-Bh
    bound=(Bh+isqrt(Bh*Bh+Ah*d))//d
    qs=[int(q) for q in primerange(p+1,bound+1) if int(q) not in used and Bh%int(q) and Ah*int(q)>Bh*(int(q)+1)]
    cross_data.append((u,p,a,bound,len(qs)))
    a+=1
   continue
  Ah=A*(p-1);Bh=B*p;d=Ah-Bh
  bound=(Bh+isqrt(Bh*Bh+Ah*d))//d
  for vq in primerange(p+1,bound+1):
   q=int(vq)
   if q in used:continue
   middle+=1
   if B%q==0 or A*p*q<=B*(p+1)*(q+1):continue
   qualified+=1
   n=A*(p-1)*(q-1);d=n-B*p*q;assert d
   if d>0:
    joint+=1;m=(n-1)//d;maxm=max(maxm,m)
    assert m<A # ensures all deficient-prefix denominators G exceed 1 at any plateau equality
   else:
    diagonal+=1
    if A*p*p*q>B*(p*p+p+1)*(q+1):
     k=2
     while A*p**k*q**k>B*((p**(k+1)-1)//(p-1))*((q**(k+1)-1)//(q-1)):k+=1
     maxk=max(maxk,k)
print('first',len(first),'first crossings',cross,'cross branch (u,p,a,qbound,eligible q)',cross_data)
print('middle before deficiency',middle,'qualified',qualified,'joint deficient',joint,'crossing',diagonal,'max crossing k',maxk)
print('max plateau m',maxm,'all plateau m < A: PASS')
