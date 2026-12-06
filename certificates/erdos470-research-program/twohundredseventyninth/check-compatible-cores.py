#!/usr/bin/env python3
"""Independent trial factor inversion against a direct odd divisor sum sieve."""
from functools import cache
from itertools import permutations
from math import comb, factorial, gcd, isqrt

LIM=375000
direct=[0]*(LIM+1)
for d in range(1,LIM+1,2):
    for n in range(d,LIM+1,2*d):
        direct[n]+=d

def least(n):
    for r in range(2,isqrt(n)+1):
        if n%r==0:
            return r
    return n

@cache
def factor_data(n):
    ans=[]
    sig=1
    for p in range(3,isqrt(n)+1,2):
        if p*p>n:
            break
        e,q,s=0,1,1
        while n%p==0:
            n//=p
            q*=p
            s+=q
            e+=1
        if e:
            d=(e+1)//least(e+1)
            u=p**(d-1)
            ans.append((p,e,q,u,q//u))
            sig*=s
    if n>1:
        ans.append((n,1,n,1,n))
        sig*=n+1
    return sig,tuple(ans),max((q for _,_,q,_,_ in ans),default=1),max((j for _,_,_,_,j in ans),default=1)

def endpoint_counts(X,T,Q,J):
    a=b=0
    z=1
    while z<T:
        z*=Q
        a+=1
    z=1
    while z*T*J<=X:
        z*=Q
        b+=1
    ap,bp=max(0,a-1),max(0,b-1)
    return min(comb(a+b,a),(ap+bp+1)*comb(ap+bp,ap))

def profiles(n,T,Q,J):
    _,blocks,_,_=factor_data(n)
    counts={}
    for order in permutations(blocks):
        H=1
        for _,_,_,u,j in order:
            if H*u>=T:
                H*=u
                break
            H*=u
            H*=j
            if H>=T:
                break
        assert T<=H<T*J and n%H==0
        sH,_,qH,jH=factor_data(H)
        assert direct[n]%sH==0 and qH<=Q and jH<=J
        counts[H]=counts.get(H,0)+1
    r=len(blocks)
    for H,count in counts.items():
        full=sum(H%q==0 for _,_,q,_,_ in blocks)
        partial=sum(H%p==0 and H%q!=0 for p,_,q,_,_ in blocks)
        assert partial<=1
        last=r-full-partial
        assert count<=factorial(full)*factorial(last)
    assert sum(counts.values())==factorial(r)
    return len(counts)

cases=[
    (90,150),(350,120),(580,230),(910,100),(3100,650),(7300,260),(8900,80),
    (10000,1000),(16600,900),(43030,67),(50000,2000),
    (351331,40),(371910,30)
]
caps=[(7,7),(13,9),(27,9),(49,25),(81,43),(131,101),(256,131),(551,551)]
tests=positives=nonunitary=profiles_count=excess_hits=0
distinct=set()
strict_control=False
for X,W in cases:
    nset=range(X|1,X+W,2)
    Es={direct[n]-2*n for n in nset}
    Es={e for e in Es if e>0 and e*W<X*X}
    for E in sorted(set(sorted(Es)[:10])|{1,2,6,10,18,30,150,270}):
        T=1+isqrt(E*W)
        if T>X:
            continue
        target={n for n in nset if direct[n]-2*n==E}
        for Q,J in caps:
            expected={n for n in target if factor_data(n)[2]<=Q and factor_data(n)[3]<=J}
            found={}
            corecount=0
            for H in range(T|1,min(T*J,X+W),2):
                S,_,QH,JH=factor_data(H)
                if QH>Q or JH>J:
                    continue
                corecount+=1
                g=gcd(2*H,S)
                if E%g:
                    continue
                M=S//g
                low=(X+H-1)//H
                high=(X+W-1)//H
                assert M>high-low
                res=(-(E//g)*pow(2*H//g,-1,M))%M if M>1 else 0
                v=low+(res-low)%M
                if v<=high and v%2==1:
                    n=H*v
                    sn,_,qn,jn=factor_data(n)
                    if qn<=Q and jn<=J and sn-2*n==E:
                        assert sn%S==0
                        found.setdefault(n,[]).append(H)
                        nonunitary+=gcd(H,v)>1
                        if n==945 and H==105 and Q==27 and J==9 and W==100:
                            assert T==55 and T*J==495 and T*Q==1485
                            assert gcd(H,v)==3 and S*factor_data(v)[0]!=sn
                            strict_control=True
            assert set(found)==expected,(X,W,E,Q,J,set(found),expected)
            m=endpoint_counts(X,T,Q,J)
            assert m*len(expected)<=corecount
            for n,cores in found.items():
                stop_count=profiles(n,T,Q,J)
                assert m<=stop_count<=len(cores)
                profiles_count+=1
            tests+=1
            positives+=len(found)
            excess_hits+=bool(found)
            distinct.update(found)
assert {945,7425,8925,43065,351351,371925}<=distinct
assert strict_control
print(f"{tests} inverse windows agree with direct odd divisor sums; {excess_hits} nonempty")
print(f"{positives} hits ({len(distinct)} distinct); {profiles_count} prefix probability replays")
print(f"{nonunitary} genuine nonunitary accepted-core occurrences, with repetition")
print("N=945, E=30, H=105, V=9; new upper width 495 vs 1485 with whole blocks")
