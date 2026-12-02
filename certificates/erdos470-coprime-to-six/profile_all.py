"""Unrestricted positive excess in the 3-free Euler-form class, via proper-divisor intervals."""
from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache
from math import gcd,isqrt,prod
from bisect import bisect_right

@lru_cache(maxsize=30000)
def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
@lru_cache(maxsize=100000)
def suffix(last,r,need):
    l=1
    for i in range(r):
        last+=2
        while not prime(last):last+=2
        l*=last if i==r-1 and need else last**2
    return l

def divisor_list(blocks):
    ds=[1]
    for p,a in blocks:
        old=ds[:];v=1
        for _ in range(a):
            v*=p;ds.extend(x*v for x in old)
    ds.sort();return ds

@lru_cache(maxsize=35000)
def seed_profile(blocks):
    ds=divisor_list(blocks);M=ds.pop();T=sum(ds)
    suffix_gap=[0]*len(ds);cum=T;h=-T
    for i in reversed(range(len(ds))):
        cum-=ds[i];h=max(h,ds[i]-cum);suffix_gap[i]=h
    gap=h;B=0;bits=1
    for i,d in enumerate(ds):
        if B>65536:break
        bits|=bits<<d;B+=d
        if B<160:continue
        missing=(~bits)&((1<<(B//2+1))-1);L=max(1,missing.bit_length());
        if 2*L<=B and (i+1==len(ds) or suffix_gap[i+1]<=1-2*L):
            assert L<=M
            return M,T,L,gap
    return None

def solve(k,X,report):
    c=Counter();bad=[];loose=[]
    def rec(m,s,blocks,r,need,cert):
        last=blocks[-1][0] if blocks else 3
        if m*suffix(last,r,need)>X:return
        c['prefix']+=1
        if not cert and len(blocks)>=3:cert=seed_profile(blocks)
        if s>=2*m:
            excess=s-2*m
            if not excess or (cert and cert[2]<=excess<=cert[1]-cert[2]):
                c['semiperfect prefix']+=1;return
            ds=divisor_list(blocks)[:-1]
            if excess<262145:
                bits=1;mask=(1<<(excess+1))-1
                for d in ds:
                    if d>excess:break
                    bits|=(bits<<d)&mask
                    if (bits>>excess)&1:c['direct semiperfect']+=1;return
            raise ValueError(('check nondeficient prefix',blocks,excess,cert))
        if r==1:
            qmax=min((2*m-1)//(2*m-s), X//m if need else isqrt(X//m))
            if qmax<=last:return
            if cert:
                M,T,L,g=cert
                if qmax*g<=T-2*L+1:
                    assert L<=262144
                    c['large excess terminal']+=1;c['largest margin']=max(c['largest margin'],L);return
            if len(bad)<10:bad.append((blocks,qmax,cert));
            c['unclosed']+=1;return
        p=last+2
        while m*p**(2*r-int(need))<=X and s*p**r>2*m*(p-1)**r:
            if prime(p):
                for use in (False,True):
                    if use and (not need or p%4!=1):continue
                    after=need and not use;a=1 if use else 2;step=4 if use else 2
                    while m*p**a*suffix(p,r-1,after)<=X:
                        t=p**a;sv=(t*p-1)//(p-1);new=None
                        if cert and p*cert[3]<=cert[1]-2*cert[2]+1:new=(cert[0],cert[1]*sv,cert[2],cert[3])
                        rec(m*t,s*sv,blocks+((p,a),),r-1,after,new);a+=step
            p+=2
    rec(1,1,(),k,True,None)
    print('k',k,dict(c),flush=True)
    if bad:print('unclosed examples',bad,flush=True)
    return c['unclosed']

if __name__=='__main__':
    pa=ArgumentParser();pa.add_argument('digits',type=int);args=pa.parse_args();X=10**args.digits;k=7;u=0
    while suffix(3,k,True)<=X:
        assert k<=19 # The saturated abundancy of up to 16 primes all at least 13 is less than 2.
        u+=solve(k,X,True);k+=1
    print('first impossible k',k,'minimum',suffix(3,k,True),'unclosed total',u,flush=True)
