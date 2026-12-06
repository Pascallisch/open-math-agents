from pathlib import Path
from collections import defaultdict
from tempfile import TemporaryDirectory
import json,subprocess
selection=[x.split() for x in Path('rank13-223-high-select.txt').read_text().splitlines()]
assert len(selection)==len({x for x,_ in selection})==3
src=Path('rank13-upper-census-fourth-223.cjs').read_text()
assert "P[1]===223&&hot.has(P[2]+'/'+P[3])" in src
assert "P.length===4&&p>=8000000&&skipHot" in src
assert all("'"+x.replace('-','/')+"'" in src for x,_ in selection)
plans=defaultdict(list);done=[]
for row in Path('rank13-223-high-plan.txt').read_text().splitlines():
 k,w,i,j,l,r=row.split()
 plans[k,w,int(i),int(j)].append((int(l),int(r)))
 s=Path('rank13-223-high-'+'-'.join(row.split()))
 if s.with_suffix('.done').exists():
  assert s.with_suffix('.done').read_text().strip()=='0'
  m=json.loads(s.with_suffix('.out').read_text())
  assert (m['begin'],m['end'],m['hits'])==(int(l),int(r),0)
  assert m['t']=='13/223/'+k.replace('-','/')+':refined:'+j
  done.append(m)
n=0
with TemporaryDirectory() as d:
 tmp=str(Path(d)/'refined.json')
 for k,w in selection:
  a,b=k.split('-')
  f=f'rank13-223-high-{k}-boxes.json'
  expected=json.loads(subprocess.check_output(['python','rank13-high-boxes.py','223',a,b]))
  assert expected==json.loads(Path(f).read_text())
  for i,parent in enumerate(expected[w][1]):
   z=json.loads(Path(f'rank13-223-high-{k}-{w}-{i}-refined.json').read_text())
   subprocess.run(['python','rank13-optimize-high-boxes.py',f,w,str(i),tmp],check=True,capture_output=True)
   assert z==json.loads(Path(tmp).read_text())
   for j,t in enumerate(z['refined'][1]):
    U=sorted(plans.pop((k,w,i,j)))
    assert U[0][0]==t['lo'] and U[-1][1]==t['hi']
    assert all(a<=b for a,b in U) and all(b+1==c for (_,b),(c,_) in zip(U,U[1:]))
    n+=len(U)
assert not plans
print('alternate 223 high',len(done),'/',n,'box prime visits',sum(x['pcount'] for x in done))
if len(done)==n:Path('rank13-223-high-summary.json').write_text(json.dumps(done,indent=2)+'\n')
