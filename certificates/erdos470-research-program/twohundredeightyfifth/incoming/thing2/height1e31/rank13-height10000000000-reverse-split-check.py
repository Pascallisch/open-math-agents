from pathlib import Path as P
from collections import defaultdict
import json
K=10**31
groups=defaultdict(list);done=[]
prefix='rank13-height10000000000-reverse-split'
for line in P(prefix+'-plan.txt').read_text().splitlines():
 a,s,l,u,x,y=line.split()
 a,l,u,x,y=map(int,(a,l,u,x,y))
 assert (a,s)==(2,'11112') and l==u and l in (101,103,107) and x<=y
 groups[l].append((x,y))
 f=P(prefix+'-'+line.replace(' ','-'))
 if f.with_suffix('.done').exists():
  assert f.with_suffix('.done').read_text().strip()=='0'
  r=json.loads(f.with_suffix('.out').read_text())
  assert [r[k] for k in ['a','p','l','u','l2','u2']]==[a,s,l,u,x,y] and not r['found']
  done.append(r)
assert set(groups)=={101,103,107}
for p,g in groups.items():
 g.sort()
 T=17745*p; S=35136*(p+1); D=2*T-S
 lo=max(p+2,S//D+1)
 def may(x):return T*x**5<=K and S*(x+1)**3*(x*x+x+1)>=2*T*x**5-6
 assert g[0][0]==lo and may(g[-1][1]) and not may(g[-1][1]+1)
 assert all(v+1==w for (_,v),(w,_) in zip(g,g[1:]))
print('Forward split',len(done),'/',sum(map(len,groups.values())),'clean')
