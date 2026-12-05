#!/usr/bin/env python3
from bisect import bisect_right
from math import gcd,isqrt

def divisors(n):return [d for d in range(1,n+1) if n%d==0]
limit=30000
prime=bytearray(b'\1')*(limit+1);prime[:2]=b'\0\0'
for p in range(2,isqrt(limit)+1):
 if prime[p]:prime[p*p::p]=bytes((limit-p*p)//p+1)
ps=[p for p in range(3,limit+1) if prime[p]]
cores=certs=band=0;eligible=[];original=set();reflected=set()
for M in range(15,3000,2):
 ds=divisors(M);s=sum(ds[:-1]);g=M-s
 if s<20 or g<=0:continue
 A=1
 for d in ds[:-1]:A|=A<<d
 holes=((1<<(s+1))-1)^A
 if A&3!=3 or holes&(holes<<1) or holes&(holes<<2):continue
 H=[h for h in range(s//2+1) if holes>>h&1];F=max(H,default=-1)+1;L=s-2*F+1
 if L<3 or not H:continue
 cores+=1;Y=A|(A<<M);S=M+s;d=gcd(M,S)
 for p in ps:
  if p>g+2*max(H):break
  if M%p==0:continue
  for h in H:
   if 2*p<=s-h or not (0<p-h<g or p-h-g in H):continue
   n=p+s-h;nr=M+h;certs+=1
   assert n+nr==S+p and 0<n<3*p
   if n%d==0 and (n%2==0 or isqrt(M)**2==M):original.add((M,p,n))
   if not (0<nr<3*p):continue
   band+=1
   assert ((Y|(Y<<p))>>n)&1==0 and ((Y|(Y<<p))>>nr)&1==0
   if nr%d or (nr%2 and isqrt(M)**2!=M):continue
   x=S*p;y=2*M*(p-1)
   if x>y:k=0
   else:
    start=bisect_right(ps,nr)
    for k in range(1,1001):
     r=ps[start+k-1];x*=r;y*=r-1
     if x>y:break
    else:raise AssertionError('prime table insufficient')
   eligible.append((k,M,p,h,n,nr));reflected.add((M,p,nr))
assert (cores,certs,band,len(eligible))==(36,4588,1750,21)
assert len({(M,h,nr) for k,M,p,h,n,nr in eligible})==8
assert len(reflected&original)==14 and len(reflected-original)==7
odd=[t for t in eligible if t[-1]%2]
assert len(odd)==4 and {(t[1],t[-1]) for t in odd}=={(225,261),(225,281)}
assert pow((-2*261)%13,6,13)==12 and pow((-2*281)%31,15,31)==30
new_even=sorted(t for t in (reflected-original) if t[2]%2==0)
assert new_even==[(225,p,292) for p in (101,103,107,109,113)]
assert min(k for k,*rest in eligible)==32
print('cores, first-row certificates, both-target band, screened:',cores,certs,band,len(eligible))
print('distinct targets:',len({(M,h,nr) for k,M,p,h,n,nr in eligible}),'odd:',len(odd),'old/new:',len(reflected&original),len(reflected-original))
print('new even (M,p,E):',new_even)
print('odd eliminated by exact output characters:',[(225,261,13),(225,281,31)])
print('rank estimates (k,M,p,h,n,nref):')
for row in sorted(eligible):print(row)
