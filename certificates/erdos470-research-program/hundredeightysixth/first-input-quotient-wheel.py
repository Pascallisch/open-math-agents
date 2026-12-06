"""Necessary joint absolute quotient residues for a marked input prime."""
from math import gcd,isqrt
B=9*313*17047**4*2159636974787**2
S=2*13*157*95467*84453435623223761*48854911779665276071
Z=S//2
M=32*B*Z
assert gcd(B,Z)==1
w=[M//m*pow(M//m,-1,m) for m in (B,Z,32)]

def sigma_power(q,e,m):
    # Sum 1+...+q^e modulo m without a division by q-1.
    r=0;p=1;a=1;t=q%m
    n=e+1
    while n:
        if n&1:r=(r+p*a)%m;p=p*t%m
        t,a=t*t%m,a*(1+t)%m
        n>>=1
    return r

N=1_000_000
p=bytearray(b'\1')*(N+1);p[0]=p[1]=0
for j in range(2,isqrt(N)+1):
    if p[j]:p[j*j::j]=b'\0'*((N-j*j)//j+1)
best=None;count=0
for q in range(69,N+1):
    if not p[q] or gcd(q,B*Z)!=1:continue
    F=sigma_power(q,312,B)
    if gcd(F,B)!=1:continue
    h=sum(c*r for c,r in zip(w,(-4*q*pow(F,-1,B),-4*(q-1)*pow(q,-312,Z),13)))%M
    assert h>0 and (h*F+4*q)%B==0 and (h*pow(q,312,Z)+4*(q-1))%Z==0
    count+=1
    row=(h,q)
    if best is None or row<best:best=row
print('modulus', M)
print('marked prime cap',N,'eligible',count,'least positive quotient and its marked prime',best)
for q in (71,101,113,157):
 if gcd(q,B*Z)==1:
  F=sigma_power(q,312,B)
  if gcd(F,B)==1:print(q,sum(c*r for c,r in zip(w,(-4*q*pow(F,-1,B),-4*(q-1)*pow(q,-312,Z),13)))%M)
