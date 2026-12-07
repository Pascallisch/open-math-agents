#!/usr/bin/env python3
"""Bounded breadth-first extension, only certified small denominator factors."""
import json
from collections import deque
from fractions import Fraction
from pathlib import Path
from sympy import isprime, primerange, factorint
P=Path(__file__).parent
base=json.loads((P/'three-crossings-residual-tree.json').read_text())
primes=list(primerange(2,5001)); limit=600; max_depth=8

def sig(s,a): return (s**(a+1)-1)//(s-1)
def factors(n, deep=False):
 out=[]; k=n
 for p in primes:
  if p*p>k: break
  if k%p==0:
   out.append(p)
   while k%p==0: k//=p
 if k>1 and k<2**64 and isprime(k): out.append(k)
 elif k>1 and deep:
  for t in factorint(k,limit=10000):
   if t<2**64 and isprime(t): out.append(int(t))
 return sorted(set(out))

def add(nodes,row,path,r):
 node={'p':row['p'],'path':path,'residual':[str(r.numerator),str(r.denominator)],'status':'OPEN: unprocessed'}
 nodes.append(node); return len(nodes)-1

nodes=[]; roots=[]; q=deque(); rows={r['p']:r for r in base}
for row in base:
 for branch in row['branches']:
  for child in branch.get('children',[]):
   assert child['status']=='OPEN'
   path=[[row['first_base'],branch['first_exponent']],[branch['forced_base'],child['exponent']]]
   root=add(nodes,row,path,Fraction(*map(int,child['residual']))); roots.append(root)
   if row['p']==3581: q.append(root)
# Deliberately prioritize only p=3581; all other previously open leaves remain recorded.
processed=0
while q and processed<limit:
 i=q.popleft(); n=nodes[i]; row=rows[n['p']]; L=int(row['L']); r=Fraction(*map(int,n['residual'])); used={x[0] for x in n['path']}
 processed+=1
 forbidden=used|{row['p'],row['q']}
 bad=next((t for t in sorted(forbidden) if r.denominator%t==0),None)
 if bad is not None:
  n.update(status='CLOSED: forbidden denominator base',witness=bad); continue
 fs=factors(r.denominator, len(n['path'])<=3)
 if not fs: n['status']='OPEN: no certified factor'; continue
 too_large=[t for t in fs if sig(t,2)>L]
 if too_large:
  n.update(status='CLOSED: forced square exceeds bound',witness=max(too_large)); continue
 if len(n['path'])>=max_depth:
  n.update(status='OPEN: depth limit',witness=max(fs)); continue
 t=max(fs); n.update(status='EXPANDED',witness=t,children=[])
 a=2
 while sig(t,a)<=L:
  rr=r*Fraction(t**a,sig(t,a)); j=add(nodes,row,n['path']+[[t,a]],rr)
  n['children'].append(j)
  if rr<1: nodes[j]['status']='CLOSED: residual below 1'
  elif rr==1: nodes[j]['status']='CANDIDATE: residual equals 1'
  else: q.append(j)
  a+=2
out={'factor_trial_bound':5000,'shallow_factorint_limit':10000,'node_processing_limit':limit,'max_path_blocks':max_depth,'processed':processed,'scope':'p=3581 only; other rows retained unprocessed','roots':roots,'nodes':nodes}
(P/'three-crossings-extension.json').write_text(json.dumps(out,indent=2)+'\n')
from collections import Counter
for p in rows:
 print(p,Counter(n['status'] for n in nodes if n['p']==p))
print('processed',processed,'nodes',len(nodes))
