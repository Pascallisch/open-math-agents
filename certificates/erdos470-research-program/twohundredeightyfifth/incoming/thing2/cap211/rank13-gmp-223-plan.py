from pathlib import Path
from collections import defaultdict
b={}
for z in Path('rank13-223-profile.out').read_text().splitlines():
 if z.startswith('DONE'):continue
 a,c,d=map(int,z.split())
 if d>=3_000_000:b.setdefault(a,{})[c]=d
rows=[]
def ordinary(lo,hi):
 for a in range(lo,hi+1,8):rows.append((a,min(hi,a+7),0,0,0,0))
lo=224
for a,H in sorted(b.items()):
 ordinary(lo,a-1)
 c=a+2
 for p,end in sorted(H.items()):
  for j in range(c,p,100):rows.append((a,a,j,min(j+99,p-1),0,0))
  for q in range(p+2,end+1,2_000_000):rows.append((a,a,p,p,q,min(q+1_999_999,end)))
  c=p+1
 rows.append((a,a,c,0,0,0))
 lo=a+1
rows.append((lo,0,0,0,0,0))
rows.sort(key=lambda z:(z[4]!=0,z[2]!=0,z))
Path('rank13-gmp-223-plan.txt').write_text(''.join(' '.join(map(str,r))+'\n' for r in rows))
print(len(rows))
