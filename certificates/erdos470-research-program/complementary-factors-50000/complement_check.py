"""Survey exact complementary factors Q at E=2h in odd N=hQ, (h,Q)=1."""
import argparse
import json
from collections import Counter
from math import gcd, isqrt, prod
from pathlib import Path

def sieve(top):
    a=list(range(top+1))
    for p in range(2,isqrt(top)+1):
        if a[p]==p:
            for q in range(p*p,top+1,p):
                if a[q]==q:a[q]=p
    return a

def factor(n,small):
    f={}
    while n>1:
        p=small[n];e=0
        while n%p==0:n//=p;e+=1
        f[p]=e
    return f

def sigma(f):
    return prod((p**(e+1)-1)//(p-1) for p,e in f.items())
def divisors(f):
    d=[1]
    for p,e in f.items():
        d=[x*p**j for j in range(e+1) for x in d]
    return d

def detected(core,fcore,q,fq,cap):
    target=2*core
    d=sorted(x for x in divisors(fcore|fq) if x<=target)
    values=set(d)
    if target in values or any(target-x in values for x in d if 2*x<target):
        return 'one or two divisors'
    # A limited exact subset sum. Oversize targets remain unresolved here.
    if target>cap:return None
    bits=1
    top=1<<target
    mask=(top<<1)-1
    for x in d:
        bits=(bits | bits<<x)&mask
        if bits & top:return 'subset'
    return None

def main():
    cli=argparse.ArgumentParser()
    cli.add_argument('limit',type=int)
    cli.add_argument('output',type=Path)
    cli.add_argument('--subset-cap',type=int,default=2000000)
    opt=cli.parse_args();lim=opt.limit
    small=sieve(lim)
    data=[(q,factor(q,small)) for q in range(3,lim+1,2) if small[q]!=q]
    small=sieve(max([lim]+[sigma(f) for _,f in data]))
    counts=Counter();openq=[]
    for q,fq in data:
        sq=sigma(fq);g=gcd(2*(q+1),sq);a=2*(q+1)//g;b=sq//g
        if b%2==0 or gcd(q,b)>1:
            counts['incompatible divisor denominator']+=1;continue
        f=factor(b,small);core=b
        if a%2:
            f={p:e+(e%2) for p,e in f.items()}
            core=prod(p**e for p,e in f.items())
        if sigma(f)*b>core*a:
            counts['compulsory divisor too abundant']+=1;continue
        result=detected(core,f,q,fq,opt.subset_cap)
        if result:
            counts[result]+=1;continue
        counts['remaining']+=1
        openq.append(dict(q=q,A=a,B=b,core=core,prime_bases=len(fq),within_exact_dp=(2*core<=opt.subset_cap)))
    assert sum(counts.values())==len(data)
    obj=dict(limit=lim,subset_cap=opt.subset_cap,odd_composites=len(data),counts=counts,surviving_complements=openq)
    opt.output.write_text(json.dumps(obj,separators=(',',':'))+'\n')
    print(lim,len(data),dict(counts),'first survivors',openq[:3])
if __name__=='__main__': main()
