"""Independent local factor/prime certificate verifier; does not run the wheel."""
import json, math, pathlib
from collections import Counter
P=pathlib.Path(__file__).resolve().parent/'q5813'
prefix='erdos470-thing2-b1-second-prime-tail-'
rows=json.loads((P/(prefix+'factors.json')).read_text()); assert len(rows)==4500
cert={}; files=sorted(P.glob(prefix+'witnesses-*.json')); assert files
for path in files:
 for p,w in json.loads(path.read_text()):
  p=int(p)
  if p in cert: assert cert[p]==w
  cert[p]=w
verified={2}
def prove(p):
 if p in verified:return
 assert p>=3 and p%2
 F=1;used=set()
 for q,e,a in cert[p]:
  q=int(q);a=int(a);assert q not in used and 2<=q<p and isinstance(e,int) and e>0
  used.add(q);prove(q);F*=q**e
  assert pow(a,p-1,p)==1 and math.gcd(pow(a,(p-1)//q,p)-1,p)==1
 assert (p-1)%F==0 and F*F>p
 verified.add(p)
seen=set(); count=0; pairs=[]
for row in rows:
 q,r=row['q'],row['r'];assert q==5813 and (q,r) not in seen;seen.add((q,r))
 t=597415*q*r;s=597312*(q+1)*(r+1);d=t-s;assert d>0 and math.gcd(t,s)==1
 K=t*s+d; fac=Counter(map(int,row['factors']));assert math.prod(p**e for p,e in fac.items())==K
 ds=[1]
 for p,e in fac.items():
  prove(p);ds=[v*p**j for v in ds for j in range(e+1) if (v*p**j)**2<K]
 for f in ds:
  count+=1;g=K//f
  if (f+s)%d or (g+s)%d:continue
  u=(f+s)//d;v=(g+s)//d
  if r<u<v and u%2 and v%2 and 3*t*u*v>3*10**32:pairs.append((r,u,v))
assert not pairs
print('rows',len(rows),'smaller divisors',count,'certified primes',len(verified),'terminal pairs',len(pairs),'witness files',len(files))
