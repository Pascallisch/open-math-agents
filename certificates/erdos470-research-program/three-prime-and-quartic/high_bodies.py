"""Partition the coprime deficient 31-smooth bodies compatible with three large primes."""
from fractions import Fraction
from math import gcd, prod
import json
import sys


def cells(minimum, exterior_bound=None):
    tail = exterior_bound if exterior_bound is not None else Fraction(minimum+1,minimum)**3
    primes=(3,5,7,11,13,17,19,23,29,31)
    todo=[(1,1,1,Fraction(prod(primes),prod(p-1 for p in primes)),{p:1 for p in primes})]
    visited=0
    survivors=[]
    while todo:
        h,s,fixed,upper,open_powers=todo.pop()
        visited+=1
        if s>=2*h or gcd(h,fixed)>1:
            continue
        # A forbidden prime with zero minimum exponent must remain absent.
        open_powers=open_powers.copy()
        for p in list(open_powers):
            if fixed%p==0:
                assert open_powers[p]==1
                upper*=Fraction(p-1,p)
                del open_powers[p]
        if upper*tail<=2:
            continue
        if upper<2:
            survivors.append(dict(h=h,s=s,upper=str(upper),open=sorted(open_powers)))
            continue
        p=min(open_powers,key=lambda t:t*open_powers[t])
        v=open_powers[p]
        current_sigma=(p*v-1)//(p-1)
        frozen=open_powers.copy()
        del frozen[p]
        todo.append((h,s,fixed*current_sigma,upper*Fraction(p*v-1,p*v),frozen))
        open_powers[p]*=p
        todo.append((h*p,(s//current_sigma)*(p*current_sigma+1),fixed,upper,open_powers))
    return dict(minimum=minimum,visited=visited,survivors=survivors)


if __name__=='__main__':
    if sys.argv[1:] == ['exact']:
        vals=(1205287,1205293,1205339)
        v=cells(vals[0],prod(Fraction(p,p-1) for p in vals))
        assert len(v['survivors'])==1 and not v['survivors'][0]['open']
        print(json.dumps(v));sys.exit(0)
    for arg in sys.argv[1:]:
        print(json.dumps(cells(int(arg))),flush=True)
