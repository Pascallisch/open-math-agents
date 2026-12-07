from math import prod
import json
from fractions import Fraction
from sympy import isprime
from pathlib import Path
A=Fraction(71,41)
files=[str(a)+'-'+str(b) for a in (0,2,4) for b in (0,2,4)]
TREE=json.loads(Path(__file__).with_name('prime-supply-71local-tree-input.json').read_text())
minimum=[]; count={'nodes':0,'valuation':0,'abundance':0,'skips':[]}; reads=set()
def F(p,a):return Fraction(sum(p**i for i in range(a+1)),p**a)
def vp(n,p):
 v=0
 while n%p==0:v+=1;n//=p
 return v
def scan(node,ratio,used,forbidden,path):
 if 'stop' in node:
  if node['stop']=='valuation':
   p=node['p'];reads.add(p);assert ratio.denominator%p==0,(path,p,ratio);assert p in used or p in forbidden,(path,p)
   count['valuation']+=1
  else:
   assert node['stop']=='abundance'
   req=node['mandatory'];assert len(req)==len(set(req))
   for p in req:
    reads.add(p)
    assert isprime(p) and ratio.denominator%p==0 and p not in used and p not in forbidden,(path,p)
   value=prod(used.values())*prod(F(p,2) for p in req)
   assert value>A,(path,value)
   minimum.append((value,path,req));count['abundance']+=1
  return
 p=node['p'];reads.add(p);count['nodes']+=1
 assert isprime(p) and p not in used and p not in forbidden and ratio.denominator%p==0,(path,p)
 v=vp(ratio.denominator,p)
 for s,child in node['branches'].items():
  e=int(s);assert e in (2,4)
  if v>e:
   count['skips'].append((path,p,v,e));continue
  scan(child,ratio/F(p,e),{**used,p:F(p,e)},forbidden,path+[(p,e)])
 assert {str(e) for e in (2,4) if e>=v}.issubset(node['branches']), (path,p,v,node['branches'])
 if v>2:count['skips'].append(('omitted-impossible-square',path,p,v))
for name in files:
 node=TREE[name]
 e3,e5=map(int,name.split('-'))
 used={p:F(p,e) for p,e in ((3,e3),(5,e5)) if e}
 bad={p for p,e in ((3,e3),(5,e5)) if not e}
 scan(node,A/prod(used.values()),used,bad,[(p,e) for p,e in ((3,e3),(5,e5)) if e])
minimum.sort()
assert count['nodes']==851 and count['valuation']==827 and count['abundance']==0
assert all(z[3] in (3,4) for z in count['skips'])
print('nodes',count['nodes'],'valuation leaves',count['valuation'],'abundance leaves',count['abundance'],'omitted impossible square branches',len(count['skips']))
print('number of read primes',len(reads))
print('read primes',sorted(reads))
