from fractions import Fraction
from functools import lru_cache
DS=(1,3,5,9,15,25,45,75,225)
V={0:()}
for x in DS:
 for n,subset in list(V.items()):V.setdefault(n+x,subset+(x,))
assert len(V)==326 and all(i in V for i in range(12,22)) and all(i in V for i in range(68,111))
for r in (29,31,37,41,43):
 L=68+12*r;U=110+21*r;c=L+156
 assert U-L>=156
 assert Fraction(158*L,157)+Fraction(c,156*157)<15*r-1
 assert Fraction(158*U,157)>22*r
 H={}
 for a in range(68,111):
  for b in range(12,22):H[a+r*b]=V[a]+tuple(r*x for x in V[b])
 assert all(i in H for i in range(L,U+1))
 @lru_cache(None)
 def bounds(k):
  if k==1:return 158*L,158*U
  lo,hi=bounds(k-1)
  return 157*lo+c,157*hi
 def raw(n,k):
  lo,hi=bounds(k);assert lo<=n<=hi
  if k==1:
   for b in range(L,U+1):
    a=n-157*b
    if L<=a<=U:return H[a]+tuple(157*x for x in H[b])
   raise AssertionError('base')
  d=L+(n-L)%157
  assert d in H and (n-d)%157==0
  return H[d]+tuple(157*x for x in raw((n-d)//157,k-1))
 for k in (1,2,3):
  B=157**k;lo,hi=bounds(k)
  assert lo<=(15*r-1)*B and hi>=22*r*B
  for h in (1,2,3,4):
   levels=list(range((h-1)%2,h,2)); C=sum(r**(e+1) for e in levels)
   a=(15*r-1)*B;w=(7*r+1)*B
   assert w>=r*r-1
   for target in (15*B*C,15*B*C+1,(37*B*C)//2,22*B*C-1,22*B*C):
    coins=[];n=target
    if h%2==0:
     d=68+(target-68)%r
     assert d in V
     coins.extend(V[d]);n-=d
    n-=sum(a*r**e for e in levels)
    assert n>=0
    for e in reversed(levels):
     t=min(w,n//r**e);n-=t*r**e
     coins.extend(x*r**e for x in raw(a+t,k))
    assert n==0 and sum(coins)==target and len(coins)==len(set(coins))
    assert all((225*r**h*B)%x==0 for x in coins)
 print('r',r,'raw widths and both parities passed')
print('bank edge and middle controls passed')
