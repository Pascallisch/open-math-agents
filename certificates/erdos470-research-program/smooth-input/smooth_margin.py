"""Sharp upper bound for the abundancy index of a deficient odd smooth integer."""
from fractions import Fraction
from math import isqrt, prod
import json, sys

def margin(bound):
    primes = tuple(p for p in range(3,bound+1,2)
                   if all(p % i for i in range(2,isqrt(p)+1)))
    best, profile, nodes = Fraction(1), None, 0
    def visit(lower, upper, exact, next_powers):
        nonlocal best, profile, nodes
        nodes += 1
        if lower >= 2 or upper <= best:
            return
        if upper < 2:
            best = upper
            profile = [(p, None if power is not None else e)
                       for p,e,power in zip(primes,exact,next_powers)]
            return
        choices = [(v,i) for i,v in enumerate(next_powers) if v is not None]
        if not choices:
            assert lower == upper == 2
            return
        pe, i = min(choices)
        p = primes[i]
        # Fix this exponent, then cover every larger exponent.
        fixed = list(next_powers)
        fixed[i] = None
        visit(lower, upper*Fraction(pe-1,pe),exact,fixed)
        larger = list(next_powers)
        larger[i] = pe*p
        es = list(exact)
        es[i] += 1
        visit(lower*Fraction(p*pe-1,p*(pe-1)),upper,es,larger)
    visit(Fraction(1),prod(Fraction(p,p-1) for p in primes),[0]*len(primes),primes)
    assert profile is not None
    replay = prod(Fraction(p,p-1) if e is None else Fraction(p**(e+1)-1,(p-1)*p**e)
                  for p,e in profile)
    assert best==replay<2
    print(json.dumps(dict(bound=bound,nodes=nodes,maximum_or_supremum=str(best),deficit=str(2-best),
                          tail_index=str(2/best),extremum=profile)))

if __name__ == '__main__':
    for arg in sys.argv[1:]:
        margin(int(arg))
