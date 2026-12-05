"""Exact ordered-event search for B*sigma(U)-A*U=1."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from math import gcd, isqrt
from pathlib import Path
from runpy import run_path
import argparse

def valuation_power(x, p):
    exponent = 0
    while x >= p and x % p == 0:
        x //= p
        exponent += 1
    return exponent if x == 1 else 0

@lru_cache(maxsize=None)
def is_prime(n):
    return n >= 2 and (n == 2 or n % 2 == 1 and all(n % d for d in range(3, isqrt(n)+1, 2)))

def solve(A, B, rank, allowed_prime, first_max=None):
    stats=Counter()
    answers=[]

    def explore(I,last,new,pending,C,S,factors):
        stats["states"] += 1
        if new == 0 and not pending:
            if B*S-A*C == 1:
                answers.append(tuple(sorted(factors)))
            return
        assert I != A
        if new==0 and len(pending)==1:
            p=pending[0]
            k=B*S*p-A*C*(p-1)
            if k>0:
                x,rem=divmod(B*S+p-1,k)
                if rem==0:
                    a=valuation_power(x,p)
                    if a>=1 and p*x>last:
                        s=(p*x-1)//(p-1)
                        assert B*S*s-A*C*x==1
                        answers.append(tuple(sorted(factors+((p,a),))))
            stats["last_power_inversions"]+=1
            return
        if I<A:
            if not new:
                return
            bound=int(Fraction(A*new,A-I))
        else:
            # If no closure is pending, adding fresh complete blocks
            # to a nondeficient current prefix cannot give residual 1.
            if not pending:
                return
            bound=int((I*len(pending)+max(pending))/(I-A))
        if bound<=last:
            return

        for p in pending:
            w=p*p
            while w<=last:
                w*=p
            while w<=bound:
                x=w//p
                s=(w-1)//(p-1)
                unscaled=[v for v in pending if v!=p]
                if gcd(s,C*x*prod_primes(unscaled))==gcd(x,B*S)==1:
                    explore(I*Fraction(w-1,w),w,new,tuple(unscaled),C*x,S*s,
                            factors+((p,valuation_power(x,p)),))
                w*=p

        if not new:
            return
        if not pending and not factors and first_max is not None:
            bound=min(bound,first_max)
        for p in range(max(3,last+1)|1,bound+1,2):
            if allowed_prime(p) and gcd(p,A*B*C*S)==1 and is_prime(p):
                assert p not in pending
                explore(I*Fraction(p,p-1),p,new-1,pending+(p,),C,S,factors)

    def prod_primes(ps):
        n=1
        for p in ps:
            n*=p
        return n

    explore(Fraction(B),1,rank,(),1,1,())
    return answers,stats

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--first-max',type=int,default=79)
    parser.add_argument('--omitted',type=int)
    parser.add_argument('--control-only',action='store_true')
    args=parser.parse_args()
    # Positive algebraic control: 278*sigma(5^2)*sigma(7^2)-401*5^2*7^2=1.
    got,_=solve(401,278,2,lambda p:p in (5,7))
    assert got==[((5,2),(7,2))]
    A,B=46927217,30030558
    solution,stats=solve(A,B,3,lambda p:p in (5,7,13))
    assert solution==[((5,2),(7,2),(13,4))]
    print("Known rank-two and rank-three algebraic controls reproduced.",dict(stats),flush=True)
    if args.control_only:
        return
    old=run_path(str(Path(__file__).with_name("abundance-control.py")))
    bases=old["bases"]
    T,S=old["verify"](bases)
    totals=Counter()
    for u in bases:
        if args.omitted is not None and args.omitted!=u:
            continue
        t=T//(u*u)
        s=S//(u*u+u+1)
        occupied=(set(bases)-{u})|{3,5,7,11,67}
        A,B=77*t,64*s
        possible=[p for p in range(13,args.first_max+1,2)
                  if p not in occupied and gcd(p,B)==1 and is_prime(p) and A*p>B*(p+1)]
        if not possible:
            continue
        minimum=min(possible)
        admissible=lambda p:p>=minimum and p not in occupied
        solutions,counts=solve(A,B,3,admissible,first_max=args.first_max)
        totals.update(counts)
        print("Deleted base",u,"possible first bases",possible,"counts",dict(counts),"solutions",solutions,flush=True)
    print("Total",dict(totals))

if __name__=="__main__":
    main()
