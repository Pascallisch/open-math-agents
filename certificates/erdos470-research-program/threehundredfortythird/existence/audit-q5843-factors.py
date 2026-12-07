import json,math,pathlib
from collections import Counter
P=pathlib.Path(__file__).resolve().parent.parent/'incoming/thing2/q5843'
rows=json.loads((P/'erdos470-thing2-b1-second-prime-tail-factors.json').read_text())
cert={}
for n in range(1,8):
 for p,w in json.loads((P/f'erdos470-thing2-b1-second-prime-tail-witnesses-{n}.json').read_text()):
  if int(p) in cert: assert cert[int(p)]==w
  cert[int(p)]=w
verified={2}
def prove(p):
 if p in verified:return
 assert p>=3 and p%2
 data=cert[p]; F=1; used=set()
 for q,e,a in data:
  q=int(q);a=int(a);assert q not in used and q<p and isinstance(e,int) and e>0
  used.add(q);prove(q);F*=q**e
  assert pow(a,p-1,p)==1 and math.gcd(pow(a,(p-1)//q,p)-1,p)==1
 assert (p-1)%F==0 and F*F>p
 verified.add(p)
seen=set(); cnt=0; candidate=[]
for row in rows:
 q,r=row['q'],row['r'];assert q==5843 and (q,r) not in seen;seen.add((q,r))
 t=597415*q*r;s=597312*(q+1)*(r+1);d=t-s;assert d>0 and math.gcd(t,s)==1
 K=t*s+d;fac=Counter(map(int,row['factors']));assert math.prod(p**e for p,e in fac.items())==K
 ds=[1]
 for p,e in fac.items():
  prove(p);ds=[v*p**j for v in ds for j in range(e+1) if (v*p**j)**2<K]
 for f in ds:
  cnt+=1;g=K//f
  if (f+s)%d or (g+s)%d:continue
  u=(f+s)//d;v=(g+s)//d
  if r<u<v and u%2 and v%2 and 3*t*u*v>3*10**32:
   candidate.append((r,u,v))
assert len(rows)==635 and cnt==4939 and not candidate
print('rows',len(rows),'smaller divisors',cnt,'certified primes',len(verified),'terminal pairs',len(candidate))
