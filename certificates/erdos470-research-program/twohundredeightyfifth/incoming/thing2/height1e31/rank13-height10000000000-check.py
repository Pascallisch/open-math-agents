from pathlib import Path
import json, subprocess, sys, runpy
from math import isqrt
from collections import defaultdict
K=10**31
lines=subprocess.check_output(['python','rank13-pooled-budget-generic.py','223',str(K)],text=True).splitlines()
pats={tuple(x.split()[1:3]) for x in lines if x.startswith('needs ')}
rows=[x.split() for x in Path('rank13-height10000000000-plan.txt').read_text().splitlines()]
assert len(rows)==len(set(tuple(x) for x in rows))
assert {tuple(x[:2]) for x in rows}==pats
P=[r for r in range(101,224,2) if all(r%d for d in range(3,isqrt(r)+1,2))]
groups=defaultdict(list)
finished=[];missing=[];split_count=0
for a,pat,l,u,l2,u2 in rows:
 row=list(map(int,[a,pat,l,u,l2,u2]))
 for p in P:
  if int(l)<=p<=int(u):groups[a,pat,p].append((int(l2),int(u2)))
 z=Path('rank13-height10000000000-'+'-'.join((a,pat,l,u,l2,u2)))
 st=z.with_suffix('.done')
 if not st.exists() and row==[2,11112,101,107,0,0]:
  for tag in ('-pair-masks-float','-pair-masks'):
   alt=Path(str(z)+tag)
   if alt.with_suffix('.done').exists():
    z=alt;st=z.with_suffix('.done');break
 if not st.exists() and row==[2,11112,101,107,0,0]:
  v=runpy.run_path('rank13-height10000000000-reverse-split-check.py')
  if len(v['done'])==sum(map(len,v['groups'].values())):
   finished.extend(v['done']);split_count=len(v['done']);continue
 if not st.exists():missing.append(str(z));continue
 assert st.read_text().strip()=='0',st
 r=json.loads(z.with_suffix('.out').read_text())
 assert not r['found'],r
 assert [int(r[k]) for k in ('a','p','l','u','l2','u2')]==row
 finished.append(r)
for a,pat in pats:
 for p in P:
  U=sorted(groups[a,pat,p]);assert U
  if U==[(0,0)]:continue
  assert a=='2' and pat=='11111' and p in (101,103,107)
  T=17745*p;A=35136*(p+1);D=2*T-A
  assert U[0][0]==max(p+2,A//D+1)
  assert all(y+1==z for (_,y),(z,_) in zip(U,U[1:]))
  r=U[-1][1]+1
  assert A*(r+1)**4<2*T*r**4-6 or T*r**4>K
print('finished',len(finished)-max(0,split_count-1),'remaining',len(missing),'patterns',len(pats),'split_receipts',split_count)
if not missing:
 Path('rank13-height10000000000-summary.json').write_text(json.dumps(finished,indent=2)+'\n')
 print({k:sum(r.get(k,0) for r in finished) for k in ('nodes','primeSteps','last','pairPositions','pairIntegral')})
