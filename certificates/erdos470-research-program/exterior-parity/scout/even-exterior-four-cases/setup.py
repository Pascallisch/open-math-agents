from fractions import Fraction as F
from math import gcd
from pathlib import Path
import shutil
P=(3,11,13,23,29,31); base=(12,4,6,4,4,6);S=10**18
for E,d in [(6,3),(6,93),(18,31),(18,62031)]:
 dst=Path(f'e{E}d{d}');dst.mkdir(exist_ok=True)
 for fname in ('refine.py','resolve.py'):shutil.copy(fname,dst/fname)
 for p,e0 in zip(P,base):
  vals=[]
  if p!=11:e0+= (e0%2!=int(d%p==0))
  for e in range(e0,200,2):
   tail=p!=11 and p**(e+1)>=10**25
   if p==11 and e!=4:break
   sigma=sum(p**i for i in range(e+1)); pp=p**e
   lo=F(sigma,pp);hi=F(p,p-1) if tail else lo
   g=gcd(sigma,3**2*11*13*23*29*31)
   if tail or g in (1,3,9):vals.append((e,int(tail),lo.numerator*S//lo.denominator,(hi.numerator*S+hi.denominator-1)//hi.denominator,g))
   if tail:break
  with open(dst/f'{p}.txt','w') as f:
   for row in vals:print(*row,file=f)
 print(E,d,'bins',*[sum(1 for _ in open(dst/f'{p}.txt')) for p in P])
