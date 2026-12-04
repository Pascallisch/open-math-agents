"""Segmented prime enumeration and direct fifth-power tests on a fourth output prime."""
from fractions import Fraction as F
from itertools import product
from math import isqrt, prod
from pathlib import Path
import json


B=1_000_000
Q=(2,3,7,19)


def smallprime(q):
    return q>=2 and all(q%j for j in range(2,isqrt(q)+1))


def pool(primes):
    s={2}
    for q in primes:
        prev=tuple(s)
        for x in prev:
            exponent=x*q
            while exponent<=B:
                s.add(exponent)
                exponent*=q
    mass=prod(F(q,q-1) for q in primes[1:])-sum(F(1,x) for x in s)
    bases=sorted(m-1 for m in s if m-1 not in primes and smallprime(m-1))
    return bases,F(prod(p+1 for p in bases),prod(bases)),mass


def required(bases, index, tail):
    assert tail<1
    high=index/(1-tail)
    assert high*F(5,6)<2
    return tuple(p for p in bases if p%5==1 and high*F(p,p+1)<2)


def prime_interval(low,high):
    sieveprimes=[q for q in range(2,isqrt(high)+1) if smallprime(q)]
    for start in range(low,high+1,100000):
        stop=min(high+1,start+100000)
        flags=bytearray([1])*(stop-start)
        for q in sieveprimes:
            first=max(q*q,((start+q-1)//q)*q)
            if first<stop:
                flags[first-start::q]=bytes((stop-1-first)//q+1)
        yield from (start+i for i,f in enumerate(flags) if f)


def scan():
    linear, index, mass=pool(Q)
    totalmass=prod(F(q,q-1) for q in Q[1:])
    lookup={}
    for v in product(range(5),repeat=4):
        number=prod(b**e for b,e in zip(Q,v))
        key=tuple(pow(number,(p-1)//5,p) for p in (11,31,41,71))
        assert key not in lookup
        lookup[key]=number
    assert len(lookup)==625
    bands=(1000,2500,10000,100000,50000001)
    hits=[]
    for lower,end in zip(bands,bands[1:]):
        probes=required(linear,index,mass+totalmass/(lower-1))
        tables={p:[pow(i,(p-1)//5,p) for i in range(p)] for p in probes}
        assert probes[:4]==(11,31,41,71)
        precomputed={key:(num,pow(num,4,25),tuple(tables[p][num%p] for p in probes[4:]))
                     for key,num in lookup.items()}
        c25=[pow(i,4,25) for i in range(25)]
        a,b,c,d=(tables[p] for p in probes[:4])
        count=0
        for new in prime_interval(lower,end-1):
            count+=1
            key=(a[new%11],b[new%31],c[new%41],d[new%71])
            num,last,needed=precomputed[key]
            if c25[new%25]==last:continue
            if any(tables[p][new%p]!=target for p,target in zip(probes[4:],needed)):continue
            ps,J,remainder=pool(Q+(new,))
            actual=required(ps,J,remainder)
            if all(pow(new,(p-1)//5,p)==pow(num,(p-1)//5,p) for p in actual):
                hits.append(new)
        print('interval',lower,end-1,'prime count',count,'uniform probes',probes)
    published=json.loads(Path(__file__).with_name('fourth-prime-scan-1000-50000000.json').read_text())
    assert hits==[r['lam'] for r in published['actual_survivors']]
    print('fourth primes passing',len(hits),hits)


if __name__=='__main__':
    scan()
