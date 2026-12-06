"""Second exact arithmetic path for the pilot, using a different prime generator."""
from sympy import primerange
from pathlib import Path
from collections import defaultdict
cap=20000000
bases=list(primerange(3,15992))
eligible=defaultdict(list)
primes=[l for l in primerange(317,7996)]
for b in bases:
 for l in primes:
  if l>=b:break
  if (b-1)%l==0:eligible[l].append(b)
P=set(primerange(2,cap+1))
pred={}
for l,bases_at_l in eligible.items():
 for b in bases_at_l:
  for m in range(2,(cap-1)//l+1,2):
   p=m*l+1
   # p cannot divide b-1, since both p and l would divide b-1.
   if p not in P or pow(b,l,p)!=1:continue
   M=(pow(b,l)-1)//((b-1)*l)
   power=0
   while M%p==0:M//=p;power+=1
   assert power>0
   pred[l,b]=('exclude' if M>1 else 'local coherent',p,power,M.bit_length())
   break
  else:pred[l,b]=('pending',)
lines=Path(__file__).with_name('ramified-pilot-20m.out').read_text().splitlines()
given={}
for line in lines[1:]:
 k,*a=line.split()
 assert k in {'exclude','pending'}
 l,b,*rest=map(int,a)
 given[l,b]=(k,*rest)
assert len(given)==len(pred)==574
assert pred==given
assert sum(row[0]=='exclude' for row in pred.values())==281
print('Independent prime enumeration and first-factor stripping: all 574 rows match.')
