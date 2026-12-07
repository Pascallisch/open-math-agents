#!/usr/bin/env python3
"""Thing 2: exact n=1 raw support covers all allowed scaled physical witnesses."""
import sys,itertools
from math import isqrt
from collections import defaultdict
def divs(n):
 a=[d for d in range(1,isqrt(n)+1) if n%d==0]
 return a+[n//d for d in reversed(a) if d*d!=n]
def atoms(coins,E):
 A={0:()}
 for d in coins:
  if d>E:break
  for x,w in list(A.items()):
   if x+d<=E:A.setdefault(x+d,w+(d,))
 return A
def one(N,E,K,p,q,r):
 T=(p,q,r); U=atoms(divs(K),E); z=sorted(U)
 C={}
 ubits=sum(1<<j for j in z)
 mask=(1<<(E+1))-1
 for x,y in itertools.combinations(T,2):
  F=x+y
  potential=0
  for b in z[1:]:
   if F*b>E:break
   potential|=(ubits<<(F*b))&mask
  raw=potential.to_bytes((E+8)//8,'little')
  for h in [p*q,p*r,q*r]:
   rem=None
   for k in z[1:]:
    e=E-h*k
    if e<F:break
    if raw[e//8]>>(e%8)&1:
     rem=(k,e)
     break
   if rem:
    k,e=rem
    B=next(b for b in z[1:] if e-F*b in U)
    j=e-F*B
    coin=tuple(x*a for a in U[B])+tuple(y*a for a in U[B])+tuple(h*a for a in U[k])+U[j]
    assert len(coin)==len(set(coin)) and all(d<N and N%d==0 for d in coin) and sum(coin)==E
    return coin,C
 return (),{(x,y,h):'no hit' for x,y in itertools.combinations(T,2) for h in [p*q,p*r,q*r]}
Nsets=defaultdict(list); failing=[]; passing=0
for ln in sys.stdin:
 N,E,K,p,q,r,mass=map(int,ln.split())
 D=divs(N)
 assert sum(D)==2*N+E and mass==sum(divs(K))*(1+p+q+r)<E
 assert all(sum(divs(N//s))<2*(N//s) for s in D[1:] if len(divs(s))==2)
 w,C=one(N,E,K,p,q,r)
 Nsets[N].append((K,p,q,r,bool(w)))
 if w:
  passing+=1
  if '--witnesses' in sys.argv:print('witness',N,E,K,p,q,r,mass,*sorted(w))
  if passing==1:print('first passing',N,E,K,p,q,r,mass,'coins',sorted(w))
 else:
  failing.append((N,E,K,p,q,r,mass,C))
  if len(failing)==1:
   literal=atoms(D[:-1],E).get(E)
   print('first failing',N,E,K,p,q,r,mass, 'candidate lists',C,'physical',literal)
print('tested',len(Nsets),'integers',passing+len(failing),'splits',passing,'pass',len(failing),'fail')
univ=[(N,r) for N,r in Nsets.items() if not any(x[-1] for x in r)]
print('first N for which all its mass-failure splits fail',univ[:3], 'total',len(univ))
