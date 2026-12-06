import ast
from math import prod
failed=ast.literal_eval(open('greedy.out').read().split('FIRST FAILED ',1)[1]);success=0
for n,E,pr,_ in failed:
 ps=tuple(map(int,pr.split(',')));H=prod(ps[:4]);base=[1]
 for p in ps[:4]:base += [p*x for x in base]
 base.sort();bits=1;hist=[]
 for d in base:hist.append(bits);bits|=bits<<d
 D=[1]
 for p in ps:D += [p*x for x in D]
 ds=sorted((d for d in D if d<=E and H%d),reverse=True)
 def run(skip):
  t=E;out=[]
  for d in ds:
   if t<=sum(base) and (bits>>t)&1:break
   if d!=skip and d<=t:t-=d;out.append(d)
  if t>sum(base) or not (bits>>t)&1:return None,out
  for d,b in zip(base[::-1],hist[::-1]):
   if t>=d and (b>>(t-d))&1:t-=d;out.append(d)
  assert not t;return out,out
 _,initial=run(-1)
 for skip in initial:
  sol,_=run(skip)
  if sol:
   assert sum(sol)==E and len(sol)==len(set(sol)) and all(n%d==0 and d<n for d in sol)
   print(n,E,'skip',skip,'certificate',','.join(map(str,sol)));success+=1;break
 else:print('FAILED',n,E)
print('RESULT',success,'of',len(failed))
