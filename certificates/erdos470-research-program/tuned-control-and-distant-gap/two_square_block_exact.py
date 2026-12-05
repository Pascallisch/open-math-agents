"""All square-square completions of the 61 specified deletion cores."""
from pathlib import Path
from runpy import run_path
from math import isqrt
old=run_path(str(Path(__file__).parents[1]/'hundredeighth'/'abundance-control.py'))
bases=old['bases']; T,S=old['verify'](bases)

def test(A,B,q):
    F=B*(q*q+q+1);d=A*q*q-F
    if d<=0:return None
    disc=F*F+4*d*(F-1);root=isqrt(disc)
    if root*root!=disc or (F+root)%(2*d):return None
    return (F+root)//(2*d)

assert test(401,278,5)==7
M=18000; sieve=bytearray(b'\1')*(M+1);sieve[:2]=b'\0\0'
for j in range(2,isqrt(M)+1):
 if sieve[j]:sieve[j*j:M+1:j]=b'\0'*(((M-j*j)//j)+1)
primes=[j for j in range(13,M+1,2) if sieve[j]]
scanned=deficient=square=0;maxbound=0;hits=[]
for omitted in bases:
 t=T//(omitted*omitted);s=S//(omitted*omitted+omitted+1)
 A=77*t;B=64*s;D=A-B;assert D>0
 bound=(2*B+isqrt(4*B*B+4*D*A))//(2*D)
 while D*bound*bound-2*B*bound-A>=0:bound-=1
 maxbound=max(maxbound,bound);assert bound<M
 occupied=set(bases)-{omitted}|{67}
 for q in primes:
  if q>bound:break
  if q in occupied or q in (3,5,7,11,67):continue
  scanned+=1
  if A*q*q<=B*(q*q+q+1):continue
  deficient+=1
  r=test(A,B,q)
  if r is not None:
   square+=1
   hits.append((omitted,q,r))
print('cores, qmax, screened prime q, deficient prefixes, integer-r candidates:',len(bases),maxbound,scanned,deficient,square)
print('integer-r candidates:',hits)
