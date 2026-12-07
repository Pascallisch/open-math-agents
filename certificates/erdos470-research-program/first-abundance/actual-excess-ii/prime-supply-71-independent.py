from math import prod
import json
from fractions import Fraction
from sympy import isprime
from pathlib import Path
A=Fraction(71,41)
files=['none','3-2','3-4','5-2','5-4']
TREE=json.loads(Path(__file__).with_name('prime-supply-71-tree-input.json').read_text())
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
 assert set(node['branches'])=={'2','4'},path
for name in files:
 node=TREE[name]
 if name=='none':used={};bad={3,5}
 elif name.startswith('3-'):
  p,e=map(int,name.split('-'));used={p:F(p,e)};bad={5}
 else:
  p,e=map(int,name.split('-'));used={p:F(p,e)};bad={3}
 scan(node,A/prod(used.values()),used,bad,[(p,int(name.split('-')[1]))] if name!='none' else [])
minimum.append((F(3,2)*F(5,2),'both',[]))
minimum.sort()
assert count['nodes']==36 and count['valuation']==34 and count['abundance']==7 and not count['skips']
assert minimum[0][0]==Fraction(365805218679819,210960548404375)
print('counts',count,'reads',sorted(reads))
for x in minimum:print(x)
