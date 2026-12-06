import sympy as s
from fractions import Fraction as Q
from math import prod
H=3*5**6*7;base=list(map(int,s.divisors(H))); limit=296867
bits=1;mask=(1<<(limit+1))-1;hist=[]
for d in base:hist.append(bits);bits=(bits|(bits<<d))&mask
by=bits.to_bytes((limit//8)+1,'little')
def covered(t):return 0<=t<=limit and bool((by[t//8]>>(t%8))&1)
def decode(t):
 out=[]
 for d,b in zip(base[::-1],hist[::-1]):
  if t>=d and (b>>(t-d))&1:out.append(d);t-=d
 assert t==0;return out
P=[3,7,31,127,8191,131071,524287,2147483647]; ex=[1,1,1,1,3,3,3,3];m=prod((Q(sum(p**i for i in range(e+1)),p**e) for p,e in zip(P,ex)),start=Q(1));T=2**33-1;m/=1-Q(4,3*T)-Q(16,15*T*T)-Q(39062,39061*19530)
rows=[]
for p in s.primerange(3,110):
 if p==5:continue
 for i in (0,1):
  for j in (0,1):
   if p==31 and not i:continue
   J=Q(p*p,p*p-1) if p in (3,7,31) else Q(p,p-1)
   if m*Q(5,4)*J*(Q(31,32) if not i else 1)*(Q(127,128) if not j else 1)<=2:continue
   f={3:1,5:6,7:1};
   if i:f[31]=1
   if j:f[127]=1
   f[p]=2;N=int(prod(q**e for q,e in f.items()));S=int(prod(sum(q**a for a in range(e+1)) for q,e in f.items()));E=S-2*N;assert E>0
   ds=[int(d) for d in s.divisors(N) if H%int(d) and d<=E]; rem=E;chosen=[]
   for d in ds[::-1]:
    if covered(rem):break
    if d<=rem:rem-=d;chosen.append(d)
   if not covered(rem):print('FAIL',p,i,j,rem,flush=True);continue
   chosen+=decode(rem);assert sum(chosen)==E and len(set(chosen))==len(chosen) and all(N%d==0 and d<N for d in chosen)
   print('OK',p,i,j,'N',N,'E',E,'terms',len(chosen),'certificate',','.join(map(str,chosen)),flush=True);rows.append(1)
print('total',len(rows))
