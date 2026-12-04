"""Independent all-exponent last-block audit after checkpoint 8's escaped small prefixes."""
from collections import Counter
from itertools import combinations
from math import prod, isqrt
from sympy import isprime


def divisors(n):
    return sorted({j for i in range(1,isqrt(n)+1) if not n%i for j in (i,n//i)})


def bits(ds):
    b=1
    for d in ds:b |= b<<d
    return b


def greedy(large,small,target):
    low=bits(small)
    for floor in (0,2,10,50,100,200,500,1000,(low.bit_length()-1)//2):
        rem=target
        for d in large:
            if d<=rem-floor:rem-=d
        if rem<low.bit_length() and (low>>rem)&1:return True
    return False


def check():
    counts=Counter(); tried=Counter(); maxima={}; outliers=[]
    allh={}
    for c,window in ((315,60),(1155,15),(1365,15)):
        core=divisors(c);s0=sum(core)-c
        primes=[i for i in range(s0-4,s0+window+300) if isprime(i) and c%i]
        for q in [p for p in primes if p<s0+window]:
            for k in range(3):
                for extra in combinations([r for r in primes if q<r<q+300],k):
                    P=(q,)+extra; h=c*prod(P); S=sum(core)*prod(r+1 for r in P)
                    if S>=2*h:continue
                    assert h not in allh
                    allh[h]=(c,P,S)
    for h,(c,P,S) in allh.items():
        d=2*h-S; p=S//d+1; R=S-(p-1)*d
        counts["distinct_deficient"]+=1
        if R==0:
            # p-1 is the (possible) perfect singleton, p never reaches abundance.
            counts["integral_saturation"]+=1
            continue
        if p<=P[-1] or not isprime(p):
            counts["out_of_order_or_composite"]+=1
            continue
        old=-d; a=0
        while old<0:
            old=p*old+S; a+=1
        counts["perfect" if old==0 else "abundant"]+=1
        if not old:continue
        assert 2<=a and 0<old<S
        tried[a]+=1
        divh=divisors(c)
        for r in P:divh+= [r*x for x in divh]
        assert len(divh)==len(set(divh)) and sum(divh)==S
        vals=list(v for v in divh if v<=old)
        big=sorted((v for v in vals if v>c),reverse=True)
        small=[v for v in vals if v<=c]
        if greedy(big,small,old):
            counts["core_rows"]+=1
        else:
            for j in range(1,a+1):
                vals.extend(p**j*v for v in divh if p**j*v<=old)
            assert len(vals)==len(set(vals))
            for cap in (c,2000,5000,12000,30000):
                if greedy(sorted((v for v in vals if v>cap),reverse=True),[v for v in vals if v<=cap],old):
                    counts["scaled_rows"]+=1
                    break
            else:outliers.append((h,p,a,old))
        maxima["p"]=max(maxima.get("p",0),p)
        maxima["E"]=max(maxima.get("E",0),old)
    print("all-prefix decisions",dict(counts))
    print("first-abundant exponent histogram",dict(tried),"maximum checks",maxima)
    print("uncertified",len(outliers),outliers[:15])
    assert not outliers
if __name__=="__main__":check()
