from pathlib import Path
K=3*10**31
def secondEnd(p):
 T=17745*p;A=35136*(p+1);D=2*T-A
 assert D>0
 def possible(r):return A*(r+1)**4>=2*T*r**4-6 and T*r**4<=K
 lo=max(p+2,A//D+1)
 assert possible(lo)
 hi=lo*2
 while possible(hi):hi*=2
 while hi-lo>1:
  m=(hi+lo)//2
  if possible(m):lo=m
  else:hi=m
 return max(p+2,A//D+1),lo
assert len(Path('rank13-height30000000000-patterns.txt').read_text().splitlines())>0
rows=[]
for a,p in (x.split() for x in Path('rank13-height30000000000-patterns.txt').read_text().splitlines()):
 if a=='2' and p=='11111':
  for x in (101,103,107):
   l,u=secondEnd(x)
   for y in range(l,u+1,125):rows.append((a,p,x,x,y,min(u,y+124)))
  for l,u in [(108,113),(114,130),(131,151),(152,181),(182,223)]:rows.append((a,p,l,u,0,0))
 elif p=='11111':
  for l,u in [(101,113),(114,149),(150,181),(182,223)]:rows.append((a,p,l,u,0,0))
 elif a=="2" and p in ("11112","11121"):
  for l,u in [(101,107),(108,129),(130,151),(152,181),(182,223)]: rows.append((a,p,l,u,0,0))
 else:rows.append((a,p,101,223,0,0))
# Start repeated-pattern cases first while all input windows are fresh.
rows=sorted(rows,key=lambda r:r[1]=='11111')
Path('rank13-height30000000000-plan.txt').write_text(''.join(' '.join(map(str,r))+'\n' for r in rows))
print(len(rows))
