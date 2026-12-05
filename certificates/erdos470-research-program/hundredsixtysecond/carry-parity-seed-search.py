from array import array
from math import isqrt
from bisect import bisect_left,bisect_right
N=1000000
sig=array('I',[0])*(N+1)
for d in range(1,N+1,2):
 for m in range(d,N+1,2*d):sig[m]+=d
lim=N//2+1; mark=bytearray(b'\1')*(lim+1);mark[:2]=b'\0\0'
for p in range(2,isqrt(lim)+1):
 if mark[p]:mark[p*p::p]=bytes((lim-p*p)//p+1)
ps=[p for p in range(3,lim+1,2) if mark[p]]
def divisors(n):
 out=[]
 for d in range(1,isqrt(n)+1):
  if n%d==0:
   out.append(d)
   if d*d<n:out.append(n//d)
 return sorted(out)
def gap(ds):
 s=0;g=0
 for d in ds:g=max(g,d-s);s+=d
 return g
counts=[0,0,0,0,0];examples=[];missing=[]
for M in range(3,N+1,2):
 S=sig[M];D=2*M-S
 if D<4 or D*D>=M:continue
 lo=max(2*D,2*M//(D+1)+1); hi=(2*M-1)//D
 if lo>hi:continue
 choices=[p for p in ps[bisect_left(ps,lo):bisect_right(ps,hi)] if M%p]
 if not choices:continue
 counts[0]+=1;ds=divisors(M);assert sum(ds)==S
 da=gap(ds[:-1]);dz=gap(ds[1:-1]);bits=1; abits=1; zbits=1
 for d in ds:bits|=bits<<d
 for d in ds[:-1]:abits|=abits<<d
 for d in ds[1:-1]:zbits|=zbits<<d
 aholes=((1<<(S-M+1))-1)^abits
 zsum=S-M-1; zholes=((1<<(zsum+1))-1)^zbits
 assert da==2 and dz==3 and not (aholes&(aholes<<1))
 assert not (zholes&(zholes<<1)&(zholes<<2))
 for p in choices:
  counts[1]+=1;states=[v for v in range(D) if bits>>(p*v)&1];s=set(states)
  best=run=0
  for v in range(D):
   if v in s:run+=1;best=max(best,run)
   else:run=0
  assert 1 in s
  if len(states)==D:counts[3]+=1
  else:
   counts[4]+=1;missing.append((M,p,[v for v in range(D) if v not in s]))
  if best>=da:continue
  counts[2]+=1;need=(dz+1)//2
  for a in states:
   if a+2*(need-1)<D and all(a+2*j in s for j in range(need)):
    examples.append((M,D,p,da,dz,a,need,states));print('FOUND',examples[-1],flush=True);break
assert counts==[30,225,0,215,10] and not examples
assert all(len(v)==1 for m,p,v in missing)
assert (41265,509,[81]) in missing
print('FINAL',N,'cores pivots no-run all-states missing',counts,'matching',len(examples))
print('positive control missing state:',(41265,509,[81]))
