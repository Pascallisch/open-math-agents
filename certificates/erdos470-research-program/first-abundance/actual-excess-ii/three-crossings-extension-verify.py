#!/usr/bin/env python3
"""Independent structural replay of bounded extension, with all frontier nodes."""
import json
from fractions import Fraction
from pathlib import Path
from sympy import isprime
P=Path(__file__).parent
source=json.loads((P/'three-crossings-residual-tree.json').read_text()); data=json.loads((P/'three-crossings-extension.json').read_text())
nodes=data['nodes']; rows={r['p']:r for r in source}
def sig(s,a): return sum(s**i for i in range(a+1))
def frac(x): return Fraction(*map(int,x))
expected=[]
for row in source:
 for branch in row['branches']:
  for child in branch.get('children',[]):
   assert child['status']=='OPEN'
   expected.append((row['p'],[[row['first_base'],branch['first_exponent']],[branch['forced_base'],child['exponent']]],frac(child['residual'])))
assert len(expected)==len(data['roots'])==45
seen=set(); stack=[]
for i,(p,path,r) in zip(data['roots'],expected):
 n=nodes[i]; assert (n['p'],n['path'],frac(n['residual']))==(p,path,r); stack.append(i)
while stack:
 i=stack.pop(); assert i not in seen; seen.add(i); n=nodes[i]; row=rows[n['p']]; L=int(row['L']); r=frac(n['residual']); path=n['path']; st=n['status']
 if st=='EXPANDED':
  t=n['witness']; assert t<2**64 and isprime(t) and r.denominator%t==0
  assert t not in {row['p'],row['q']} | {s for s,a in path}
  b=2
  for j in n['children']:
   assert sig(t,b)<=L; child=nodes[j]; rr=r*Fraction(t**b,sig(t,b))
   assert child['p']==n['p'] and child['path']==path+[[t,b]] and frac(child['residual'])==rr
   stack.append(j); b+=2
  assert sig(t,b)>L
 elif st=='CLOSED: forbidden denominator base':
  t=n['witness']; assert t in {row['p'],row['q']} | {s for s,a in path} and r.denominator%t==0
 elif st=='CLOSED: forced square exceeds bound':
  t=n['witness']; assert t<2**64 and isprime(t) and r.denominator%t==0 and sig(t,2)>L
 elif st=='CLOSED: residual below 1': assert r<1
 elif st=='CANDIDATE: residual equals 1': assert r==1
 else: assert st in ('OPEN: unprocessed','OPEN: no certified factor','OPEN: depth limit') and r>1
assert len(seen)==len(nodes)
print('PASS: all roots retained, full exponent menus and every terminal node verified:',len(nodes),'nodes')
