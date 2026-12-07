"""Elementary certificate replay and exact residual control; no sympy needed."""
import json
from math import gcd,isqrt,prod
from pathlib import Path
cert=json.loads(Path(__file__).with_name('terra-small-residue-primes.json').read_text())
seen=set()
def verify_prime(n):
 if n in seen:return
 if n<10000:
  assert n>=2 and all(n%d for d in range(2,isqrt(n)+1))
 else:
  row=cert[str(n)];f={int(q):e for q,e in row['factors'].items()}
  assert prod(q**e for q,e in f.items())==n-1
  for q in f:
   verify_prime(q);a=row['witnesses'][str(q)]
   assert pow(a,n-1,n)==1 and gcd(pow(a,(n-1)//q,n)-1,n)==1
 seen.add(n)
for n in (317,631,2901850308336319,1941470128307060917081169111587):verify_prime(n)
g=317**4*631
b=104*sum(317**i for i in range(5))*632
c=105*g
r=2901850308336319;s=1941470128307060917081169111587
assert (g,b,c)==(6371862685351,665824307482048,669045581961855)
assert gcd(c,b)==gcd(c,158)==gcd(b,157)==1
assert s==c*r-158 and (c*r-1)%b==0
bp=b*(s+1);cp=c*s;k=(c*r-1)//b
assert gcd(cp,bp)==gcd(r,g*s)==1
assert r<bp and (-157*pow(cp,-1,bp))%bp==r
assert (cp*r+157)//bp==k and (cp*r+157)%bp==0
assert k-(r+1)==14039223617133
q=g*s*r;sig=(b//104)*(s+1)*(r+1)
f=104*sig-105*q-157;e=624*sig-630*q
assert f==bp*(r+1-k)<-157 and e==942+6*f<0
print('Certified prime r:',r,'and s:',s)
print('Q:',q)
print('N:',315*q)
print('sigma(Q):',sig)
print('forced modulus Bprime:',bp)
print('least residue:',r,'formal output:',k,'actual output:',r+1)
print('F:',f)
print('actual excess:',e,'(deficient)')
