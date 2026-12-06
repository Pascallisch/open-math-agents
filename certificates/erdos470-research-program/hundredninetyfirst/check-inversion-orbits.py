"""Elementary synthetic controls, not a replacement for the field proof."""
from math import gcd
counts=[0,0]
for n in range(3,201):
 G={a for a in range(1,n) if gcd(a,n)==1}
 for s in G:
  D={1}; t=s
  while t!=1:
   D.add(t); t=t*s%n
  f=len(D)
  if n-1 in D:
   assert f%2==0 and pow(s,f//2,n)==n-1
   lift=s if s>1 else s+n
   v=(pow(lift,f)-1)//n
   assert (pow(lift,f)-1)%n==0 and v%(lift-1)==0
   counts[0]+=1
  else:
   reps={}; seen=set()
   for g in G:
    if g in seen: continue
    coset=frozenset(g*h%n for h in D)
    reps[coset]=g; seen.update(coset)
   for C,a in reps.items():
    neg=frozenset(-b%n for b in C)
    assert neg!=C and neg in reps
    b=reps[neg]
    assert b*pow(a,-1,n)%n in {(-h)%n for h in D}
   counts[1]+=1
print('Frobenius contains inversion:',counts[0])
print('Frobenius omits inversion:',counts[1])
