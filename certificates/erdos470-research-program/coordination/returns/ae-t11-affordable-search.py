#!/usr/bin/env python3
"""Thing 2: find first actual mass-failure split needing several reserve coins."""
from itertools import combinations
import sys
exec(open('ae-t9-exact.py').read().split('Nsets=')[0])
for ln in sys.stdin:
 N,E,K,p,q,r,mass=map(int,ln.split()); H=[p*q,p*r,q*r]
 D=divs(K);A=atoms(D,E)
 hits=[];R={}
 for x,y in combinations([p,q,r],2):
  F=x+y
  for h in H:
   afford=[d for d in D if h*d+F<=E]
   found=[(h,d,b,E-h*d-F*b) for d in afford for b in A if b>0 and E-h*d-F*b in A]
   R[x,y,h]=(afford,len(found))
   hits.extend(found)
 if hits:continue
 w,C=one(N,E,K,p,q,r)
 if w:
  print('first multi-coin-only split',N,E,K,p,q,r,mass,'witness',sorted(w),'windows',R,flush=True)
  break
else:print('none')
