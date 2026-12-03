"""Check the whole exponent lattice for sixth prime at least 4865 using three divisor-list certificates."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd, prod
from pathlib import Path
import json

PRIMES = (3, 11, 13, 17, 19)
FIRST_HIGH = 4865
# The listed exponents are fixed except on the specified set, where they are lower bounds.
ZONES = [
    ((5, 2, 2, 2, 2), {3,4}, 69, 9221),
    ((5, 2, 3, 2, 2), {2}, 36, 18020),
    ((5, 2, 3, 2, 3), {4}, 36, 10069845),
]


def sigma_block(p,e):
    return sum(p**j for j in range(e+1))


def index(p,e):
    return Fraction(p,p-1) if e is None else Fraction(sigma_block(p,e),p**e)


def divisors(ps,es):
    ds=[1]
    for p,e in zip(ps,es):
        ds=[d*p**j for d in ds for j in range(e+1)]
    return sorted(ds)


def load_cores():
    data=json.loads(Path(__file__).with_name('five-cores.json').read_text())
    cores=[]
    for e,omit in data:
        ds=divisors(PRIMES,e)
        m=ds[-1]
        assert len(omit)==len(set(omit)) and set(omit)<=set(ds[:-1])
        assert sum(d for d in ds[:-1] if d not in omit)==m
        cores.append(tuple(e))
    return cores


def lattice(cores,zones,with_two_primes):
    # Beyond the highest boundary all classifications by a listed vector are constant.
    boundaries=list(cores)+[v for v,free,L,cap in zones]
    last=[max(v[i] for v in boundaries)+1 for i in range(len(PRIMES))]
    counts=Counter()
    for lo in product(*(range(1,h+1) for h in last)):
        upper=tuple(None if l==h else l for l,h in zip(lo,last))
        if any(all(a>=b for a,b in zip(lo,v)) for v in cores):
            counts['multiple of a semiperfect divisor']+=1
            continue
        if any(all((lo[i]>=v[i] if i in free else lo[i]==upper[i]==v[i])
                   for i in range(len(lo))) for v,free,L,cap in zones):
            counts['two-prime extension']+=1
            continue
        u=prod(index(p,e) for p,e in zip(PRIMES,upper))
        if with_two_primes:u*=Fraction(FIRST_HIGH,FIRST_HIGH-1)**2
        assert u<=2,(lo,upper,u)
        counts['index at most two']+=1
    return counts


def check_seed(ps,es,margin):
    ds=divisors(ps,es)[:-1]
    total=0
    gap=0
    sums=1
    central=False
    for d in ds:
        gap=max(gap,d-total)
        if central:
            assert d<=total-2*margin+1
        else:
            sums |= sums<<d
        total+=d
        if not central and total>=2*margin:
            # Check an actual run of reachable bits and ensure later additions bridge their gaps.
            width=total-2*margin+1
            if width>200000:
                raise ArithmeticError('unverified central interval')
            interval=(1<<width)-1
            if (sums>>margin)&interval==interval:
                rest_total=total
                for later in ds:
                    if later<=d:continue
                    if later>rest_total-2*margin+1:break
                    rest_total+=later
                else:central=True
    assert central and margin<=prod(p**e for p,e in zip(ps,es))
    return total,gap


def check_extension(e,free,margin,cap):
    frozen=[i for i in range(5) if i not in free]
    ps=[PRIMES[i] for i in frozen]
    powers=[e[i] for i in frozen]
    total,gap=check_seed(ps,powers,margin)
    m=prod(p**a for p,a in zip(PRIMES,e))
    multiple=gcd(2*m,prod(sigma_block(p,a) for p,a in zip(ps,powers)))
    u=prod(index(p,None if i in free else e[i]) for i,p in enumerate(PRIMES))
    assert u<2 and u*Fraction(cap,cap-1)**2>2 and u*Fraction(cap+1,cap)**2<=2
    for i in sorted(free):
        p=PRIMES[i]
        assert p*gap<=total-2*margin+1
        total*=sigma_block(p,e[i])
    room=total-2*margin+1
    assert multiple>=margin and cap*gap<=room and multiple*room>=2*m*gap
    return multiple,gap,total


if __name__=='__main__':
    if not __debug__:raise SystemExit('Use Python with assertions enabled.')
    cores=load_cores()
    print('five-prime grid',dict(lattice(cores,[],False)))
    for zone in ZONES:print('zone',zone[0],sorted(zone[1]),check_extension(*zone))
    print('large sixth-prime grid',dict(lattice(cores,ZONES,True)))
