"""Exact three-fresh-block check on 61 C231 prefixes, with a smaller-prime cap."""
import argparse
from collections import Counter
from functools import lru_cache
from math import isqrt, prod
from pathlib import Path
from runpy import run_path
from sympy import isprime as isprime_u64

source = run_path(str(Path(__file__).with_name("abundance-control.py")))
bases = source["bases"]
T, S = source["verify"](bases)
parser = argparse.ArgumentParser()
parser.add_argument("--first-max",type=int,default=503)
parser.add_argument("--verbose",action="store_true")
args = parser.parse_args()
counts = Counter()
solutions = []

@lru_cache(maxsize=None)
def prime(n):
    if n < 2**64:
        # SymPy's isprime contract is deterministic below 2**64.
        return bool(isprime_u64(n))
    return n % 2 == 1 and all(n % j for j in range(3,isqrt(n)+1,2))

def sig(p, a):
    return (p**(a+1)-1)//(p-1)

def power(n,p):
    if n<p:
        return 0
    a=0
    while n%p==0:
        a+=1
        n//=p
    return a if n==1 else 0

def interval_bound(A,B):
    D=A-B
    assert D>0
    return (B+isqrt(B*B+A*D))//D

def two_fixed_bases(A,B,p,r,min_a,min_b):
    assert p < r
    if B%p==0 or B%r==0:
        return
    w=(p-1)*(r-1)
    C=B*p*r-A*w
    if C<=0:
        return
    constant=w*(B*p*r+A*(B-w))
    if not constant:
        return
    a=min_a
    x=p**a
    cap=(abs(constant)+B*r)//C
    while x<=cap:
        counts["bounded_divisibility_tests"]+=1
        left=C*x-B*r
        if left and constant%left==0:
            y,rem=divmod(constant//left+B*p,C)
            b=power(y,r) if rem==0 else 0
            if b>=min_b:
                assert B*sig(p,a)*sig(r,b)-A*x*y==1
                yield (p,a),(r,b)
        a+=1
        x*=p

def admissible(r, min_r, B, used):
    return r>min_r and r not in used and B%r!=0 and prime(r)

def two_unknown_exponents(A,B,p,min_a,min_r,used):
    """Smaller prime p fixed, terminal prime and both exponents unknown."""
    if B%p==0:
        return
    h=A*(p-1)-B*p
    assert h!=0
    a=min_a
    if h>0:
        numerator=A*(p-1)
        m=(numerator-1)//h
        while (numerator-m*h)*p**a<m*B:
            a+=1
        cutoff=a
    else:
        cutoff=None
    a=min_a
    while cutoff is None or a<cutoff:
        counts["two_block_prefix_exponents"]+=1
        F=B*sig(p,a)
        G=A*p**a-F
        if G<=0:
            return
        r,rem=divmod(F-1,G)
        if rem==0 and admissible(r,min_r,B,used):
            yield (p,a),(r,1)
        r=F//G+1
        H=F+G-r*G
        if H>0 and admissible(r,min_r,B,used):
            y,rem=divmod(F+r-1,H)
            b=power(y,r) if rem==0 else 0
            if b>=2:
                yield (p,a),(r,b)
        a+=1
    r=m-1
    if admissible(r,min_r,B,used):
        coefficient=B*p-r*h
        if coefficient>0:
            x,rem=divmod(B*(r+1)+p-1,coefficient)
            a=power(x,p) if rem==0 else 0
            if a>=cutoff:
                yield (p,a),(r,1)
    if admissible(m,min_r,B,used):
        yield from two_fixed_bases(A,B,p,m,cutoff,2)

def three_blocks(A,B,p,q,used):
    """First two primes fixed and ordered; all exponents and terminal base free."""
    if B%q==0 or A*p*q <= B*(p+1)*(q+1):
        return
    counts["deficient_minimum_pairs"]+=1
    numerator=A*(p-1)*(q-1)
    denominator=numerator-B*p*q
    assert denominator!=0
    if denominator<0:
        counts["double_saturation_crossings"]+=1
        # If p^2 q already crosses, reduce to a=1. Otherwise select a
        # deficient-edge partition using a diagonal nondeficient prefix.
        if A*p*p*q <= B*sig(p,2)*(q+1):
            for pair in two_unknown_exponents(A*p,B*(p+1),q,1,q,used|{p,q}):
                yield (p,1),*pair
        else:
            k=2
            while A*p**k*q**k>B*sig(p,k)*sig(q,k):
                k+=1
            counts["max_crossing_cutoff"]=max(k,counts["max_crossing_cutoff"])
            for a in range(1,k):
                for pair in two_unknown_exponents(A*p**a,B*sig(p,a),q,1,q,used|{p,q}):
                    yield (p,a),*pair
            for b in range(1,k):
                for pair in two_unknown_exponents(A*q**b,B*sig(q,b),p,k,q,used|{p,q}):
                    yield (q,b),*pair
        return

    counts["deficient_double_saturations"]+=1
    m=(numerator-1)//denominator
    k=1
    while True:
        Ak=A*p**k*q**k
        Bk=B*sig(p,k)*sig(q,k)
        assert Ak>Bk
        if Ak>=m*(Ak-Bk):
            break
        k+=1
    counts["maximum_plateau_start"] = max(k,counts["maximum_plateau_start"])
    for a in range(1,k):
        for pair in two_unknown_exponents(A*p**a,B*sig(p,a),q,1,q,used|{p,q}):
            yield (p,a),*pair
    for b in range(1,k):
        for pair in two_unknown_exponents(A*q**b,B*sig(q,b),p,k,q,used|{p,q}):
            yield (q,b),*pair
    if admissible(m-1,q,B,used):
        for pair in two_fixed_bases(A*(m-1),B*m,p,q,k,k):
            yield *pair,(m-1,1)
    r=m
    if admissible(r,q,B,used):
        assert Ak*(r-1)<Bk*r
        c0=1
        while Ak*r**c0>Bk*sig(r,c0):
            c0+=1
        counts["max_terminal_exponent_bound"] = max(counts["max_terminal_exponent_bound"],c0)
        for c in range(2,c0+1):
            for pair in two_fixed_bases(A*r**c,B*sig(r,c),p,q,k,k):
                yield *pair,(r,c)

for old in bases:
    t=T//old**2
    s=S//(old*old+old+1)
    A,B=77*t,64*s
    used=set(bases)|{3,5,7,11,67}
    def checked(blocks):
        assert B*prod(sig(r,e) for r,e in blocks)-A*prod(r**e for r,e in blocks)==1
        solutions.append((old,blocks))

    prior = counts["smallest_base_cases"]
    for p in range(13,min(args.first_max,(3*A-1)//(A-B))+1,2):
        if p in used or not prime(p) or B%p==0 or A*p<=B*(p+1):
            continue
        counts["smallest_base_cases"]+=1
        Ad,Bd=A*(p-1),B*p
        assert Ad!=Bd
        if Ad<Bd:
            counts["first_saturation_crossings"]+=1
            a=1
            while A*p**a>B*sig(p,a):
                Ap,Bp=A*p**a,B*sig(p,a)
                for q in range(p+2,interval_bound(Ap,Bp)+1,2):
                    if q in used or not prime(q) or Bp%q==0 or Ap*q<=Bp*(q+1):
                        continue
                    for pair in two_unknown_exponents(Ap,Bp,q,1,q,used|{p,q}):
                        checked(((p,a),*pair))
                a+=1
        else:
            bound=interval_bound(Ad,Bd)
            for q in range(p+2,bound+1,2):
                if q not in used and prime(q):
                    counts["allowed_middle_primes_before_deficiency"]+=1
                    for blocks in three_blocks(A,B,p,q,used):
                        checked(blocks)
    if args.verbose and counts["smallest_base_cases"]!=prior:
        print("Omitted",old,"cumulative first prime cases",counts["smallest_base_cases"],flush=True)
print("Fixed deficient deletion prefixes:",len(bases))
for key,val in sorted(counts.items()):
    print(key,val)
print("Exact matches with smallest fresh base at most",args.first_max,":",solutions)
assert not solutions
