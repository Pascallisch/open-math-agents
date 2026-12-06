from math import prod
from functools import lru_cache
@lru_cache(None)
def base_data(P):
 ds=[1]
 for p in P:ds += [p*x for x in ds]
 ds.sort();bits=1;hist=[]
 for d in ds:hist.append(bits);bits|=bits<<d
 return prod(P),ds,bits,hist
success=0;failed=[]
for line in open('cores.txt').read().splitlines()[1:]:
 n,e,pr=line.split();n=int(n);e=int(e);ps=tuple(map(int,pr.split(',')));H,base,bits,hist=base_data(ps[:4]);D=[1]
 for p in ps:D += [p*x for x in D]
 ds=sorted((d for d in D if d<=e and H%d),reverse=True)
 t=e;chosen=[]
 for d in ds:
  if t<=sum(base) and (bits>>t)&1:break
  if d<=t:t-=d;chosen.append(d)
 if t>sum(base) or not (bits>>t)&1:
  failed.append((n,e,pr,t));continue
 for d,b in zip(base[::-1],hist[::-1]):
  if t>=d and (b>>(t-d))&1:t-=d;chosen.append(d)
 assert not t and sum(chosen)==e and len(chosen)==len(set(chosen)) and all(n%d==0 and d<n for d in chosen)
 success+=1
 print(n,e,','.join(map(str,chosen)))
print('RESULT success',success,'failed',len(failed));print('FIRST FAILED',failed[:10])
