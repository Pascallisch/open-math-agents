from pathlib import Path
from math import gcd,isqrt,prod
from itertools import product
from collections import Counter
import ast,sympy as s
src=Path('../../threehundredtwentyfirst/incoming/duet/e6_1e7.out')
rows=[ast.literal_eval(x[9:]) for x in src.read_text().splitlines() if x.startswith('FACTORED ')]
assert len(rows)==len(set(rows))==1370
sur=[];reject=0
for _,m,p,E in rows:
 S=int(s.divisor_sigma(m*m));d=2*m*m-S;A=S*(p+1);c=d*p-S
 assert d>0 and c>0 and E==6
 if 6%gcd(A,c):reject+=1
 elif m%5:sur.append((m,p))
assert reject==1046 and len(rows)-reject-len(sur)==322
assert sur==[(2352987,9007),(4248153,11527)]
def prime64(n):
 if n<2:return False
 for p in (2,3,5,7,11,13,17,19,23,29,31,37):
  if n%p==0:return n==p
 d=n-1;r=0
 while d%2==0:r+=1;d//=2
 for a in (2,325,9375,28178,450775,9780504,1795265022):
  a%=n
  if not a:continue
  x=pow(a,d,n)
  if x in (1,n-1):continue
  for _ in range(r-1):
   x=x*x%n
   if x==n-1:break
  else:return False
 return True
def lucas(n,a,fac):
 assert prod(p**e for p,e in fac)==n-1
 assert all((p>2**64 and p==5850610519540410254680997) or (p<2**64 and prime64(p)) for p,e in fac)
 assert pow(a,n-1,n)==1 and all(gcd(pow(a,(n-1)//p,n)-1,n)==1 for p,e in fac)
lucas(5850610519540410254680997,2,[(2,2),(419,1),(10093,1),(12905407,1),(26800024721,1)])
lucas(573359830914960204958737707,2,[(2,1),(7,2),(5850610519540410254680997,1)])
blocks=[(2352987,9007,[139,3467,573359830914960204958737707]),(4248153,11527,[23,43,53,9129213557,10048127100772290143])]
for m,p,fac in blocks:
 S=int(s.divisor_sigma(m*m));d=2*m*m-S;A=S*(p+1);c=d*p-S;g=gcd(A,c);assert g in (2,6)
 a=A//g;b=c//g;T=a*a+b*(a-6//g)
 assert prod(fac)==T and all(z==573359830914960204958737707 or (z<2**64 and prime64(z)) for z in fac)
 div=[prod(z for z,bit in zip(fac,bits) if bit) for bits in product((0,1),repeat=len(fac))]
 small=[z for z in div if z*z<T]; assert all((z+a)%b for z in small)
 print('5-free closure',m,p,'T',T,'factors',fac,'checked small divisors',len(small),'target',(-a)%b)
print('all 1370 windows: gcd impossible',reject,'semiperfect if equality',322,'5-free fully certified',len(sur))
