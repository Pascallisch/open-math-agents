"""Generate a checkable four-tail r ceiling certificate with python-flint."""
import argparse
from functools import lru_cache
import json
from math import gcd,isqrt,prod
from pathlib import Path
from flint import fmpz
A=16588800
B=16588957

def primes_through(limit):
    flags = bytearray([1]) * (limit + 1)
    flags[:2] = bytes(2)
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            flags[p*p::p] = bytes((limit-p*p)//p + 1)
    return [p for p, flag in enumerate(flags) if flag]


def prime_interval(lower, upper, base_primes):
    first = lower | 1
    if first > upper:
        return []
    flags = bytearray([1]) * ((upper-first)//2 + 1)
    for p in base_primes:
        if p == 2:
            continue
        if p*p > upper:
            break
        v = max(p*p, -(-first//p)*p)
        if v % 2 == 0:
            v += p
        if v <= upper:
            j = (v-first)//2
            flags[j::p] = bytes((len(flags)-1-j)//p + 1)
    return [first+2*j for j, flag in enumerate(flags) if flag]



def build(source,destination):
    lines=source.read_text().splitlines()
    last=lines.pop().split()
    assert last[0]=='Total' and len(lines)==int(last[-1])
    exp=int(last[1]);pairs={};proofs={}
    @lru_cache(None)
    def flint_factors(n):
        f=tuple(sorted((int(t),int(j)) for t,j in fmpz(n).factor()))
        assert prod(t**j for t,j in f)==n
        return f
    def prove(n):
        if n<1000 or str(n) in proofs:return
        f=flint_factors(n-1)
        for t,j in f:prove(t)
        for v in range(2,n):
            if pow(v,n-1,n)==1 and all(gcd(pow(v,(n-1)//t,n)-1,n)==1 for t,j in f):
                proofs[str(n)]=[v,f];return
        raise RuntimeError('No Lucas certificate for '+str(n))
    for line in lines:
        tag,pp,qq=line.split();p,q=int(pp),int(qq)
        assert tag=='Pair' and f'{p} {q}' not in pairs
        a=B*p*q;b=A*(p+1)*(q+1)
        fac=flint_factors(a*b-(a-b))
        for t,j in fac:prove(t)
        pairs[f'{p} {q}']=fac
    doc={'exponent':exp,'pairs':pairs,'proofs':proofs}
    tmp=destination.with_suffix('.tmp')
    tmp.write_text(json.dumps(doc,sort_keys=True,separators=(',',':'))+'\n')
    tmp.replace(destination)
    print('Exponent',exp,'pair factorizations',len(pairs),'Lucas prime-proof nodes',len(proofs),'bytes',destination.stat().st_size,flush=True)

def generate(e):
    bound=10**e;small=primes_through(80000);pairs=[]
    windows=integers=eligible=0
    for p in primes_through(500000):
        if p<105667 or gcd(B,p+1)!=1:continue
        h=A*(p+1);g=B*p-h;l=max(p,h//g)+1
        assert (bound-1)*g>2*h
        u=((bound+1)*h-1)//((bound-1)*g-2*h)
        if l>u:continue
        windows+=1;integers+=u-l+1
        assert isqrt(u)<80000
        for lower in range(l,u+1,50000):
            for q in prime_interval(lower,min(u,lower+49999),small):
                if gcd(B,q+1)!=1:continue
                eligible+=1
                a=B*p*q;b=h*(q+1);d=a-b
                r=max(q+1,b//d+1,bound)|1
                if gcd(b,d)==1 and (d*r-b)**2<a*b-d:pairs.append((p,q))
    raw=Path.cwd()/f'candidate-r-{e}.log'
    raw.write_text(''.join(f'Pair {p} {q}\n' for p,q in pairs)+f'Total {e} {windows} {eligible} {len(pairs)}\n')
    dest=Path.cwd()/f'certificate-r-{e}.json'
    build(raw,dest)
    j=json.loads(dest.read_text());j['quantity']='largest permitted r';j['threshold']=bound
    dest.write_text(json.dumps(j,separators=(',',':'),sort_keys=True)+'\n')
    print('r threshold',bound,'first-prime windows',windows,'q integers',integers,'admissible pairs',eligible,'fully factored',len(pairs),flush=True)

if __name__=='__main__':
    assert __debug__
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('e',type=int);v=ap.parse_args();assert v.e>=10;generate(v.e)
