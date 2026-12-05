"""All odd squarefree excess 2,6,10 with at most two primes above 97."""
from bisect import bisect_left,bisect_right
from math import gcd
from sympy import primerange,isprime
import json,sys
P=[int(p) for p in primerange(3,98)];G=(2,6,10,14,18,22,26,30)
cnt={'nodes':0,'gcd_rejected_nodes':0,'eligible_kernels':0,'empty_kernel':0,'nondeficient':0,'deficient':0,'per_target':{str(g):{'eligible_kernels':0,'zero':0,'one_integer':0,'one_prime':0,'two_bound_kernels':0,'two_prime_p_trials':0,'two_integer_q':0,'two_prime_q':0} for g in G}}
cases=[];search=[]
def add(K,S,row,extra,g):
 N=K
 for q in extra:N*=q
 assert S*__import__('math').prod(q+1 for q in extra)-2*N==g
 f=row+list(extra);assert len(f)==len(set(f)) and all(z%2 for z in f)
 sums={0:[]}
 for v in range(1,g,2):
  if v>=N or N%v:continue
  for z,chosen in list(sums.items()):
   if z+v<=g and z+v not in sums:sums[z+v]=chosen+[v]
 rep=sums.get(g)
 case={'excess':g,'N':N,'factors':f,'exterior':list(extra),'representation':rep,'weird':rep is None}
 cases.append(case)
 if rep is None:print('POSSIBLE WEIRD '+json.dumps(case),file=sys.stderr,flush=True)
def dfs(i,K,S,row):
 cnt['nodes']+=1;c=gcd(K,S)
 if c not in (1,3,5,7,11,13,15):cnt['gcd_rejected_nodes']+=1;return
 cnt['eligible_kernels']+=1
 if K==1:cnt['empty_kernel']+=1
 d=2*K-S
 if d>0:cnt['deficient']+=1
 else:cnt['nondeficient']+=1
 for g in G:
  if g%c:continue
  stats=cnt['per_target'][str(g)];stats['eligible_kernels']+=1
  if S-2*K==g:stats['zero']+=1;add(K,S,row,[],g)
  if d>0 and S>g and (S-g)%d==0:
   q=(S-g)//d
   if q>97:
    stats['one_integer']+=1
    if isprime(q):stats['one_prime']+=1;add(K,S,row,[q],g)
 if d>0 and 4*K>101*d:search.append((K,S,d,row,c))
 for j in range(i,len(P)):
  z=P[j];dfs(j+1,K*z,S*(z+1),row+[z])
dfs(0,1,1,[])
upper=max(4*K//d for K,S,d,row,c in search);prime_list=[int(p) for p in primerange(101,upper+1)]
for K,S,d,row,c in search:
 lo=max(101,S//d+1);hi=4*K//d
 a=bisect_left(prime_list,lo);b=bisect_right(prime_list,hi)
 for g in G:
  if g%c:continue
  stats=cnt['per_target'][str(g)];stats['two_bound_kernels']+=1
  for p in prime_list[a:b]:
   stats['two_prime_p_trials']+=1;den=d*p-S;num=S*(p+1)-g
   if den<=0 or num<=0 or num%den:continue
   q=num//den
   if q<=p:continue
   stats['two_integer_q']+=1
   if isprime(q):stats['two_prime_q']+=1;add(K,S,row,[p,q],g)
print(json.dumps({'palette':P,'outside_threshold':97,'maximum_p_bound':upper,'counts':cnt,'cases':sorted(cases,key=lambda x:(x['excess'],x['N']))},indent=2))
