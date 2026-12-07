from math import gcd,isqrt
from subprocess import run
from random import Random
from json import dumps,loads
rng=Random(470); prime=lambda p:p>1 and all(p%d for d in range(2,isqrt(p)+1))
P=[q for q in range(3,201,2) if prime(q)]; batch=[]; direct=0; planted=0
for b in range(2,7):
 for _ in range(240):
  while True:
   u,v=rng.sample(P,2)
   U=u**b; Z=U*v; W=sum(u**i for i in range(b+1))*(v+1)
   if gcd(Z,W)==1:break
  s=(-pow(W,-1,Z))%Z
  if s==0 or s%2:s+=Z
  if s%2:s+=Z
  ell=next(k for k in (3,5,7,11,13,17,19,23,29,31,37) if W%k)
  s+=2*Z*((-((s*W+1)//Z)*pow(2*W,-1,ell))%ell+ell)
  t=(s*W+1)//Z
  assert t>s and t%2==1 and s%2==0 and t%ell==0 and t>ell and t*Z-s*W==1
  lo=max(3,u-rng.randrange(0,16));hi=max(u+rng.randrange(0,120),lo)
  d=t-s;C=t*(s+1)
  f=lambda x:t*x**b-s*sum(x**i for i in range(b+1))
  wanted=max([x for x in range(lo,min(hi,(C-1)//d)+1) if 2*f(x)<=C-d*x]+[lo-1])
  assert u<=wanted and (C-d*u)%f(u)==0
  assert (t*C**b+d**b)%f(u)==0
  for x in range(lo+(lo%2==0),hi+1,2):
   A=f(x); B=s*sum(x**i for i in range(b+1))+1
   if A>0 and B%A==0 and prime(x) and prime(B//A) and B//A!=x:
    assert x<=wanted
    direct+=1
  batch.append(([str(t),str(s),b,str(lo),str(hi)],str(wanted)))
  planted+=1
cmd='''const {mixedAffineCut:cut}=require('./rank13-mixed-affine-terminal-bound.cjs');const fs=require('fs');const a=JSON.parse(fs.readFileSync(0,'utf8'));for (const [[t,s,b,l,h],x] of a){const y=cut(BigInt(t),BigInt(s),b,BigInt(l),BigInt(h));if(String(y)!==x)throw Error([t,s,b,l,h,y,x].join(' '));}console.log(a.length,'binary cutoffs match exhaustive endpoints');'''
x=run(['node','-e',cmd],input=dumps(batch),text=True,capture_output=True,check=True)
print(x.stdout.strip(),direct,'integral prime-pair tests,',planted,'planted pairs preserved')
