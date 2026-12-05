"""Check the five supported squarefree kernels with both exterior exponents even."""
from math import prod,isqrt
from pathlib import Path
import runpy
from sys import argv
here=Path(__file__).resolve().parent
group=runpy.run_path(str(here/'parity_window.py'))
refiner=here/'exact_tails.py'
if not refiner.is_file(): refiner=here.parent/'ninetyninth/exact_tails.py'
refine=runpy.run_path(str(refiner))['refine']

def sig(r,x):return (r*x-1)//(r-1)

def finish_wide(f,fs,free,p,E):
    # Recompute exact rational endpoints after each split; here p stays fixed.
    stack=[(f,fs,free)]
    found=set()
    boxes=0
    while stack:
        f,fs,free=stack.pop();boxes+=1
        n=f*prod(x for r,x,j in free)
        sh=fs*prod(sig(r,x) for r,x,j in free)
        if sh>=2*n:continue
        a=fs*prod(r for r,x,j in free)
        b=f*prod(r-1 for r,x,j in free)
        lo=max(p+1,(sh-E+(2*n-sh)-1)//(2*n-sh))
        if 2*b>a:
            hi=(2*b-1)//(2*b-a)
            if hi<lo:continue
            if hi-lo<64:
                for q in range(lo if lo%2 else lo+1,hi+1,2):
                    if a*q<=2*b*(q-1) or sh*(q*q+q+1)-2*n*q*q>E:continue
                    k,hs=refine(f,fs,free+((q,q*q,q*q),),{E})
                    boxes+=k;found.update(hs)
                continue
        assert free
        r,x,j=min(free,key=lambda t:t[0]*t[1])
        other=tuple(t for t in free if t[0]!=r)
        stack.append((f*x,fs*sig(r,x),other))
        stack.append((f,fs,other+((r,x*j,j),)))
    return boxes,found

def solve(E,d,s,primes,prime_floor=524309):
    counts=[0]*5;bad=[];maxq=0;hits=[]
    for fixed,left,n,low,A,B in group['run'](E,d,s,10**21,prime_floor):
        # I(y)<=A/B, I(y)>=low/n, with n equal to the smooth exponent floor.
        assert 2*B>A
        cap=(4*B-1)//(2*B-A)
        assert cap<=1400000
        f=prod(r**e for r,e in fixed)
        fs=prod(sig(r,r**e) for r,e in fixed)
        free=tuple((r,x,r*r) for r,x,e in left)
        for p in primes:
            if p>cap:break
            p2=p*p;h=n*p2;sh=low*(p2+p+1)
            if sh>=2*h:continue
            au=A*p;bu=B*(p-1);gap=2*bu-au
            if gap<=0:
                k,hs=finish_wide(f,fs,free+((p,p2,p2),),p,E)
                counts[3]+=k;counts[4]+=1;hits.extend(hs);continue
            hi=(2*bu-1)//gap
            lo=max(p+1,(sh-E+2*h-sh-1)//(2*h-sh))
            if hi-lo>50000:
                k,hs=finish_wide(f,fs,free+((p,p2,p2),),p,E)
                counts[3]+=k;counts[4]+=1;hits.extend(hs);continue
            if lo>hi:continue
            maxq=max(maxq,hi);counts[0]+=1
            for q in range(lo if lo%2 else lo+1,hi+1,2):
                counts[1]+=1
                if au*q<=2*bu*(q-1):continue
                if sh*(q*q+q+1)-2*h*q*q>E:continue
                counts[2]+=1
                nodes,results=refine(f,fs,free+((p,p2,p2),(q,q*q,q*q)),{E})
                counts[3]+=nodes;hits.extend(results)
    print('full',E,d,'q cap seen',maxq,'ordinary intervals, odd q, retained, recursion nodes, split-wide cells',counts,'unresolved',len(bad),'hits',hits,flush=True)
    if bad:print('first unresolved',bad[:2],flush=True)
    return bad,hits
if __name__=='__main__':
    P=1400000
    sieve=bytearray([1])*(P+1);sieve[:2]=b'\0\0'
    for k in range(2,isqrt(P)+1):
        if sieve[k]:sieve[k*k::k]=bytes((P-k*k)//k+1)
    primes=[k for k in range(524309,P+1) if sieve[k]]
    for E,d,s in group['KERNELS']:
        bad,hits=solve(E,d,s,primes)
        assert not bad and not hits,(E,d)
