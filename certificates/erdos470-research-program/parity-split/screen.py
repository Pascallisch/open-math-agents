"""Detect the remaining one-odd-exponent cases under 59-smooth sigma, retaining uncertain cases."""
from fractions import Fraction
from itertools import product
from math import gcd,prod,isqrt
from pathlib import Path
import json,sys

here=Path(__file__).resolve().parent
outputs=[n for n in range(2,60) if all(n%p for p in range(2,isqrt(n)+1))]
cutoff=10**16
T=Fraction(241,12500000)
R=Fraction(40708440500000,20368444788813)
delta=1-R/2
small={3:(0,2,4),5:(0,2),7:(0,2),11:(0,2),67:(0,2),79:(0,2),191:(0,2),211:(0,2),653:(0,2)}
primes=list(small)

def geom(p,e):
    return (p**(e+1)-1)//(p-1)

def smooth(n):
    for p in outputs:
        while n%p==0: n//=p
    return n==1

def candidates():
    Ns=[]
    for es in product(*small.values()):
        n=prod(p**e for p,e in zip(primes,es))
        sig=prod(geom(p,e) for p,e in zip(primes,es))
        Ns.append((n,sig,es))
    lengths={2}|{l for q in outputs for l in range(4,q,2) if (q-1)%l==0}
    gates=[int(t) for t in json.loads((here.parent/'square-smooth/square-output-59-witnesses.json').read_text())]
    cases=[]
    powers=[]
    for p in range(3,int(1/delta)+1,2):
        if any(p%d==0 for d in range(3,isqrt(p)+1,2)):continue
        for length in sorted(lengths):
            h=geom(p,length-1)
            if not smooth(h):continue
            powers.append((p,length-1))
            base=p**(length-1)
            for n,sig,es in Ns:
                if n%p==0:continue
                if h*sig*T.denominator <= 2*base*n*(T.denominator-T.numerator):continue
                if any(base*n%gate==0 for gate in gates):continue
                fac={q:e for q,e in zip(primes,es) if e};fac[p]=length-1
                cases.append((n*base,sig*h,fac))
    return sorted(cases,key=lambda r:r[0]),powers

def divisors(f):
    ds=[1]
    for p,e in f.items():
        old=list(ds);pp=1
        for k in range(e):
            pp*=p;ds.extend(d*pp for d in old)
    return sorted(ds)

def make_sum(ds,target):
    if target<0:return None
    if not target:return []
    # Keep an exact small tail. Take larger available summands when the residual remains positive.
    cap=min(target,65536)
    bits=1
    back={}
    for d in ds:
        if d>cap:break
        new=(bits<<d)&((1<<(cap+1))-1)&~bits
        if new:
            back[d]=(bits,new)
            bits |= new
        if bits == (1<<(cap+1))-1:break
    hs=[d for d in reversed(ds) if cap<d<=target]
    for skip in range(min(len(hs)+1,8)):
        left=target;taken=[]
        for d in hs[skip:]:
            if d<=left:
                left-=d;taken.append(d)
                if left<=cap:break
        if left<=cap and bits & (1<<left):
            for d,(old,seen) in reversed(back.items()):
                if (seen>>left)&1:
                    left-=d;taken.append(d)
            assert not left and sum(taken)==target and len(taken)==len(set(taken))
            return taken
    return None

def derive():
    cases,powers=candidates()
    print('permitted p,e pairs',len(powers),'largest p',max(p for p,e in powers),'remaining finite configurations',len(cases),flush=True)
    gates=[];blocked=[];missing=[];count=0
    for n,sig,fac in cases:
        if any(n%g==0 for g,selected in gates):continue
        if sig < 2*n:
            blocked.append((n,sig,fac))
            continue
        ds=divisors(fac)[:-1]
        selected=make_sum(ds,sig-2*n)
        if selected is None:
            missing.append((n,sig,fac))
        else:
            gates.append((n,selected))
        count+=1
    summary={'power_choices':powers, 'configurations':len(cases),'new_gates':dict(gates),'uncertified_abundant':missing,'deficient_near_threshold':blocked}
    (here/'screen.json').write_text(json.dumps(summary,sort_keys=True,separators=(',',':'))+'\n')
    print('divisor certificates',len(gates),'uncertified abundant',len(missing),'unresolved deficient',len(blocked))
    print('unresolved samples',[(n,s-2*n) for n,s,f in (blocked+missing)[:15]])

if __name__=='__main__':
    derive()
