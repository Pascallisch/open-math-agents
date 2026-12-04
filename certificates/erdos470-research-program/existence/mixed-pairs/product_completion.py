"""CRT/symmetric-polynomial completion for two squared primes of an odd weird target."""
from functools import lru_cache
from itertools import product
from math import gcd,isqrt,prod
from pathlib import Path
import json,sys
import sympy as sp
sys.path.insert(0,str(Path(__file__).resolve().parent))
import squared_witness as initial

def solve_product(h,s,T,E):
    # Use product T and sum y of the final two primes.
    c,rem=divmod((2*h-s)*T*T+E,s)
    if rem:return None
    discriminant=(T+1)**2+4*(c+T-1)
    if discriminant<0:return None
    z=isqrt(discriminant)
    if z*z!=discriminant or (z-T-1)%2:return None
    y=(z-T-1)//2
    if y<0 or y*y<4*T:return None
    diff=isqrt(y*y-4*T)
    if diff*diff!=y*y-4*T or (y-diff)%2:return None
    p,q=(y-diff)//2,(y+diff)//2
    if p<=1 or p>=q:return None
    assert p*q==T and s*(p*p+p+1)*(q*q+q+1)==2*h*T*T+E
    return p,q

@lru_cache(maxsize=5000)
def components(s):
    return tuple((int(p),int(p)**int(e)) for p,e in sp.factorint(s).items() if p not in (2,3,11))

@lru_cache(maxsize=5000)
def roots(n,delta):
    return tuple(map(int,sp.sqrt_mod(delta,n,all_roots=True)))

def extend(M,R,primepower,delta):
    ext=roots(primepower,delta)
    inv=pow(M,-1,primepower)
    return M*primepower,tuple(a+M*((b-a)*inv%primepower) for a in R for b in ext)

def integer_cap(h,s,k):
    d=2*h-s
    hi=(2*h*k-1)//d+1
    low=1
    while hi-low>1:
        p=(hi+low)//2
        if s*(p*p+p+1)**k>2*h*p**(2*k):low=p
        else:hi=p
    return low

def complete(h,s,w,E,parts,M0,R0,low,high,counters,kernel=3):
    """Enumerate all products in the terminal interval. s is the actual prefix sigma."""
    d=2*h-s
    assert E%2==0 and h==kernel*w*w and d>0
    low=max(low,1+(s+isqrt(s*s+4*s*d))//(2*d))
    if low>high:return []
    def ub(p):
        return 2*h*p**3//(d*p*p-s*(p+1))
    top=max(ub(low),ub(high))
    bottom=low*(low+1)
    if top<bottom:return []
    M=M0;R=R0
    if (top-bottom)*len(R)>100*M:
        primes={}
        for z in parts:
            for p,pe in components(z):
                if M%p:primes[p]=max(pe,primes.get(p,1))
        for pe in sorted(primes.values(),reverse=True):
            M,R=extend(M,R,pe,-kernel*(E//2))
            if not R:return []
            if (top-bottom)*len(R)<100*M:break
    inv=pow(kernel*w,-1,M)
    candidate=[]
    counters['largest_T_bits']=max(counters['largest_T_bits'],top.bit_length())
    counters['largest_penultimate_cap']=max(counters['largest_penultimate_cap'],high)
    counters['product_intervals']+=1
    for r in R:
        t0=bottom+(r*inv-bottom)%M
        for T in range(t0,top+1,M):
            counters['product_tests']+=1
            pair=solve_product(h,s,T,E)
            if pair and low<=pair[0]<=high:
                candidate.append(pair)
    return candidate

def seed_mod(s,E,kernel=3):
    M=1;R=(0,)
    for _,pe in components(s):
        M,R=extend(M,R,pe,-kernel*(E//2))
    return M,R

def test():
    from collections import Counter
    h=3**13*5**6
    s=(3**14-1)//2*(5**7-1)//4
    w=isqrt(h//3)
    p,q=23,41
    E=s*(p*p+p+1)*(q*q+q+1)-2*h*(p*q)**2
    assert E>0
    assert solve_product(h,s,p*q,E)==(p,q)
    M,R=seed_mod(s,E)
    # The E<q floor bound used for the production upper envelope need not apply to
    # an artificial large excess; choose p,q only so its explicit endpoint includes the planted T.
    assert (p,q) in complete(h,s,w,E,[],M,R,p,p,Counter())
    return [p,q,E,M,len(R)]

def run(k,a,b,fixed=()):
    from collections import Counter
    from bisect import bisect_left,bisect_right
    stats=Counter();pending=[];hits=[]
    seed=3**a*5**b; sig=(3**(a+1)-1)//2*((5**(b+1)-1)//4)
    core=seed_mod(sig,22)
    def search(h,s,w,left,tail,blocks):
        if s>=2*h:return
        hi=integer_cap(h,s,left)
        low=(tail[-1] if tail else 22)+1
        if left==2:
            pairs=complete(h,s,w,22,blocks,*core,low,hi,stats)
            for p,q in pairs:
                if sp.isprime(p) and sp.isprime(q):
                    rec=dict(a=a,b=b,tail=tail+[p,q],N=h*(p*q)**2,sigma=s*(p*p+p+1)*(q*q+q+1))
                    Path(__file__).with_name('ALERT-PRODUCT22.json').write_text(json.dumps(rec))
                    raise RuntimeError(rec)
                hits.append([tail,p,q])
            return
        if hi>initial.LIMIT:pending.append([tail,low,hi,left])
        for p in initial.eligible[bisect_left(initial.eligible,low):bisect_right(initial.eligible,min(hi,initial.LIMIT))]:
            ps=p*p+p+1
            if s%p==0 or gcd(h,ps)>1:continue
            stats['prefixes']+=1
            search(h*p*p,s*ps,w*p,left-1,tail+[p],blocks+[ps])
    h=seed;s=sig;w=isqrt(seed//3);tail=[];blocks=[]
    for p in fixed:
        assert p in initial.eligible and p>max(tail+[22]) and s%p and gcd(h,p*p+p+1)==1
        v=p*p+p+1
        h*=p*p;s*=v;w*=p
        tail.append(p);blocks.append(v)
    search(h,s,w,k-len(fixed),tail,blocks)
    report=dict(k=k,a=a,b=b,first_primes=list(fixed),counts=stats,unsearched_early_bands=pending,arithmetic_pairs=hits,planted_control=test())
    return report

if __name__=='__main__':
    k,a,b,*fixed=map(int,sys.argv[1:])
    x=run(k,a,b,tuple(fixed))
    suffix=''.join('-'+str(p) for p in fixed)
    out=Path(__file__).with_name(f'product-{k}-{a}-{b}{suffix}.json')
    out.write_text(json.dumps(x))
    print(out.name,x['counts'],'unsearched early bands',len(x['unsearched_early_bands']),'pairs',len(x['arithmetic_pairs']),flush=True)
