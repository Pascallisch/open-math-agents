from bisect import bisect_right
from fractions import Fraction
D=(1,3,5,9,15,25,45,75,225)
V={0:()}
for d in D:
 for n,C in list(V.items()):V.setdefault(n+d,C+(d,))
assert len(V)==326 and all(n in V for n in range(68,111))
for r in (29,31,37,41,43):
 H={}
 for a,ca in V.items():
  for b,cb in V.items():H.setdefault(a+r*b,ca+tuple(r*d for d in cb))
 assert all(n in H for n in range(68,100*r+1))
 hd=sorted(n for n in H if n<=100*r)
 assert hd[0]==0 and hd[-1]==100*r and max(b-a for a,b in zip(hd,hd[1:]))==2
 def raw(n,k):
  assert 68<=n<=100*r*157**k
  if k==0:return H[n]
  z=157**k
  i=bisect_right(hd,min(100*r,(n-68)//z))-1
  d=hd[i];rem=n-z*d
  assert 68<=rem<=100*r*157**(k-1)
  return raw(rem,k-1)+tuple(z*v for v in H[d])
 for k in (1,2,3):
  B=157**k;U=100*r*B
  assert U-68>=68*r*r
  for h in (1,2,3,4,5,6):
   levels=list(range((h-1)%2,h,2));C=sum(r**(e+1) for e in levels)
   G=68 if h%2 else 68*(r+1)
   assert 100*B*C-G>=99*B*C
   for target in (G,G+1,(G+100*B*C)//2,100*B*C-1,100*B*C):
    coins=[];n=target
    if h%2==0:
     d=68+(target-68)%r
     coins.extend(V[d]);n=(target-d)//r
     scales=[r**(e-1) for e in levels]
    else:scales=[r**e for e in levels]
    for i in range(len(scales)-1,-1,-1):
     z=scales[i]; prev=U*sum(scales[:i])
     if i==0:
      assert 68<=n<=U
      v=n;n=0
     elif n==0 or 68<=n<=prev:
      v=0
     else:
      v=n//z
      if 68<=v<=U and n==v*z:n=0
      else:
       lo=max(68,(n-prev+z-1)//z)
       hi=min(U,(n-68)//z)
       assert lo<=hi
       v=lo;n-=v*z
     if v:
      e=levels[i]
      coins.extend(d*r**e for d in raw(v,k))
    assert n==0 and sum(coins)==target and len(coins)==len(set(coins))
    assert all(225*r**h*B%d==0 for d in coins)
 print('r',r,'max H gap 2 and wide-bank sample reconstructions passed')
ratio=Fraction(68*30,157*29**2)*Fraction(25,24)*Fraction(450,403)
assert ratio<Fraction(3,100)
print('largest lower endpoint cost bound:',ratio,'< 3/100')
print('wide bank, both parities, literal allocations passed')
def isprime(n):
 return n>=2 and all(n%d for d in range(2,int(n**.5)+1))
rows=[]
for r in [n for n in range(7,152) if isprime(n)]+[163,173,179]:
 H={a+r*b for a in V for b in V}; U=100*r
 missing=[v for v in range(U+1) if v not in H]
 g=max(missing,default=-1)+1
 H0=sorted(v for v in H if v<=U)
 assert H0[0]==0 and H0[-1]==U
 assert max(b-a for a,b in zip(H0,H0[1:]))<=2
 assert all(n in H for n in range(g,U+1))
 reps=[min((v for v in V if v%r==j),default=None) for j in range(r)]
 assert None not in reps
 M=max(reps);B=157**2
 assert U-g+1>=314 and U*B-g+1>=g*r*r
 rat=max(Fraction(g,B*r),Fraction(r*g+M,B*r*r))*Fraction(25,24)*Fraction(450,403)
 assert rat<Fraction(3,100)
 rows.append((r,g,M,rat))
worst=max(rows,key=lambda z:z[3])
print('36-base square-core extension checked; worst r,g,M,ratio:',worst)
