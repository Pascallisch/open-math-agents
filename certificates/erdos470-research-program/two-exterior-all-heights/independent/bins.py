from fractions import Fraction as F
from math import gcd
S=10**18; P=[3,11,13,23,29,31]; base=[12,4,6,4,4,6]
for p,e0 in zip(P,base):
 vals=[]
 for e in range(e0,200,2):
  tail=p!=11 and p**(e+1)>=10**25
  if p==11 and e!=4:break
  sigma=sum(p**i for i in range(e+1)); pp=p**e
  lo=F(sigma,pp); hi=F(p,p-1) if tail else lo
  g=gcd(sigma,3**2*11*13*23*29*31)
  if tail or g in (1,3,9):
   vals.append((e,int(tail),lo.numerator*S//lo.denominator,(hi.numerator*S+hi.denominator-1)//hi.denominator,g))
  if tail:break
 print(p,len(vals))
 with open(str(p)+'.txt','w') as f:
  for row in vals:print(*row,file=f)
