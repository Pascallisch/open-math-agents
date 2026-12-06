from math import isqrt,prod,gcd
from itertools import product

def prime_small(p):return p>=2 and all(p%d for d in range(2,isqrt(p)+1))
def prime64(n):
 if n<2:return False
 for p in (2,3,5,7,11,13,17,19,23,29,31,37):
  if n%p==0:return n==p
 d=n-1;t=0
 while d%2==0:t+=1;d//=2
 for a in (2,325,9375,28178,450775,9780504,1795265022):
  a%=n
  if not a:continue
  z=pow(a,d,n)
  if z in (1,n-1):continue
  for _ in range(t-1):
   z=z*z%n
   if z==n-1:break
  else:return False
 return True
P=[p for p in range(101,15000,2) if prime_small(p) and all(p%v!=v-1 for v in (5,7,13))];x=169**3
first=[];pairs=[]
def cap(p):
 def ok(q):return 104*(p+1)*(q+1)**4>105*p*q**4
 l,h=1,2
 while ok(h):h*=2
 while h-l>1:
  z=(h+l)//2
  if ok(z):l=z
  else:h=z
 return l
for p in P:
 if p>211:break
 K=104*(p+1)-105*p
 if K>0:first.append((p,x*K-8*(p+1)));continue
 if K==0:raise AssertionError('zero first saturation gap')
 hi=cap(p)
 for q in P:
  if q<=p:continue
  if q>hi:break
  K=104*(p+1)*(q+1)-105*p*q
  if K>0:pairs.append((p,q,x*K-8*(p+1)*(q+1)))
  elif K==0:raise AssertionError('zero second saturation gap')
assert max(cap(p) for p in P if 107<=p<=211)==14977
assert first==[(101,14479611)] and len(pairs)==551 and min(x[2] for x in pairs)>0
print('early first',first,'second',len(pairs),'minimum',min(pairs,key=lambda z:z[2]))
p,q,r=113,1321,471391;assert all(prime_small(z) for z in (p,q,r));P3=p*q*r;Q3=(p+1)*(q+1)*(r+1);M=105*x*P3;S=(208*x-16)*Q3
assert M%3==S%6==0 and (2*M-S)%6==0 and gcd(M,S)==3
t=M//3;s=S//6;D=(2*M-S)//6;R=t*s+D
fac=[41,67,31084207249,1654942680097338759893543]
assert prod(fac)==R and all(prime64(v) for v in fac[:3])
n=fac[-1];divs=[2,7,1483151,79702060973915803]
assert n-1==prod(divs) and all(prime64(v) for v in divs)
assert pow(5,n-1,n)==1 and all(gcd(pow(5,(n-1)//v,n)-1,n)==1 for v in divs)
small=sorted(prod(v for v,b in zip(fac,bits) if b) for bits in product((0,1),repeat=4));small=[v for v in small if v*v<R]
assert len(small)==8 and all((v+s)%D for v in small)
print('exception',p,q,r,'M',M,'S',S,'D',D,'R',R,'required',(-s)%D,'residues',[v%D for v in small])
