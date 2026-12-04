"""Complete all-height search of five-prime cofactors on the excess-18 cancellation curve."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from math import gcd, prod
from pathlib import Path
import json
from sympy import isprime, nextprime


@cache
def abundancy(p,e):
    return F(p**(e+1)-1,(p-1)*p**e)


def bounds(P,E,fixed):
    low=prod(abundancy(p,e) for p,e in zip(P,E))
    high=prod(abundancy(p,e) if fixed>>i&1 else F(p,p-1) for i,(p,e) in enumerate(zip(P,E)))
    return low,high


def next_coordinate(P,E,fixed):
    return min((p**(e+1),i) for i,(p,e) in enumerate(zip(P,E)) if not fixed>>i&1)[1]


def split_exponent(E,k,step):
    return E[:k]+(E[k]+step,)+E[k+1:]


def background():
    P=(3,7,13,19)
    biggest=F(0)
    states=0
    def visit(E,fixed):
        nonlocal biggest,states
        states+=1
        low,high=bounds(P,E,fixed)
        if low>=2:return
        if high<2:
            biggest=max(biggest,high)
            return
        k=next_coordinate(P,E,fixed)
        visit(E,fixed|(1<<k))
        visit(split_exponent(E,k,2),fixed)
    visit((2,2,2,2),0)
    maximum=int((2+F(24,prod(P)**2))/(2-biggest))
    return biggest,maximum,states


def allowed(p):
    return p not in (5,11,17)


def fixed_support(P,euler,stats,solutions):
    rad=prod(P)
    if gcd(euler+1,3*rad)>3:
        stats["Euler successor shares forbidden input"]+=1
        return
    init=tuple(1 if p==euler else 2 for p in P)
    def visit(E,fixed):
        stats["exponent boxes"]+=1
        low,high=bounds(P,E,fixed)
        n=prod(p**e for p,e in zip(P,E))
        if low>=2 or high<2-F(24,max(n,4001)):
            stats["abundance or size pruning"]+=1
            return
        if fixed==(1<<len(P))-1:
            if n>=4001 and low==2-F(24,n):
                u=(n-15)//6
                solutions.append({"P":P,"exponents":E,"A":n,"u":u,
                                  "integral_terminal":n==6*u+15,"prime_pair":bool(isprime(u) and isprime(u+2))})
            return
        k=next_coordinate(P,E,fixed)
        p,e=P[k],E[k]
        if gcd((p**(e+1)-1)//(p-1),3*rad)<=3:
            visit(E,fixed|(1<<k))
        else:
            stats["incompatible exact exponent"]+=1
        visit(split_exponent(E,k,4 if p==euler else 2),fixed)
    visit(init,0)


def main():
    cut=2-F(24,4001)
    # With five distinct input bases and one odd exponent the smallest A already exceeds 10^8.
    amin=3**2*7**2*13**2*19**2*23
    assert amin>10**8
    cut=2-F(24,amin)
    extreme,largest,background_states=background()
    stats=Counter()
    solutions=[]
    def supports(P,sat):
        if len(P)==5:
            stats["five-prime supports"]+=1
            for q in P:
                if q%4==1:
                    stats["Euler assignments"]+=1
                    fixed_support(P,q,stats,solutions)
            return
        remaining=5-len(P)
        if remaining==1 and sat>=cut:
            if P!=(3,7,13,19):
                raise ValueError(("another unbounded four-prime support",P,sat))
            endpoint=largest
        else:
            endpoint=None
        p=int(nextprime(P[-1]))
        while endpoint is None or p<=endpoint:
            if sat*F(p,p-1)**remaining<cut:
                break
            if allowed(p):
                supports(P+(p,),sat*F(p,p-1))
            p=int(nextprime(p))
    supports((3,7),F(7,4))
    result=dict(background_upper=[extreme.numerator,extreme.denominator],
                unbounded_support_terminal_bound=largest,background_boxes=background_states,
                counts=stats,solutions=solutions)
    print(json.dumps(result,separators=(",",":")))


if __name__=="__main__":
    main()
