"""Audit named predecessor/pigeonhole controls, not a broad first-crossing scan."""
from math import isqrt
def divs(n):
 out=[]
 for d in range(1,isqrt(n)+1):
  if n%d==0:out.append(d);out.extend([n//d] if d*d!=n else [])
 return sorted(out)
def prime(p):return p>1 and len(divs(p))==2
def sums(d,L):
 b=1; mask=(1<<(L+1))-1
 for x in d:
  if x<=L:b=(b|(b<<x))&mask
 return b
def row(n,p,E):
 m=n//p; h=n
 while h%p==0:h//=p
 t=E//p;a=sums(divs(m)[:-1],t); b=sums(divs(h),E)
 aa=a.to_bytes((t//8)+1,'little');bb=b.to_bytes((E//8)+1,'little')
 bc=hits=0
 for i,k in enumerate(range(E,E-p*t-1,-p)):
  if (bb[k//8]>>(k%8))&1:
   bc+=1
   hits+=(aa[i//8]>>(i%8))&1
 return a.bit_count(),bc,t+1,a.bit_count()+bc-(t+1),hits
for n in (70,945,243705,36465*103,124947683175):
 E=sum(divs(n))-2*n; P=[p for p in divs(n) if prime(p)]
 assert E>0 and all(sum(divs(n//p))<2*(n//p) for p in P)
 rows=[(p,row(n,p,E)) for p in P]
 print(n,E,rows)
 if n==70: assert rows[0]==(2,(2,1,3,0,0))
 if n==945: assert rows[0]==(3,(10,3,11,2,3))
 if n==243705: assert rows[0]==(3,(199,148,347,0,85)) and rows[-1][1][3]>0
B=sums(divs(1155),2304)
assert [v for v in range(0,2305,6) if (B>>v)&1==0]==[1152]
print('1155 verified missing multiple of 6: 1152 only')
