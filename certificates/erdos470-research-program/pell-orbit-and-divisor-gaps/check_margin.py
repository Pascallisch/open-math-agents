"""Direct enumeration of the generators and the inherited abundancy threshold."""
from fractions import Fraction as F
from math import prod,isqrt
from itertools import product

def primes(n):
    return [r for r in range(3,n+1,2) if all(r%d for d in range(2,isqrt(r)+1))]

def check(p):
    per_prime=[]
    for r in primes(p):
        powers=[(1,1)]
        while powers[-1][0]*r<=p:
            x,s=powers[-1];powers.append((r*x,s+r*x))
        per_prime.append(powers if r<p else powers[1:])
    rows=[]
    for option in product(*per_prime):
        n=prod(v for v,_ in option)
        sigma=prod(v for _,v in option)
        if sigma<2*n:
            f=F(1,p)+sum((F(1,d) for d in range(1,p+1,2) if n%d==0),F())
            rows.append((2-f,F(sigma,n)))
    delta=min(m for m,v in rows)
    failed=[]
    for q in primes(83):
        if q<=p:continue
        if F(2,q)<=delta:break
        gap=min(m for m,v in rows if v*(q+1)<2*q)
        if gap < F(2,q):
            allowance=F(2,q)-gap
            assert allowance<=F(1,p*q)
            best=F()
            for n in range(p,p*q+1,2*p):
                if n%q==0:continue
                s=sum(d for d in range(1,n+1,2) if n%d==0)
                best=max(best,F(s*q,n*(q-1)))
            assert best<2
            failed.append((p,q,str(allowance),str(best)))
    assert delta>=F(2,83)
    return failed

pairs=[t for p in primes(51) for t in check(p)]
print(pairs)
assert [row[:2] for row in pairs]==[(3,5),(5,7),(7,11)]
assert F(4,3)*F(53,49)**3*F(53,52)**3<2-F(4,53)
assert F(13,9)*F(53,52)**3<2-F(4,53)
