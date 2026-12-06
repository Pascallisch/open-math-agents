"""Exact no-elevation gap, at most two even inputs and both odd outputs >313."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
from math import gcd,isqrt
from functools import lru_cache
import runpy
z=runpy.run_path(str(Path(__file__).resolve().parents[1]/'twohundredeighth/two-output-cores.py'))
prime,rep,base,S,floor_it,E,witness=[z[n] for n in ('prime','rep','base','S','floor_it','E','witness')]
# Individual Mersenne terms at 13,17,19; all later odd integers >=21.
TM=sum((F(1,2**j-2) for j in (13,17,19)),F(0))+F(4,3*(2**21-2))
def tail(L,R):
 u=min(L,R)
 return 1/(1-TM-F(2,3)*F(u,u-1)*(F(L,L-1)*F(R,R-1)-1))
C=F(9999,5000)
L,R=317,19531
B=base(S)
assert B*tail(317,331)*F(9,8)*F(11,10)<C # no even 5, or one even at most
assert B*tail(317,331)*F(5,4)<C # lone even 5
V5=B*tail(L,R)*F(5,4)
assert V5<C and C/(C-V5)<175
small=[p for p in range(3,314,2) if prime(p)]
def first_floor_length(p):
  return next(q for q in range(3,200,2) if prime(q) and all(rep(p,q)%v for v in small))
assert first_floor_length(5)==7 and first_floor_length(113)==11
ell_top=18000
ps=[ell for ell in range(317,ell_top,2) if prime(ell)]
T=200000
sieve=bytearray(b'\1')*(T+1)
sieve[:2]=b'\0\0'
for q in range(2,isqrt(T)+1):
 if sieve[q]:sieve[q*q::q]=b'\0'*((T-q*q)//q+1)
lengths=[q for q in range(3,T+1,2) if sieve[q]]
def divisors(n):
 return sorted({d for i in range(1,isqrt(n)+1) if n%i==0 for d in (i,n//i)})
@lru_cache(None)
def table(r,l):
 d=next(d for d in divisors(l-1) if pow(r,d,l)==1)
 if d<3 or d%2==0 or not (sieve[d] or isqrt(d)**2==d and sieve[isqrt(d)]):
  return ()
 V=rep(r,d)
 if any(V%v==0 for v in small):return ()
 ns=[d]
 if sieve[d] and V==l:ns.append(d*d)
 res=[]
 for n in ns:
  U=rep(r,n)
  while U%l==0:U//=l
  res.append((n,U))
 return tuple(res)
def compatible_pure(r,V,l):
 # Pure counterpart is a prime repunit of length prime. Permitting
 # composite repunits as exact divisors is a safe relaxation.
 assert V.bit_length()<=T
 for m in lengths:
  rr=rep(r,m)
  if rr>V:break
  if rr>l and rr>=19531 and V%rr==0:return m
 return None
def power_compatible(A,B):
 G=gcd(A,B)
 if G==1:return False
 for a in (A,B):
  while (d:=gcd(a,G))>1:a//=d
  if a!=1:return False
 return True
def handle(A,p,ell):
 V,W=table(5,ell),table(p,ell)
 RR=max(R,ell+1)
 assert A*tail(ell,RR)>C
 # Neither consuming ell would collide in the same pure output.
 for a,u in V:
  for b,v in W:
   if u>1 and v>1:
    assert not power_compatible(u,v),(p,ell,a,b,'common')
   elif u==v==1:
    raise AssertionError((p,ell,a,b,'pure collision'))
   else:
    assert A*tail(ell,RR)<=C,(p,ell,a,b,'pure against mixed')
 for r,s,UV in ((5,p,V),(p,5,W)):
  for a,u in UV:
   if u==1:
    RR0=max(RR,rep(s,first_floor_length(s)))
    assert A*tail(ell,RR0)<=C,(p,ell,r,a,'two pure')
    print('pure floor',p,ell,r,a,RR0)
   else:
    assert not compatible_pure(s,u,ell),(p,ell,r,a,'mixed against pure')
masks_checked=0; certificates=0; order_cells=0
for p in range(3,175,2):
 if p==5 or not prime(p):continue
 covered=[]
 for k in range(len(S)+1):
  for s in combinations(sorted(set(S)-{p}),k):
   if any(set(t)<=set(s) for t in covered):continue
   A=base(s)*F(5,4)*F(p,p-1)
   if A*tail(L,R)<=C:continue
   covered.append(s); masks_checked+=1
   f=[(t,1) for t in s]+[(5,6),(p,floor_it(p,L))]
   if E(f)>0:
    n,e,ds=witness(f)
    certificates+=1
    print('mask certificate',p,s,n,e,ds)
    continue
   assert A*tail(ell_top,ell_top+1)<=C
   checked=[]
   for ell in ps:
    if A*tail(ell,max(R,ell+1))<=C:break
    handle(A,p,ell);checked.append(ell)
   order_cells+=len(checked)
   print('order mask',p,s,len(checked),max(checked))
print('masks',masks_checked,'certificates',certificates,'order cells',order_cells)

assert (masks_checked,certificates,order_cells)==(31,25,2151)
