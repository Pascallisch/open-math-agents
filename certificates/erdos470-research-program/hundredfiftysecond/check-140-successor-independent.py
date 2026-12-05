# Integer polynomial division and direct finite-field evaluation; no dependencies.
from functools import lru_cache
@lru_cache(None)
def phi(n):
 a=[-1]+[0]*(n-1)+[1]
 for d in range(1,n):
  if n%d:continue
  b=phi(d); q=[0]*(len(a)-len(b)+1)
  for k in range(len(q)-1,-1,-1):
   q[k]=a[k+len(b)-1]
   for j in range(len(b)):a[k+j]-=q[k]*b[j]
  assert all(x==0 for x in a)
  a=q
 return a
def ev(a,x,p):
 y=0
 for c in reversed(a):y=(y*x+c)%p
 return y
def chi(a,p):
 if a==0:return 0
 return 1 if pow(a,(p-1)//2,p)==1 else -1
pair={(i,j) for i in range(1,89) for j in range(1,97)}
counts=[]
for w in (5,7,10,14,20,28,35,70,140):
 c=phi(w)
 pair={(i,j) for i,j in pair if (a:=chi(ev(c,i,89),89)) and a==chi(ev(c,j,97),97)}
 counts.append(len(pair))
assert counts==[4168,2081,986,496,308,156,78,24,0]
print('w 5,7,10,14,20,28,35,70,140: survivor counts',counts)
