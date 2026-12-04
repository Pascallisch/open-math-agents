"""Independent excess-14 square-tail enumeration and terminal control."""
import json
from collections import Counter
from functools import lru_cache
from math import gcd,isqrt
from pathlib import Path
import sys
import sympy as sp

@lru_cache(maxsize=60000)
def prime_factors(x):
    return tuple((int(p),int(e)) for p,e in sp.factorint(x).items())

@lru_cache(maxsize=30000)
def roots(target,modulus):
    return tuple(map(int,sp.sqrt_mod(target,modulus,all_roots=True)))

def reconstruct(h,s,E,T):
    d=2*h-s
    z,rem=divmod(d*T*T+E,s)
    if rem:return None
    # y=p+q satisfies y²+(T+1)y+1−T−z=0.
    D=(T+1)**2+4*(z+T-1);v=isqrt(D) if D>=0 else -1
    if v*v!=D or (v-T-1)%2:return None
    y=(v-T-1)//2
    if y<=0 or y*y<4*T:return None
    delta=isqrt(y*y-4*T)
    if delta*delta!=y*y-4*T or (y-delta)%2:return None
    p,q=(y-delta)//2,(y+delta)//2
    if not 1<p<q:return None
    assert T==p*q
    assert s*(p*p+p+1)*(q*q+q+1)==2*h*T*T+E
    return p,q

def terminal(h,s,last,blocks,stats,E=14):
    d=2*h-s
    L=max(last+1,1+(s+isqrt(s*s+4*d*s))//(2*d))
    # The limiting indices bound U; using p=q here only weakens the bound.
    U=(2*h+isqrt(2*h*s))//d
    if U<L:return []
    def prodmax(p):return 2*h*p**3//(d*p*p-s*p-s)
    lower=L*(L+1);upper=max(prodmax(L),prodmax(U))
    if lower>upper:return []
    comp={}
    for v in blocks:
        for t,b in prime_factors(v):
            comp[t]=comp.get(t,0)+b
    if 2 in comp:comp[2]-=1
    assert s%2==0 and E%2==0
    candidates=(0,);M=1
    for m in sorted((t**b for t,b in comp.items() if b and h%t),reverse=True):
        target=-(E//2)*pow(h,-1,m)%m
        rr=roots(target,m)
        if not rr:return []
        inv=pow(M,-1,m)
        candidates=tuple(x+M*((y-x)*inv%m) for x in candidates for y in rr)
        M*=m
        if (upper-lower+1)*len(candidates)<12*M:break
    pairs=[]
    for z in candidates:
        for T in range(lower+(z-lower)%M,upper+1,M):
            stats['products']+=1
            pair=reconstruct(h,s,E,T)
            if pair and L<=pair[0]<=U:pairs.append(pair)
    return pairs

def evaluate(a,b,r,k):
    H=3**a*7**b*r**3
    blocks=((3**(a+1)-1)//2,(7**(b+1)-1)//6,(r+1)*(r*r+1))
    S=blocks[0]*blocks[1]*blocks[2];stats=Counter()
    def test(h,s,last,left,blocks,tail):
        if s>=2*h:return
        if left==2:
            stats['terminal_prefixes']+=1
            for p,q in terminal(h,s,last,blocks,stats):
                if gcd(p*q,h)==1 and sp.isprime(p) and sp.isprime(q):
                    N=h*(p*q)**2
                    record=dict(N=N,sigma=2*N+14,seed=[a,b,r],squares=tail+[p,q])
                    Path(__file__).with_name('ALERT-AUDIT-FOURTEEN.json').write_text(json.dumps(record))
                    raise RuntimeError(record)
            return
        d=2*h-s;lo=1;hi=2*h*left//d+2
        while hi-lo>1:
            t=(lo+hi)//2
            if s*t**left>2*h*(t-1)**left:lo=t
            else:hi=t
        for pp in sp.primerange(last+1,lo+1):
            p=int(pp)
            if p%3==1 or h%p==0 or s%p==0:continue
            v=p*p+p+1
            if 14%gcd(h,v) or v*s%49==0:continue
            if any(t!=7 and pow(-21*r,(t-1)//2,t)!=1 for t,e in prime_factors(v)):continue
            stats['nodes']+=1
            test(h*p*p,s*v,p,left-1,blocks+(v,),tail+[p])
    test(H,S,14,k,blocks,[])
    return dict(a=a,b=b,cubic_prime=r,squared_base_count=k,counts=stats)

def control():
    # Plant an actual odd abundant N on a deficient h. The final-floor envelope
    # extends to this particular large E, as checked for its true p explicitly.
    h=3**3*7**4*19**3;s=40*2801*20*362;p=17;q=23
    E=s*(p*p+p+1)*(q*q+q+1)-2*h*(p*q)**2
    assert E>0 and reconstruct(h,s,E,p*q)==(p,q)
    assert (p,q) in terminal(h,s,14,(40,2801,20,362),Counter(),E)
    return dict(h=h,sigma=s,p=p,q=q,excess=E)

if __name__=='__main__':
    assert __debug__
    args=list(map(int,sys.argv[1:]))
    if args:print(json.dumps(evaluate(*args)),flush=True)
    else:print(json.dumps(control()),flush=True)
