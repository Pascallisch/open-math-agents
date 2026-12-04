"""Independent integer verifier for all 59-smooth outputs with one odd exponent in the input."""
from fractions import Fraction
from itertools import product
from math import isqrt, prod
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent
small_primes=[p for p in range(2,1433) if all(p%d for d in range(2,isqrt(p)+1))]
outputs=[p for p in small_primes if p<=59]
square=[(3,(0,2,4))]+[(p,(0,2)) for p in (5,7,11,67,79,191,211,653)]


def geom(p,e):
    return sum(p**j for j in range(e+1))


def valuation_smooth(n):
    for p in outputs:
        while n%p==0:n//=p
    return n==1


def check_gate(n,ds):
    r=n
    sig=1
    for p in small_primes:
        block=1
        while r%p==0:
            r//=p
            block=p*block+1
        sig*=block
    assert r==1
    assert len(ds)==len(set(ds)) and all(0<d<n and n%d==0 for d in ds)
    assert sum(ds) in (n,sig-2*n) and sig>=2*n


def fifth_root_floor(n):
    low,hi=0,n
    while low<hi:
        mid=(low+hi+1)//2
        if mid**5<=n:low=mid
        else:hi=mid-1
    return low


def main():
    # Pairwise-coprime prime-power blocks multiply. The previous square audit supplies R.
    old_R=Fraction(40708440500000,20368444788813)
    delta=1-old_R/2
    assert 1431 < 1/delta < 1432
    # If all odd-exponent primes exceeded B, even smooth integers p+1 and Rankin's inequality
    # bound their reciprocal sum by (1+1/B) B^(-3/5) times this rational Euler-product bound.
    B=60_000_000_000
    scale=1000
    roots={q:fifth_root_floor(scale**5*q*q) for q in outputs}
    euler=Fraction(scale,roots[2])*prod(Fraction(r,r-scale) for r in roots.values())
    assert (delta*B)**5*B**3 > (euler*(B+1))**5
    print('reciprocal sum lower bound',delta,'smallest odd-exponent prime at most',B)
    # Improved uniform bound for logarithm of the product on even-exponent bases > 10^16.
    lengths=[l for l in outputs if l>2 and any((q-1)%l==0 for q in outputs)]
    assert lengths==[3,5,7,11,13,23,29]
    coeff=[]
    for l in lengths:
        k=8*(l-1)
        multiplier=8
        for q in outputs:
            if (q-1)%l:continue
            a=2
            while q*(a-1)**k < a**k:a+=1
            multiplier*=a
        coeff.append(multiplier)
    tail=Fraction(sum(coeff),10**14)
    assert tail == Fraction(11693,2500000000000)
    # Enumerate every odd exponent up to 57 without using the primary program’s successor lists.
    powers=[(p,e,p**e,geom(p,e)) for p in small_primes if 2<p<1/delta
            for e in range(1,58,2) if valuation_smooth(geom(p,e))]
    initial=json.loads((HERE.parent/'square-smooth/square-output-59-witnesses.json').read_text())
    more=json.loads((HERE/'screen.json').read_text())
    new=more['new_gates']
    assert sorted((p,e) for p,e,n,s in powers)==sorted(map(tuple,more['power_choices']))
    gates={int(n):ds for n,ds in {**initial,**new}.items()}
    for n,ds in gates.items():check_gate(n,ds)
    max_index=Fraction(0)
    max_n=0
    total=border=0
    for exponents in product(*(es for p,es in square)):
        m=prod(p**e for (p,_),e in zip(square,exponents))
        sig=prod(geom(p,e) for (p,_),e in zip(square,exponents))
        for p,e,power,fp in powers:
            if m%p==0:continue
            total+=1
            n=m*power
            index=Fraction(sig*fp,n)
            if index>2*(1-tail):
                border+=1
                assert any(n%g==0 for g in gates)
            if index>max_index and all(n%g for g in gates):
                max_index=index
                max_n=n
    assert max_index/(1-tail)<2
    print('log tail coefficients',coeff,'log tail bound',tail)
    print('single odd prime-power choices',len(powers),'full coprime configurations',total)
    print('borderline or abundant with a certified divisor',border)
    print('original certificates',len(initial),'additional certificates',len(new))
    print('largest unrepresented-by-these-divisors index',max_index,'at',max_n)
    print('including every allowed large prime, index <=',max_index/(1-tail))


if __name__=='__main__':
    main()
