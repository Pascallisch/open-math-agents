from math import gcd,isqrt
from hashlib import sha256
import json
T=597415;S=597312;H=3*10**32
def allowed(p):return all(p%k!=k-1 for k in (5,7,13))
def prime(n):return n>1 and all(n%d for d in range(2,isqrt(n)+1))
def ceiling(t,s):
 def ok(z):return t*z**3<=s*(z+1)**3+1
 lo,hi=1,2
 while ok(hi):lo,hi=hi,2*hi
 while hi-lo>1:
  m=(hi+lo)//2
  if ok(m):lo=m
  else:hi=m
 assert ok(lo) and not ok(lo+1)
 return lo
out=[]
for q in (5801,5807):
 assert prime(q) and allowed(q)
 t0=T*q;s0=S*(q+1);assert t0>s0 and gcd(t0,s0)==1
 cap=ceiling(t0,s0);rlo=max(q+2,s0//(t0-s0)+1)
 sieve=bytearray(b'\1')*(cap+1);sieve[:2]=b'\0\0'
 for p in range(2,isqrt(cap)+1):
  if sieve[p]:sieve[p*p::p]=b'\0'*((cap-p*p)//p+1)
 n=[0]*5;active=[];hi_active=[]
 for r in range(q+2,cap+1,2):
  if not sieve[r] or not allowed(r):continue
  n[0]+=1
  t=t0*r;s=s0*(r+1);d=t-s
  if d<=0 or gcd(t,s)!=1:continue
  n[1]+=1
  u=max(r+1,s//d+1);x=d*u-s;K=t*s+d
  if x*(x+2*d)>K:continue
  n[2]+=1
  u|=1;x=d*u-s
  if x*(x+2*d)>K:continue
  n[3]+=1
  z=3*t*u*(s*(u+1)+1)
  if z<=H*x:continue
  n[4]+=1;active.append(r)
  if z>10**33*x:hi_active.append(r)
 digest=lambda a:sha256(('\n'.join(map(str,a))+'\n').encode()).hexdigest()
 out.append(dict(q=q,t0=t0,s0=s0,deficit=t0-s0,rlo_integer=rlo,rmax_integer=cap,counts=dict(eligible_prime=n[0],deficient_coprime=n[1],ordered_integer=n[2],ordered_odd=n[3],active_low=n[4],active_high=len(hi_active)),active_low_sha256=digest(active),active_high_sha256=digest(hi_active),min_active=min(active,default=None),max_active=max(active,default=None)))
 print(json.dumps(out[-1]),flush=True)
open('existence/two-q-window-census.json','w').write(json.dumps(out,indent=2)+'\n')
