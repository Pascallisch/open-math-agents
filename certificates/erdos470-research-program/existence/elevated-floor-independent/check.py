from fractions import Fraction as Q
from math import prod
from itertools import combinations
from sympy import isprime,primerange
S=(3,7,31,127);T=Q(4,3*(2**13-2));small=list(primerange(3,314))
def I(p,e):return Q(sum(p**i for i in range(e+1)),p**e)
def tail(l,r):
 u=min(l,r);return 1/(1-T-Q(u,u-1)*(Q(l,l-1)*Q(r,r-1)-1))
def alpha(p):return Q(p*p,p*p-1) if p in S else Q(p,p-1)
def floor(p,low):
 for e in range(2,34,2):
  V=sum(p**j for j in range(e+1))
  if V>=low and all(V%z for z in small):return e
 return 34

def verify(f,terms):
 n=prod(p**e for p,e in f.items());sig=prod(sum(p**j for j in range(e+1)) for p,e in f.items());E=sig-2*n
 assert E>0 and sum(terms)==E and len(terms)==len(set(terms)) and all(n%d==0 and d<n for d in terms)
def witness(f):
 n=prod(p**e for p,e in f.items());sig=prod(sum(p**j for j in range(e+1)) for p,e in f.items());E=sig-2*n
 if E<=0:return 'deficient',E
 ds=[1]
 for p,e in f.items():ds=[x*p**i for x in ds for i in range(e+1)]
 ds=sorted([d for d in ds if d<=E],reverse=True)
 def go(skip):
  t=E;out=[]
  for d in ds:
   if d!=skip and d<=t:t-=d;out.append(d)
   if not t:return out
  return None
 sol=go(None)
 if not sol:
  for d in ds:
   sol=go(d)
   if sol:break
 if not sol:return 'unknown',E
 verify(f,sol);return 'direct',sol

for v,q in [(3,11),(7,7),(31,5),(127,5)]:
 l=(v**q+1)//(v+1);r=(v**q-1)//(v-1);Z=tail(l,r);main=prod((I(p,1) for p in S),start=Q(1))*Z*alpha(v)
 U=main*Q(5,4)
 if v==3:U=max(U*Q(7,8),main*Q(11,10))
 if v==7:U=max(U*Q(31,32),main*Q(9,8))
 assert U<2
 bound=Q(2)/(2-U);P=[int(p) for p in primerange(3,int(bound)+1) if p!=v]
 print('v',v,'q floor',q,'outputs floor',l,r,'cap',float(bound),'P',P,flush=True)
 totals={'anchor':0,'direct':0,'deficient':0,'unknown':0};rows=[]
 for a,b in combinations(P,2):
  avail=[p for p in S if p not in (v,a,b)]; mins=[]
  for k in range(len(avail)+1):
   for mask in combinations(avail,k):
    if any(set(prev).issubset(mask) for prev in mins):continue
    optimistic=prod((I(p,1) for p in mask),start=Q(1))*Q(v,v-1)*Z*Q(a,a-1)*Q(b,b-1)
    if optimistic<=2:continue
    mins.append(mask);f={a:floor(a,l),b:floor(b,l),v:2*q-1};f.update({p:1 for p in mask})
    if f.get(3,0)>=3 and f.get(5,0)>=1 and f.get(7,0)>=1:
     totals['anchor']+=1;continue
    if f.get(3,0)>=1 and f.get(5,0)>=6 and f.get(7,0)>=2 and f.get(31,0)>=1:
     totals['anchor']+=1;continue
    kind,data=witness(f);totals[kind]+=1
    if kind!='direct':rows.append((a,b,mask,dict(f),kind,data))
    else:print('CERT',v,a,b,mask,data,flush=True)
 print('SUMMARY',v,totals,'residual',rows,flush=True)
