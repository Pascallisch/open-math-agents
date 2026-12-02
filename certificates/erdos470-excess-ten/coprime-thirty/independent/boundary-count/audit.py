"""Edge disjunction, exact interval union, and an independent square-class census."""
from functools import cache
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from check import MANDATORY  # the claimed mandatory list is an input to test


def primes(n):
    mark=bytearray(b'\1')*(n+1)
    for q in range(2,isqrt(n)+1):
        if mark[q]:mark[q*q::q]=bytes((n-q*q)//q+1)
    return [p for p in range(7,n+1) if mark[p]]


def feasible(available,k,num,den,odd,unbounded=False):
    # Search for a compatible support beating num/den. Rather than choosing
    # primes in numerical order, split on a single conflicting pair a,b.
    @cache
    def solve(free):
        lowest=free[:k]
        if len(lowest)<k:
            assert not unbounded
            return False
        left=prod(p if odd else p+1 for p in lowest)
        right=prod(p-1 if odd else p for p in lowest)
        if left*den<=right*num:return False
        for j,q in enumerate(lowest):
            for p in lowest[:j]:
                if (q+1)%p==0:
                    return solve(tuple(r for r in free if r!=p)) or solve(tuple(r for r in free if r!=q))
        return True
    result=solve(tuple(available))
    return result


def explicit_alphabet():
    base=MANDATORY[:8]
    b=prod(base)
    weights=sorted(prod(p for i,p in enumerate(base) if mask>>i&1) for mask in range(255))
    total=gap=0;intervals=[(0,0)]
    for d in weights:
        gap=max(gap,d-total);total+=d
        merged=[]
        for a,e in sorted(intervals + [(a+d,e+d) for a,e in intervals]):
            if merged and a<=merged[-1][1]+1:
                merged[-1]=(merged[-1][0],max(merged[-1][1],e))
            else:merged.append((a,e))
        intervals=merged
    assert any(a<=46 and e>=total-46 for a,e in intervals)
    assert gap==6 and total==14050484851 and b==24170110349


def audit_census(forced,prime_list):
    opts=[q for q in prime_list if q not in forced and q<=1109
          and all(gcd(p*(p+1),q)==1 and gcd(q+1,p)==1 for p in forced)]
    strong=[3,5,*primes(1110)]
    square={p:set((v*v)%p for v in range(1,p)) for p in strong}
    fixed_moduli={p for p in strong if any((q+1)%p==0 for q in forced)}
    buckets=[0]*4
    def walk(j,k,chosen,rad,den):
        window=opts[j:j+k]
        if len(window)<k or rad*prod(window)<=2*den*prod(p-1 for p in window):
            return
        if not k:
            if any((q+1)%p==0 for i,q in enumerate(chosen) for p in chosen[:i]):return
            buckets[0]+=1
            if (-rad)%8!=1:return
            buckets[1]+=1
            if any((-rad)%p not in square[p] for p in fixed_moduli):return
            buckets[2]+=1
            if any((-rad)%p not in square[p] for p in strong if any((q+1)%p==0 for q in chosen)):return
            buckets[3]+=1
            return
        q=opts[j]
        walk(j+1,k-1,chosen+(q,),rad*q,den*(q-1))
        walk(j+1,k,chosen,rad,den)
    walk(0,12,(),prod(forced),prod(p-1 for p in forced))
    return buckets


def check():
    explicit_alphabet()
    prime_list=primes(3200)
    for width,cap,odd,forced in ((61,2180,False,MANDATORY),(38,1113,True,MANDATORY[:26])):
        # Hypothetically let the last factor be at least cap+1.
        # The preceding factors must beat the following threshold.
        if odd: num,den=2*cap,cap+1
        else: num,den=2*(cap+1),cap+2
        assert not feasible(prime_list,width-1,num,den,odd,True)
        for p in forced:
            assert not feasible([q for q in prime_list if q<=cap and q!=p],width,2,1,odd)
        fixed=prod(forced);s=prod(p+1 for p in forced)
        hits={0}
        for d in [1,*forced]:hits.update(v+d for v in list(hits) if v+d<46)
        eligible=[e for e in range(2,46,4) if gcd(e//2,fixed*s)==1 and e not in hits]
        assert eligible==[2]
        if odd:
            counts=audit_census(forced,prime_list)
            assert counts==[7398,1844,15,0]
            print('quadratic residue set counts',counts)
        else:
            # Positive representative of (m*R+1)/(sigma(m)*2^18) is forced.
            modulus=s*2**18
            r=pow(-fixed,-1,modulus)
            assert (fixed*r+1)%modulus==0 and 2179**19<r<modulus
            print('19-factor tail excluded by exact residue')


if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    check()
