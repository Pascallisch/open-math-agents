#!/usr/bin/env python3
"""Thing 2: exact boundary multiplicities and a full outbound exporter."""
from math import gcd,prod
P=[3,181,313]
blocks={p:p*p+p+1 for p in P}
R=prod(p*p for p in P)
B=R//gcd(R,prod(blocks.values()))
assert B==313**2
edges=[(181,3),(313,3),(313,181),(313,181)]
for p in P:assert blocks[p]%prod(t for s,t in edges if s==p)==0
assert all(sum(t==p for s,t in edges)==(0 if p==313 else 2) for p in P)
for q,h in [(181,200),(313,320),(181,320)]:
 I={p for p in P if q<=p<=h}
 internal=[(s,t) for s,t in edges if s in I and t in I]
 incoming=[(s,t) for s,t in edges if s not in I and t in I]
 outgoing=[(s,t) for s,t in edges if s in I and t not in I]
 d=2*len(I)-len(internal)
 local_def=2 if 313 in I else 0
 assert d==local_def+len(incoming)
 assert d==len(outgoing)+sum(2-sum(s==p for s,t in edges) for p in I)
 quot={p:blocks[p]//prod(t for s,t in internal if s==p) for p in I}
 exporters={p:prod(t for s,t in outgoing if s==p) for p in I if sum(s==p for s,t in internal)==2 and any(s==p for s,t in outgoing)}
 print((q,h),'local d',d,'localized global defect',local_def,'incoming',incoming,'outgoing',outgoing,'full exporters',exporters,'quotients',quot)

from math import isqrt
p=327923; r=181
assert all(p%d for d in range(2,isqrt(p)+1))
assert p>r*r+r+1 and (p*p+p+1)%(r*r)==0
R=(p*r)**2
assert R//gcd(R,(p*p+p+1)*(r*r+r+1))==p*p
print('distant repeated supplier',p,'target',r,'ratio floor',p//r)
