"""Independently prove the minimum three-prime deficit using residues and direct primality."""
from array import array
from bisect import bisect_left,bisect_right
from math import gcd,isqrt
A=21685120
B=21686049
def sieve(limit):
    flags=bytearray([1])*((limit+1)//2)
    flags[0]=0
    for i in range(1,(isqrt(limit)+1)//2):
        if flags[i]:
            p=2*i+1;j=p*p//2
            flags[j::p]=bytes((len(flags)-1-j)//p+1)
    return array('I',(2*i+1 for i in range(3,len(flags),3) if flags[i] and gcd(2*i+2,B)==1))
def top(b,a,k,lo,H):
    hi=max(lo,2)
    while a*hi**k-b*(hi+1)**k<=H:hi*=2
    lt=lo-1
    while lt+1<hi:
        p=(lt+hi)//2
        if a*p**k-b*(p+1)**k<=H:lt=p
        else:hi=p
    return lt
def verify(H):
    minp=A//(B-A)+1;maxp=top(A,B,3,minp,H)
    ps=[p for p in sieve(maxp) if p>=minp and gcd(B*p,A*(p+1))==1]
    rows=[]
    for p in reversed(ps):
        z=A*(p+1);w=B*p
        lo=max(p+1,z//(w-z)+1);hi=top(z,w,2,lo,H)
        if lo<=hi:rows.append((p,lo,hi))
    allq=sieve(max(hi for _,_,hi in rows))
    found=[];integers=0;compatible=0;maxr=0
    for p,lo,hi in rows:
        for i in range(bisect_left(allq,lo),bisect_right(allq,hi)):
            q=allq[i];a=B*p*q;b=A*(p+1)*(q+1);d=a-b
            if gcd(a,b)!=1:continue
            compatible+=1
            start=max(1,d*(q+1)-b);period=6*d
            start+=(d-b-start)%period
            for h in range(start,H+1,period):
                r=(h+b)//d
                if gcd(a*r,b*(r+1))!=1:continue
                integers+=1;maxr=max(maxr,r)
                if all(r%k for k in range(2,isqrt(r)+1)):found.append((h,p,q,r))
    print('checked fixed deficit interval 1 to',H,'all p',minp,maxp,'compatible (p,q)',compatible,'admissible integers r',integers,'max trial-primality input',maxr)
    print('prime triples',found)
    assert found==[(384331,23761,1327561,728549539)]
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    verify(384331)
