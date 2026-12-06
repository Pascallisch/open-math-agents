#!/usr/bin/env python3
"""Replay the inverse window search against a direct sum-of-divisors sieve."""
from collections import defaultdict
from itertools import combinations
from math import comb, gcd, isqrt, prod

limit = 56000
sigma = [0] * (limit + 1)
for d in range(1, limit + 1, 2):
    for n in range(d, limit + 1, 2*d):
        sigma[n] += d

def factor_digest(n):
    ans = []
    sig = 1
    for p in range(3, isqrt(n) + 1, 2):
        if p*p > n:
            break
        b = series = 1
        while n % p == 0:
            n //= p
            b *= p
            series += b
        if b > 1:
            ans.append(b)
            sig *= series
    if n > 1:
        ans.append(n)
        sig *= n+1
    return sig, ans

trial = {n: factor_digest(n) for n in range(1,limit+1,2)}
by_block = {n: item[1] for n,item in trial.items()}
def ceildiv(x,y):
    return -(-x//y)

def core_bound(X,T,Q):
    a,b=0,0
    z=1
    while z<T:
        z*=Q
        a+=1
    z=1
    while z*T*Q<=X:
        z*=Q
        b+=1
    return comb(a+b,a)

tests = hits = prefix_checks = saturation_checks = 0
maximum_n = 0
distinct_hits = set()
for X,W in ((50,100),(100,100),(180,60),(350,105),(370,174),(900,100),(3100,360),(5800,1850),(8000,3200),(8900,100),(11400,500),(16900,1700),(22000,7000),(30000,3200),(40500,4500),(43050,100),(50000,6000)):
    actual = defaultdict(list)
    for n in range(X | 1, X+W, 2):
        e=sigma[n]-2*n
        if 0<e and e*W<X*X:
            actual[e].append(n)
    selected = set(sorted(actual)[:15]) | {1,2,6,10,18,30,270}
    for e in sorted(selected):
        T=1+isqrt(e*W)
        if T>X:
            continue
        for Q in (7,25,49,81,131,256):
            all_cores=[H for H in range(T | 1,min(T*Q,X+W),2)
                       if max(by_block[H],default=1)<=Q]
            expected={n for n in actual[e] if max(by_block[n],default=1)<=Q}
            found=set()
            for H in all_cores:
                S=trial[H][0]
                g=gcd(S,2*H)
                if e%g:
                    continue
                M=S//g
                low=ceildiv(X,H)
                high=(X+W-1)//H
                assert M>high-low
                residue=(- (e//g)*pow(2*H//g,-1,M)) % M if M>1 else 0
                v=low+(residue-low)%M
                if v<=high and v%2 and gcd(v,H)==1 and max(by_block[v],default=1)<=Q and trial[v][0]*S-2*H*v==e:
                    found.add(H*v)
            assert expected==found,(X,W,e,Q,expected,found)
            tests+=1
            hits+=len(found)
            distinct_hits.update(found)
            multiplicity=core_bound(X,T,Q)
            assert len(found)*multiplicity<=len(all_cores)
            for n in found:
                maximum_n=max(maximum_n,n)
                pp=by_block[n]
                distinct=set()
                for i in range(1,len(pp)+1):
                    for sub in combinations(pp,i):
                        h=prod(sub)
                        if T<=h<T*Q and h//max(sub)<T:
                            distinct.add(h)
                assert len(distinct)>=multiplicity
                prefix_checks+=1
                saturation_checks+=len(distinct)
assert {8925, 43065} <= distinct_hits
print(f"{tests} exact inverse-vs-direct windows, {hits} positive controls with repetition ({len(distinct_hits)} distinct)")
print(f"{prefix_checks} actual prefix multiplicity checks, {saturation_checks} distinct stopping cores with repetition; max N={maximum_n}")
