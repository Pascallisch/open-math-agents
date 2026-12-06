"""Check the remaining lower-output possibilities using exact repunit divisibility."""
from pathlib import Path
from math import prod,isqrt,gcd
from fractions import Fraction as F
import runpy
z=runpy.run_path(str(Path(__file__).with_name('two-output-cores.py')))
prime,rep,tail,base=[z[n] for n in ('prime','rep','tail','base')]
# A strict upper cutoff for the smaller output in every residual. Integer
# rounding upward is safe. p113 has slower saturation near its threshold.
p_cut={61:3358,67:562,71:382,73:333,113:12000,131:760,137:606,139:570,149:448,151:431,157:389,163:356,167:339}
primes=[p for p in range(3,12001,2) if prime(p)]
small=[p for p in primes if p<=313]
top=100000
sieve=bytearray(b'\1')*(top+1)
sieve[:2]=b'\0\0'
for q in range(2,isqrt(top)+1):
 if sieve[q]:sieve[q*q::q]=b'\0'*((top-q*q)//q+1)
lengths=[q for q in range(3,top+1,2) if sieve[q]]
_,_,masks=z['nonelevated']()
assert len(masks)==len(p_cut) and {p for p,_ in masks}==set(p_cut)
actual_masks=dict(masks)

def divisors(n):
 return sorted({d for i in range(1,isqrt(n)+1) if n%i==0 for d in (i,n//i)})
def data(r,l,cut):
 ord=next(d for d in divisors(l-1) if pow(r,d,l)==1)
 # If n=q² and the small output has order q, then R_q(r)
 # is a pure power of that output. The positive-base theorem makes
 # it the actual prime l, impossible here by the lower value floor.
 if ord<3 or ord%2==0 or not (prime(ord) or isqrt(ord)**2==ord and prime(isqrt(ord))):return None
 if r==5 and (ord%3==0 or ord%5==0):return None
 V=rep(r,ord)
 if any(V%v==0 for v in small):return None
 while V%l==0:V//=l
 if V<=1:return None
 return (ord,V)
def compatible_pure(r,V):
 # A pure counterpart at a small positive base is an actual prime
 # repunit, with prime successor. The following check is a relaxation:
 # mere divisibility by a repunit is allowed, without asserting primality.
 assert V.bit_length()<=top
 for m in lengths:
  rr=rep(r,m)
  if rr>V:break
  if rr>=19531 and V%rr==0:return m
 return None

def same_prime_support(A,B):
    # If A=B=positive powers of the same prime, stripping their gcd
    # repeatedly from either must leave integer 1.
    G=gcd(A,B)
    if G==1:return False,G
    for z in (A,B):
        while (d:=gcd(z,G))>1:z//=d
        if z!=1:return False,G
    return True,G
all_survivors=[]
weak=[]
for p,cut in p_cut.items():
 mask=actual_masks[p]
 assert base(mask)*F(5,4)*F(p,p-1)*tail(cut,19531)<2
 assert cut<min(rep(p,3),rep(5,7))
 checked=0;tested=0
 for l in primes:
  if l<317:continue
  if l>=cut:break
  checked+=1
  a,b=data(5,l,cut),data(p,l,cut)
  if a is None and b is None:continue
  tested+=1
  both,G=(same_prime_support(a[1],b[1]) if a and b else (False,1))
  if G>1:weak.append((p,l,a[0],b[0],G,both))
  only5=(a and compatible_pure(p,a[1]))
  onlyp=(b and compatible_pure(5,b[1]))
  if both or only5 or onlyp:
   row=(p,l,a[0] if a else None,b[0] if b else None,both,only5,onlyp)
   all_survivors.append(row)
   print('SURVIVING compatibility',row)
 print('p',p,'L<',cut,'output primes checked',checked,'compatible one-block candidates',tested)
assert weak==[(113,4079,2039,2039,24469,False),(131,359,179,179,3581,False)],weak
print('merely nontrivial gcd, but not common single-prime support:',weak)
print('joint residuals',all_survivors)
assert not all_survivors
