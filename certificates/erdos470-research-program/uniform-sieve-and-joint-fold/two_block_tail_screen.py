"""Saturation-tail screen; no search over exponent bands."""
from pathlib import Path
from runpy import run_path
from math import isqrt
from sympy import isprime
old=run_path(str(Path(__file__).with_name('abundance-control.py')))
bases=old['bases'];T,S=old['verify'](bases)
M=18000; sieve=bytearray(b'\1')*(M+1);sieve[:2]=b'\0\0'
for j in range(2,isqrt(M)+1):
 if sieve[j]:sieve[j*j:M+1:j]=b'\0'*(((M-j*j)//j)+1)
primes=[j for j in range(13,M+1,2) if sieve[j]]
counts=dict(q_total=0,first_four_deficient=0,finite_a=0,stable_tail=0,stable_nonprime=0,stable_occupied=0,stable_prime_fresh=0,stable_coprime=0)
max_a0=0; max_m=0; a0_six=0; first_prime=[]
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
  # m must be the unique terminal prime whenever b>=2 and a>=a0.
  if m<=q or not isprime(m):counts['stable_nonprime']+=1
  elif m in occupied or m in (3,5,7,11,67):counts['stable_occupied']+=1
  else:
   counts['stable_prime_fresh']+=1
   if B%q and B%m: counts['stable_coprime']+=1
   if len(first_prime)<8:first_prime.append((omitted,q,m,a0))
print(counts,'max even a0',max_a0,'number at 6',a0_six,'max m',max_m)
print('sample surviving tails (omitted,q,terminal,a0):',first_prime)
