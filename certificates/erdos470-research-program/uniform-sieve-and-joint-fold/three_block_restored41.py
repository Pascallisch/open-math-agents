"""Exact three-block slice: omitted old base restored with exponent one."""
from pathlib import Path
from runpy import run_path
from math import isqrt
from sympy import isprime
# Positive algebraic control, independent of the six-excess cores.
A0,B0,q0,r0=401,278,5,7
w0=(q0-1)*(r0-1);C0=B0*q0*r0-A0*w0
K0=w0*(B0*q0*r0+A0*(B0-w0))
assert (C0*q0**2-B0*r0)*(C0*r0**2-B0*q0)==K0
old=run_path(str(Path(__file__).with_name('abundance-control.py')))
bases=old['bases'];T,S=old['verify'](bases)
for u in bases:
 t0=T//u; s0=S//(u*u+u+1)*(u+1)
 assert (77*t0-64*s0>0)==(u==41)
print('Restored singleton prefixes: 60 nondeficient; only 41 remains.')
M=18000; sieve=bytearray(b'\1')*(M+1);sieve[:2]=b'\0\0'
for j in range(2,isqrt(M)+1):
 if sieve[j]:sieve[j*j:M+1:j]=b'\0'*(((M-j*j)//j)+1)
primes=[j for j in range(13,M+1,2) if sieve[j]]
counts=dict(q_total=0,first_four_deficient=0,finite_a=0,stable_tail=0,stable_nonprime=0,stable_occupied=0,stable_prime_fresh=0,stable_coprime=0)
max_a0=0; max_m=0; a0_six=0; first_prime=[]
trials=divides=matches=0;max_exp=0
small_def=small_single=small_repeated=0; singleton_candidates=singleton_div=0
for omitted in [41]:
 t=T//omitted;s=S//(omitted*omitted+omitted+1)*(omitted+1)
 A=77*t;B=64*s;D=A-B
 bound=(2*B+isqrt(4*B*B+4*D*A))//(2*D)
 while D*bound*bound-2*B*bound-A>=0:bound-=1
 occupied=set(bases)|{67}
 for q in primes:
  if q>bound:break
  if q in occupied or q in (3,5,7,11,67):continue
  counts['q_total']+=1
  # Check the two exceptional smaller odd exponents directly.
  for a in (1,2,3,4):
   xa=q**a; Fsmall=B*(q*xa-1)//(q-1); Gsmall=A*xa-Fsmall
   if Gsmall<=0:continue
   small_def+=1
   if (Fsmall-1)%Gsmall==0:
    r=(Fsmall-1)//Gsmall
    if r>q and r not in occupied and isprime(r):small_single+=1
   r=Fsmall//Gsmall+1
   if r>q and r not in occupied and isprime(r):
    den=A*xa-r*Gsmall;num=Fsmall+r-1
    if den>0 and num%den==0:
     power=num//den; b=0
     while power>0 and power%r==0: power//=r;b+=1
     if power==1 and b>=2:small_repeated+=1
  x=q**5;fs=(q**6-1)//(q-1);G=A*x-B*fs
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
  a0=max(5,a0);max_a0=max(max_a0,a0);max_m=max(max_m,m);a0_six += (a0==7)
  
  if a0>5:print('PRETAIL ODD',omitted,q,a0,flush=True)
  assert a0==5
  r=m-1
  if r>q and r not in occupied and isprime(r):
   singleton_candidates+=1
   Ap=A*r; Bp=B*(r+1); C1=Bp*q-Ap*(q-1); num=Bp+q-1
   if C1 and num%C1==0:singleton_div+=1
  # m must be the unique terminal prime whenever b>=2 and a>=a0.
  if m<=q or not isprime(m):counts['stable_nonprime']+=1
  elif m in occupied or m in (3,5,7,11,67):counts['stable_occupied']+=1
  else:
   counts['stable_prime_fresh']+=1
   if B%q and B%m:
    counts['stable_coprime']+=1
    w=(q-1)*(m-1);C=B*q*m-A*w;K=w*(B*q*m+A*(B-w))
    assert C and K
    X=q**a0; a=a0; limit=(abs(K)+B*m)//abs(C)
    while X<=limit:
     trials+=1; max_exp=max(max_exp,a)
     u=C*X-B*m
     if u and K%u==0:
      divides+=1;v=K//u
      if (v+B*q)%C==0:
       y=(v+B*q)//C; b=0
       while y>0 and y%m==0:y//=m;b+=1
       if y==1 and b>=2:
        matches+=1; print('MATCH',omitted,q,a,m,b,flush=True)
     X*=q;a+=1
   if len(first_prime)<8:first_prime.append((omitted,q,m,a0))
print(counts,'max stabilization exponent',max_a0,'number at 7',a0_six,'max m',max_m)
print('sample surviving tails (omitted,q,terminal,a0):',first_prime)

print('exponents 1 through 4: deficient, singleton, repeated',small_def,small_single,small_repeated)
print('all tails: singleton candidates/divisible',singleton_candidates,singleton_div,'repeated divisibility trials',trials,'divisible',divides,'solutions',matches,'maximum exponent',max_exp)
