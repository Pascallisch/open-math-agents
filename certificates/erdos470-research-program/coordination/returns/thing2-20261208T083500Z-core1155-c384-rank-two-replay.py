# Signed: Thing 2. Exact c=384 deficient-six cofactor replay.
from math import isqrt
c=384;z=c+1;maxq=z+c*z//4+1
isp=bytearray(b'\1')*(maxq+1);isp[0:2]=b'\0\0'
for p in range(2,isqrt(maxq)+1):
 if isp[p]:isp[p*p::p]=b'\0'*((maxq-p*p)//p+1)
def sig(p,a):return (p**(a+1)-1)//(p-1)
def expo(n,p):
 a=0
 while n>1 and n%p==0:n//=p;a+=1
 return a if n==1 and a else 0
supports=endpoint=0;hits=[]
for p in range(389,770):
 if not isp[p]:continue
 hi=z+(c*z-1)//(p-z)
 for q in range(p+1,hi+1):
  if not isp[q]:continue
  G=c*p*q-z*(p-1)*(q-1);assert G>0
  C0=(p-1)*(q-1)+c; assert c*p*p>C0 and c*q*q>C0
  supports+=1
  for p0,q0 in ((p,q),(q,p)):
   x=p0;a=1
   while G*x<2*c*q0:
    endpoint+=1
    s=G*x-c*q0;n=c*p0*x-C0
    if s>0 and n%s==0:
     y=n//s;b=expo(y,q0)
     if b:
      T=x*y
      assert z*T-c*sig(p0,a)*sig(q0,b)==1
      hits.append((p0,a,q0,b,T))
    x*=p0;a+=1
print('maxq used envelope',maxq,'supports',supports,'one-height checks',endpoint,'hits',hits)
assert hits == [(547,1,1291,1,706177)]
