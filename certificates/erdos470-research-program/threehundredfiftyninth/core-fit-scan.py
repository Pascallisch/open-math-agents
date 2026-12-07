"""Finite controls for R358: exact odd cores and saturable escaped prime pairs."""
from bisect import bisect_right
from collections import Counter
from array import array
from math import isqrt
import sys

limit = int(sys.argv[1]) if len(sys.argv)>1 else 2_000_000
sig = array('I',[0]) * ((limit+1)//2)
for m in range(1,limit+1,2):
    for n in range(m,limit+1,2*m):
        sig[n//2] += m
primes = bytearray(b'\1')*(2*limit+16)
primes[:2]=b'\0\0'
for m in range(2,isqrt(len(primes)-1)+1):
    if primes[m]:
        primes[m*m::m]=b'\0'*((len(primes)-1-m*m)//m+1)
primes=[i for i in range(3,len(primes),2) if primes[i]]

def ppd(n):
    lo=[m for m in range(1,isqrt(n)+1,2) if n%m==0]
    return sorted((set(lo)|{n//m for m in lo})-{n})

count=Counter()
failing=[]
for A in range(3,limit+1,2):
    excess=2*A-sig[A//2]
    if excess<=0: continue
    for d in (2,3):
        if excess%d: continue
        h=excess//d
        if h<3 or A%h: continue
        a=A//h
        s=a-d
        if s<4: continue
        S=a+s
        start=bisect_right(primes,s+1)
        stop=bisect_right(primes,S)
        outs=[]
        for i in range(start,stop):
            p=primes[i]
            if A%p==0: continue
            j=i+1
            while A%primes[j]==0:j+=1
            q=primes[j]
            if S*p*q > 2*a*(p-1)*(q-1):
                outs.append((p,q))
        if not outs: continue
        count[d,'saturable cores']+=1
        Ds = ppd(A)
        assert sum(Ds)==h*s
        bits=1
        delta=total=0
        for c in Ds:
            bits|=bits<<c
            delta=max(delta,c-total)
            total+=c
        lattice=((1<<(total+h))-1)//((1<<h)-1)
        if bits&lattice!=lattice: continue
        count[d,'lattice cores']+=1
        g=(((1<<(total//2+1))-1)&~bits).bit_length()
        for p,q in outs:
            count[d,'p bases']+=1
            fit = p*delta<=h*s-2*g+1
            repair=any(h*(d-1)+g<=c*p<=h*(s+1)-g for c in Ds)
            W=h*s-2*g
            C=g+(max(0,g-h*(S-p+1))+p-2)//(p-1)
            new_fit=p<=W+1 and p*W>=A
            new_repair=any(h*(d-1)+C<=c*p<=h*(s+1)-C for c in Ds)
            count[d,'new failures']+=not (new_fit and new_repair)
            if fit and repair:continue
            count[d,'fit failures']+=not fit
            count[d,'repair failures']+=not repair
            count[d,'old failures recovered']+=new_fit and new_repair
            if len(failing)<20:
                failing.append((A,h,d,p,q,g,delta,fit,repair,new_fit and new_repair))
print('limit',limit)
for key,value in sorted(count.items()):print(key,value)
for item in failing:print('old failure A,h,d,p,q,g,Delta,center,coin,new pass',item)
