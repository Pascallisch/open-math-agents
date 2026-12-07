from math import gcd,isqrt
from pathlib import Path
import json
from sympy import isprime
P=Path(__file__).resolve().parent.parent
for q,num in ((5801,2000),(5807,128)):
 keys=json.loads((P/f'incoming/thing2/q{q}-decoded/split-{q}-actual-{num}.json').read_text())
 assert len(keys)==len(set(keys))==({5801:1998,5807:128}[q])
 inactive=[];empty=[]
 for r in keys:
  assert isprime(r) and r>q and all((r+1)%p for p in (5,7,13))
  t=597415*q*r;s=597312*(q+1)*(r+1);d=t-s;assert d>0 and gcd(t,s)==1
  u=max(r+1,s//d+1)|1
  K=t*s+d
  hi=(s-d+isqrt(K+d*d))//d;hi-=1-hi%2
  def height(v):return 3*t*v*(s*(v+1)+1)>3*10**32*(d*v-s)
  if u>hi or not height(u):inactive.append(r);continue
  if not height(hi):
   lo,h=u,hi
   while h-lo>1:
    m=(lo+h)//2
    if height(m):lo=m
    else:h=m
   hi=lo-(1-lo%2)
  def num(v):return v*(s*(v+1)+1)
  l=max((3*10**32)//(3*t)+1,-(-num(hi)//(d*hi-s)))
  h=num(u)//(d*u-s); mod=4*s
  if l+(pow(t,-1,mod)-l)%mod>h:empty.append(r)
 print(q,'keys',len(keys),'not active',len(inactive),'empty product',len(empty),'inactive_examples',inactive[:3],'empty_examples',empty[:3])
 assert not inactive and not empty
