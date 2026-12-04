"""Check the explicit proper-divisor omissions in an exterior-prime certificate table."""
import sys
from math import isqrt,prod
from hashlib import sha256
def check(path):
    primes=[n for n in range(3,8487,2) if all(n%i for i in range(2,isqrt(n)+1))]
    cache={}; seen=set();digest=sha256()
    with open(path,'rb') as stream:
        for row in stream:
            digest.update(row)
            n,*ds=map(int,row.split())
            w=n; s=1
            for p in primes[:10]:
                local=1
                while w%p==0:
                    w//=p;local=local*p+1
                s*=local
            if w not in cache:
                if w==1:
                    cache[w]=1
                else:
                    p=next(p for p in primes[10:] if w%p==0)
                    q=w
                    while q%p==0:q//=p
                    assert q==1
                    cache[w]=(w*p-1)//(p-1)
            s*=cache[w]
            assert s>2*n and sum(ds)==s-2*n
            assert n not in seen and len(set(ds))==len(ds) and all(0<d<n and n%d==0 for d in ds)
            seen.add(n)
    print('rows',len(seen),'SHA256',digest.hexdigest())
if __name__=='__main__':
    check(sys.argv[1])
