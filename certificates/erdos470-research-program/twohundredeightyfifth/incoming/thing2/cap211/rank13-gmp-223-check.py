from pathlib import Path
import re,json
from collections import defaultdict
rows=[tuple(map(int,z.split())) for z in Path('rank13-gmp-223-plan.txt').read_text().splitlines()]
groups=defaultdict(dict)
for a,b,c,d,e,f in rows:groups[a,b].setdefault((c,d),[]).append((e,f))
def contiguous(slabs,first,last=None):
 q=sorted(slabs)
 assert q[0][0]==first
 if last is not None:assert q[-1][1]==last
 assert all(b+1==c for (_,b),(c,_) in zip(q,q[1:]))
profile={}
for ln in Path('rank13-223-profile.out').read_text().splitlines():
 if not ln.startswith('DONE'):
  x,y,z=map(int,ln.split());profile[x,y]=z
contiguous(groups,224,0)
for (a,b),p3s in groups.items():
 if set(p3s)=={(0,0)}:assert p3s[0,0]==[(0,0)];continue
 assert a==b
 contiguous(p3s,a+2,0)
 for (c,d),p4s in p3s.items():
  if p4s==[(0,0)]:continue
  assert c==d
  contiguous(p4s,c+2,profile[a,c])
completed=[];missing=[]
for row in rows:
 s='rank13-gmp-223-s-'+'-'.join(map(str,row));f=Path(s+'.done')
 if not f.exists():missing.append(row);continue
 assert f.read_text().strip()=='0',f
 z=Path(s+'.out').read_text().strip()
 m=re.fullmatch(r'DONE 223 supports=(\d+) core_boxes=(\d+) solve_boxes=(\d+) ceiling_boxes=(\d+) hits=0',z)
 assert m,z
 completed.append(dict(row=row,supports=int(m[1]),core_boxes=int(m[2]),solve_boxes=int(m[3]),ceiling_boxes=int(m[4]),hits=0))
print('finished',len(completed),'remaining',len(missing),'supports in completed',sum(x['supports'] for x in completed))
if not missing:Path('rank13-gmp-223-summary.json').write_text(json.dumps(completed,indent=2)+'\n')
