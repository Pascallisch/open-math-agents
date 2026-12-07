"""Search only for illustrative arithmetic controls, not a proof by enumeration."""
from array import array
from math import gcd,isqrt
from bisect import bisect_left
from sys import argv
n=int(argv[1]) if len(argv)>1 else 450_000
sig=array('I',[0])*((n+1)//2)
for i in range(1,n+1,2):
    for j in range(i,n+1,2*i):sig[j//2]+=i
primes=bytearray(b'\1')*(2*n+2);primes[:2]=b'\0\0'
for p in range(2,isqrt(len(primes)-1)+1):
    if primes[p]:primes[p*p::p]=bytes((len(primes)-1-p*p)//p+1)
pl=[i for i in range(3,len(primes),2) if primes[i]]
def divisors(n):
    low=[d for d in range(1,isqrt(n)+1) if n%d==0]
    return sorted(set(low)|{n//d for d in low})
def lattice(j,k): return ((1<<(j*(k+1)))-1)//((1<<j)-1)
hits=[]
for A in range(9,n+1,2):
    Q=sig[A//2]
    if Q>=2*A:continue
    g0=gcd(A,Q)
    if g0<9:continue
    hs=divisors(g0)
    if len(hs)<3:continue
    D=divisors(A)[:-1]
    sumset=1
    raw_s=Q-A
    for c in D:sumset|=sumset<<c
    missing=((1<<(raw_s//2+1))-1)&~sumset
    g1=missing.bit_length()
    for h in hs[2:]:
        a=A//h;S=Q//h;s=S-a;d=a-s
        if s<4 or sumset&lattice(h,s)!=lattice(h,s):continue
        for j in hs[1:]:
            if j>=h or h%j:continue
            miss=(~sumset & lattice(j,raw_s//(2*j))).bit_length()
            g=(miss-1)//j+1 if miss else 1
            W=raw_s//j-2*g
            if W<=s:continue
            cs=[c for c in D if c<h and c%j==0]
            if not cs:continue
            for p in pl[bisect_left(pl,s+2):bisect_left(pl,min(W+1,S+1)+1)]:
                if A%p==0 or p*W<A//j:continue
                delta=S-p+1
                C=g+(max(0,g-(h//j)*delta)+p-2)//(p-1)
                c=next((c for c in cs if h*(d-1)+j*C<=c*p<=h*(s+1)-j*C),None)
                if c is None:continue
                # Seek examples not certified by the ordinary R359 test for any coin.
                C1=g1+(max(0,g1-h*delta)+p-2)//(p-1)
                W1=raw_s-2*g1
                if p<=W1+1 and p*W1>=A and any(h*(d-1)+C1<=z*p<=h*(s+1)-C1 for z in D):continue
                for q in pl[:300]:
                    if A%q==0 or p==q:continue
                    if Q*(p+1)*(q+1)<=2*A*p*q:break
                    if Q*(p+1)>=2*A*p or Q*(q+1)>=2*A*q:continue
                    N=A*p*q
                    prim=all(sum(divisors(N//r))<2*(N//r) for r in D+[p,q] if r>1 and primes[r])
                    print(A,h,j,p,q,c,'d',d,'g',g,'W',W,'old g/w',g1,W1,'strict',prim,flush=True)
                    hits.append((A,h,j,p,q))
                    break
                if hits and hits[-1][0]==A:break
            if hits and hits[-1][0]==A:break
        if len(hits)>=10:break
    if len(hits)>=10:break
print('control count',len(hits))
