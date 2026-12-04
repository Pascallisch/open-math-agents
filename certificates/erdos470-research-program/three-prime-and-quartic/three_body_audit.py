"""All-exponent sieve for smooth bodies when three exterior primes exceed 1,205,257."""
from fractions import Fraction
from math import gcd, prod, isqrt


def prime(n):
    return n>1 and all(n%k for k in range(2,isqrt(n)+1))


basis=tuple(x for x in range(3,32,2) if prime(x))
first=tuple(n for n in range(1205258,1205340) if prime(n))
assert first==(1205287,1205293,1205339)
tail=prod(Fraction(p,p-1) for p in first)
fixed_bodies=[]
visits=0

def visit(ranges):
    global visits
    visits+=1
    minimum=1
    lower_sigma=1
    forced_sigma=1
    ceiling=tail
    variable=[]
    for p,(e,live) in zip(basis,ranges):
        v=p**e
        local=(v*p-1)//(p-1)
        minimum*=v
        lower_sigma*=local
        if live:
            variable.append((p*v,p))
            ceiling*=Fraction(p,p-1)
        else:
            forced_sigma*=local
            ceiling*=Fraction(local,v)
    if lower_sigma>=2*minimum or ceiling<=2 or gcd(minimum,forced_sigma)>1:
        return
    if not variable:
        fixed_bodies.append(minimum)
        return
    # When a frozen sigma factor forces an open base absent, fix its exponent
    # at zero. All larger exponents would violate coprimality.
    for _,p in variable:
        if forced_sigma%p==0:
            idx=basis.index(p)
            assert ranges[idx][0]==0
            fixed=list(ranges); fixed[idx]=(0,False)
            visit(fixed)
            return
    _,p=min(variable)
    idx=basis.index(p)
    base=ranges[idx][0]
    for exp,live in ((base,False),(base+1,False),(base+2,True)):
        child=list(ranges); child[idx]=(exp,live);visit(child)

visit([(0,True)]*len(basis))
assert fixed_bodies==[146952546135759]
print('first three primes',first,'maximal tail ratio',tail)
print('visited',visits,'exponent cells; only possible smooth body',fixed_bodies[0])
