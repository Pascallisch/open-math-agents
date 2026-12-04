"""Check the 59-smooth odd-square sieve, its semiperfect factors and infinite tail."""
from fractions import Fraction
from itertools import product
from math import isqrt, prod
from pathlib import Path
import json


def prime(n):
    return n >= 2 and all(n % d for d in range(2,isqrt(n)+1))


def geom(r,n):
    return (r**n-1)//(r-1)


def smooth(n,primes):
    for p in primes:
        while n%p == 0:
            n //= p
    return n == 1


def increasing_products(limit, multipliers):
    # Sort the factors of each product. Its largest-factor deletion is a unique parent.
    stack = [(1,0)]
    while stack:
        value,start = stack.pop()
        yield value
        for i in range(start,len(multipliers)):
            candidate=value*multipliers[i]
            if candidate > limit: break
            stack.append((candidate,i))


def root_of_sum(v,l):
    if l == 3:
        k = isqrt(4*v-3)
        return (k-1)//2 if k*k == 4*v-3 and k%2 else 0
    lo,hi = 2, 1 << ((v.bit_length()+l-2)//(l-1))
    while lo<=hi:
        mid=(lo+hi)//2
        g=geom(mid,l)
        if g==v:return mid
        if g<v:lo=mid+1
        else:hi=mid-1
    return 0


def proper_divisors(n):
    ds = set()
    for d in range(1,isqrt(n)+1):
        if n % d == 0:
            ds.update((d,n//d))
    ds.remove(n)
    return ds


def main():
    outputs=[p for p in range(3,60) if prime(p)]
    cutoff=10**16
    lengths=[n for n in range(3,60,2) if any((ell-1)%n==0 for ell in outputs)]
    bases=set()
    tail_coeff=0
    for l in (n for n in lengths if prime(n)):
        limit=geom(cutoff,l)
        multipliers=sorted(q for q in outputs if q%l == 1)
        residues=set(geom(r,l)%37 for r in range(2,39))
        tail=8
        for q in multipliers:
            power=2*(l-1)
            multiplier=next(k for k in range(2,256) if q*(k-1)**power>=k**power)
            tail *= multiplier
        tail_coeff+=tail
        count=0
        for pure in increasing_products(limit,multipliers):
            for v in (pure,pure*l):
                if v>limit:continue
                count+=1
                if l>3 and v%37 not in residues:continue
                r=root_of_sum(v,l)
                if r>=3 and r%2 and prime(r):bases.add(r)
        print('length prime',l,'smooth values',count,'tail coefficient',tail,flush=True)
    exps={r:[n-1 for n in lengths if smooth(geom(r,n),outputs)] for r in sorted(bases)}
    assert exps=={3:[2,4],5:[2],7:[2],11:[2],67:[2],79:[2],191:[2],211:[2],653:[2]}
    cores=json.loads(Path(__file__).with_name('square-output-59-witnesses.json').read_text())
    gates=[]
    for digits,listed in cores.items():
        gate=int(digits)
        proper=proper_divisors(gate)
        selected=set(listed)
        assert len(selected)==len(listed) and selected<=proper
        if sum(selected)!=gate:selected=proper-selected
        assert sum(selected)==gate
        gates.append(gate)
    best=Fraction(0)
    clean=total=0
    for es in product(*([0]+exps[p] for p in exps)):
        n=prod(p**e for p,e in zip(exps,es))
        total+=1
        if any(n%g==0 for g in gates):continue
        clean+=1
        ratio=Fraction(prod(geom(p,e+1) for p,e in zip(exps,es)),n)
        if ratio>best:best,record=ratio,n
    tail=Fraction(tail_coeff,isqrt(cutoff))
    assert best/(1-tail)<Fraction(1998604,1000000)<2
    print('semiperfect divisor certificates',len(gates),'finite supports',total,'left',clean)
    print('maximizer',record,'index',best,'tail log',tail,'unrestricted index bound',best/(1-tail))


if __name__=='__main__':
    main()
