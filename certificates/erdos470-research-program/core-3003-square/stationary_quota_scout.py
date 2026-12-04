from fractions import Fraction as F
from math import gcd,isqrt,prod
from decimal import Decimal,localcontext
from time import monotonic
from sys import argv
from hashlib import sha256

V=9018009
lo=V+1;hi=V+190000
pr=bytearray(b'\1')*(hi+1);pr[:2]=b'\0\0'
for z in range(2,isqrt(hi)+1):
    if pr[z]:
        k=z*z
        pr[k::z]=bytes((hi-k)//z+1)
ps=[p for p in range(lo,hi+1) if pr[p]]

def chi(n):
    """(182/n)."""
    if n%2==0 or n%7==0 or n%13==0:return 0
    t=1 if n%8 in (1,7) else -1
    if n%4==3:t=-t
    return t*(1 if n%7 in (1,2,4) else -1)*(1 if n%13 in (1,3,4,9,10,12) else -1)

def eligibility_sieve():
    cp=bytearray(b'\1')*(hi-lo+1)
    for p in ps:
        f=p*p+p+1
        if gcd(f,22022)!=1 or chi(f)!=1:
            cp[p-lo]=0
    covered=0
    for ell in range(7,hi+1,6):
        if pr[ell] and chi(ell)==-1:
            g=2
            while (z:=pow(g,(ell-1)//3,ell))==1:g+=1
            for r in (z,ell-1-z):
                i=(r-lo)%ell
                if i<len(cp):cp[i::ell]=bytes((hi-lo-i)//ell+1)
            covered+=1
    for p in ps:
        if p%3==1:cp[p-lo]=0
    print('root-sieved inert aux primes',covered,'plus 3; bound',hi)
    return [p for p in ps if cp[p-lo]]


def eligibility_factor():
    from sympy import factorint
    kvals={u:chi(u) for u in range(728)}
    ok=[]; factored=0
    for p in ps:
        f=p*p+p+1
        if gcd(f,22022)!=1 or kvals[f%728]!=1 or p%3==1:continue
        fs=factorint(f)
        assert prod(prime**e for prime,e in fs.items())==f
        factored+=1
        if all(kvals[l%728]==1 for l in fs):ok.append(p)
    print('complete factorizations beyond immediate obstructions',factored)
    return ok


def short(v):
    with localcontext() as ctx:
        ctx.prec=14
        return str(Decimal(v.numerator)/Decimal(v.denominator))

method=argv[1]
accept=eligibility_sieve() if method=='roots' else eligibility_factor()
assert len(accept)>=412
allowed=set(accept);reject=[p for p in ps if p not in allowed]
print('interval',lo,hi,'primes',len(ps),'eligible',len(accept),'first',accept[:5],'digest',sha256(','.join(map(str,accept)).encode()).hexdigest(),flush=True)
for r in (409,410,411,412):
    B0=(V+1)**(2*r); target=(F(B0-1,22022*B0-1),F(22022*B0-1,22021*B0))
    def run(h,typ):
        cand=sorted(accept[:r]+reject[:h])[:r]
        value=sum((F(1,p) for p in cand),F(0)) if typ==0 else F(prod(cand),prod(p-1 for p in cand))
        return value-target[typ],cand
    for k in (0,1):
        l,h=-1,r+1
        while h-l>1:
            mid=(l+h)//2
            if run(mid,k)[0]>0:h=mid
            else:l=mid
        print('rank',r,'recip' if k==0 else 'index','minimum exceptions',h,end=' ')
        endpoints=[]
        for j in (h-1,h):
            if 0<=j<=r:
                delta,cl=run(j,k)
                endpoints.append((j,cl[-1],short(delta),sum(p not in allowed for p in cl)))
        print(endpoints,flush=True)
