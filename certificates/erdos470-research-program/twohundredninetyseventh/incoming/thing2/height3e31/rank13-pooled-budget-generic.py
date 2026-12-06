from fractions import Fraction as F
from itertools import product
from math import isqrt,prod
import sys
cap=int(sys.argv[1]) if len(sys.argv)>1 else 239
bound=int(sys.argv[2]) if len(sys.argv)>2 else 3*10**23
P=[p for p in range(101,cap+1,2) if all(p%d for d in range(3,isqrt(p)+1,2))]
def pool(e):
 R=[]
 for k in e:
  R.append((k,1))
  while len(R)>1 and R[-2][0]*R[-1][1]<R[-1][0]*R[-2][1]:
   z,w=R.pop();x,y=R.pop();R.append((z+x,w+y))
 return R
def value(a,e,p):
 T=105*13**a;S=208*13**a-16;D=2*T-S
 if D*p<=S:return None
 B=sum(e[1:])
 return T*p**e[0]*prod(F(k*B*S*(p+1),w*(D*p-S))**w for w,k in pool(e[1:]))
def minvalue(a,e):
 return min((v,p) for p in P if (v:=value(a,e,p)) is not None)

def compositions(total,length):
 if length==1:
  yield (total,)
  return
 for x in range(1,total-length+2):
  for t in compositions(total-x,length-1):yield (x,)+t
a=2
while minvalue(a,(1,1,1,1,1))[0]<bound:
 R=0
 while minvalue(a,(1+R,1,1,1,1))[0]<bound:
  for e in compositions(5+R,5):
   v,p=minvalue(a,e)
   print('needs' if v<bound else 'omits',a,''.join(map(str,e)),int(v),p)
  R+=1
 a+=2
