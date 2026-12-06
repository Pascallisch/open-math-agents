from pathlib import Path
from collections import defaultdict
import json,sys
rows=[tuple(map(int,z.split())) for z in Path(sys.argv[1] if len(sys.argv)>1 else 'rank13-alternate-223-plan.txt').read_text().splitlines()]
g=defaultdict(lambda:defaultdict(list))
def contiguous(L,start,last=0):
 L=sorted(L)
 assert L[0][0]==start and L[-1][1]==last
 assert all(b>=a and b+1==c for (a,b),(c,d) in zip(L,L[1:]))
split='rebalanced' in (sys.argv[1] if len(sys.argv)>1 else '')
hi={tuple(map(int,z.split()[0].split('-'))) for z in Path('rank13-223-high-select.txt').read_text().splitlines()} if split else set()
seen=set()
F=[]
for a,b,c,d,e,f in rows:
 g[a,b][c,d].append((e,f))
 prefix=Path('rank13-alternate-223-'+'-'.join(map(str,(a,b,c,d,e,f))))
 status=prefix.with_suffix('.done')
 if status.exists():
  assert status.read_text().strip()=='0'
  h,r=map(json.loads,prefix.with_suffix('.out').read_text().splitlines())
  assert h['p']==223 and r['goal']==5 and not h['found'] and not r['found']
  F.append(dict(scope=[a,b,c,d,e,f],**r))
contiguous(g,224)
for (a,b),m in g.items():
 if (0,0) in m:assert m=={(0,0):[(0,0)]};continue
 assert a==b
 contiguous(m,a+2)
 for (c,d),z in m.items():
  if (0,0) in z:assert z==[(0,0)];continue
  assert c==d
  if (a,c) in hi:seen.add((a,c))
  contiguous(z,c+2,7999999 if (a,c) in hi else 0)
assert seen==hi
print('alternate 223',len(F),'/',len(rows),'supports',sum(r['coreSupports'] for r in F))
if len(F)==len(rows):Path('rank13-alternate-223-summary.json').write_text(json.dumps(F,indent=2)+'\n')
