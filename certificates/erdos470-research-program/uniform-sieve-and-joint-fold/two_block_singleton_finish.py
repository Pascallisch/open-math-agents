"""Saturation-tail screen; no search over exponent bands."""
from pathlib import Path
from runpy import run_path
from math import isqrt
from sympy import isprime
# Positive algebraic singleton inversion control.
A0,B0,q0,r0=5801,4062,5,7
Ap0=A0*r0;Bp0=B0*(r0+1)
assert (Bp0+q0-1)==(Bp0*q0-Ap0*(q0-1))*q0**4
old=run_path(str(Path(__file__).with_name('abundance-control.py')))
bases=old['bases'];T,S=old['verify'](bases)
M=18000; sieve=bytearray(b'\1')*(M+1);sieve[:2]=b'\0\0'
for j in range(2,isqrt(M)+1):
 if sieve[j]:sieve[j*j:M+1:j]=b'\0'*(((M-j*j)//j)+1)
primes=[j for j in range(13,M+1,2) if sieve[j]]
counts=dict(q_total=0,first_four_deficient=0,finite_a=0,stable_tail=0,stable_nonprime=0,stable_occupied=0,stable_prime_fresh=0,stable_coprime=0)
max_a0=0; max_m=0; a0_six=0; first_prime=[]
single_prime=single_div=single_match=0; pretests=[]
for omitted in bases:
 t=T//(omitted**2);s=S//(omitted*omitted+omitted+1)
 A=77*t;B=64*s;D=A-B
 bound=(2*B+isqrt(4*B*B+4*D*A))//(2*D)
 while D*bound*bound-2*B*bound-A>=0:bound-=1
 occupied=set(bases)-{omitted}|{67}
 for q in primes:
  if q>bound:break
  if q in occupied or q in (3,5,7,11,67):continue
  counts['q_total']+=1
  x=q**4;fs=(q**5-1)//(q-1);G=A*x-B*fs
  if G<=0:continue
  assert G>1
  counts['first_four_deficient']+=1
  h=A*(q-1)-B*q
  assert h!=0
  if h<0:
   counts['finite_a']+=1;continue
  counts['stable_tail']+=1
  m=(A*(q-1)-1)//h  # ceil(A(q-1)/h)-1
  numerator=m*B;denom=A*(q-1)-m*h
  a0=0;z=1
  while denom*z<numerator:
   z*=q;a0+=1
  a0=max(4,a0+(a0%2));max_a0=max(max_a0,a0);max_m=max(max_m,m);a0_six += (a0==6)
  if a0==6:
   F=B*fs
   pretests.append((omitted,q,(F-1)%G==0,((F-1)//G)))
  # The only possible singleton in the stable tail is m−1.
  r=m-1
  if r>q and r not in occupied and r not in (3,5,7,11,67) and isprime(r):
   single_prime+=1
   Ap=A*r;Bp=B*(r+1);C=Bp*q-Ap*(q-1);num=Bp+q-1
   if C and num%C==0:
    single_div+=1;power=num//C;a=0
    while power>0 and power%q==0:power//=q;a+=1
    if power==1 and a>=a0 and a%2==0:
     single_match+=1;print('MATCH',omitted,q,a,r,flush=True)
  # m must be the unique terminal prime whenever b>=2 and a>=a0.
  if m<=q or not isprime(m):counts['stable_nonprime']+=1
  elif m in occupied or m in (3,5,7,11,67):counts['stable_occupied']+=1
  else:
   counts['stable_prime_fresh']+=1
   if B%q and B%m: counts['stable_coprime']+=1
   if len(first_prime)<8:first_prime.append((omitted,q,m,a0))
print(counts,'max even a0',max_a0,'number at 6',a0_six,'max m',max_m)
print('sample surviving tails (omitted,q,terminal,a0):',first_prime)

print('singleton candidates, divisible, solutions',single_prime,single_div,single_match,'pre-tail',pretests)
