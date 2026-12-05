"""Exhaust the exact C231 two-fresh-block equation on 61 fixed deficient prefixes."""
import sys
from collections import Counter
from functools import lru_cache
from math import isqrt
from pathlib import Path
from runpy import run_path

old = run_path(str(Path(__file__).with_name("abundance-control.py")))
bases = old["bases"]
base_t, base_s = old["verify"](bases)
stats = Counter()
matches = []

@lru_cache(maxsize=None)
def prime(n):
    if n < 2 or n % 2 == 0:
        return n == 2
    return all(n % p for p in range(3, isqrt(n)+1, 2))

def exponent(n, p):
    if n < p:
        return 0
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k if n == 1 else 0

def sigma(p, a):
    return (p**(a+1)-1)//(p-1)

def allowed(v, p, B, used):
    return v > p and v not in used and B % v != 0 and prime(v)

def record(omitted, p, a, q, b, A, B):
    assert B*sigma(p,a)*sigma(q,b)-A*p**a*q**b==1
    matches.append((omitted,p,a,q,b))

def fixed_first(omitted, p, a, A, B, used):
    stats["prefix_exponents_tested"] += 1
    F = B*sigma(p,a)
    G = A*p**a-F
    if G <= 0:
        return
    r, remainder = divmod(F-1,G)
    if remainder == 0 and allowed(r,p,B,used):
        record(omitted,p,a,r,1,A,B)
    r = F//G+1
    H = F+G-r*G
    if H > 0 and allowed(r,p,B,used):
        rhs, remainder = divmod(F+r-1,H)
        if remainder == 0:
            b = exponent(rhs,r)
            if b>=2:
                record(omitted,p,a,r,b,A,B)

def stable(omitted,p,A,B,h,used):
    # For a >= a0, rho(a)=A(p-1)p^a/(h p^a+B) has floor m.
    numerator = A*(p-1)
    m = (numerator-1)//h
    a0, x0 = 4,p**4
    while (numerator-m*h)*x0 < m*B:
        a0 += 1
        x0 *= p
    stats["max_stabilization_exponent"] = max(stats["max_stabilization_exponent"],a0)
    for a in range(4,a0):
        fixed_first(omitted,p,a,A,B,used)

    r = m-1
    # The unique possible singleton terminal, if an integral r exists.
    if allowed(r,p,B,used):
        stats["admissible_singleton_tails"] += 1
        coefficient = B*p-r*h
        if coefficient > 0:
            x,remainder = divmod(B*(r+1)+p-1,coefficient)
            if remainder==0:
                a = exponent(x,p)
                if a>=a0:
                    record(omitted,p,a,r,1,A,B)

    r = m
    if not allowed(r,p,B,used):
        return
    stats["admissible_repeated_tails"] += 1
    w = (p-1)*(r-1)
    C = B*p*r-A*w
    if C<=0:
        return
    K = w*(B*p*r+A*(B-w))
    # If K is zero, equality would hold identically in one exponent,
    # contradicting the recurrence R_{j+1}=r R_j+B sigma(p^a).
    if K==0:
        return
    x, a, bound = x0,a0,(abs(K)+B*r)//C
    while x<=bound:
        stats["tail_divisibility_checks"] += 1
        stats["max_tail_exponent_tested"] = max(stats["max_tail_exponent_tested"],a)
        V=C*x-B*r
        if V and K%V==0:
            y,remainder=divmod(K//V+B*p,C)
            if remainder==0:
                b=exponent(y,r)
                if b>=2:
                    record(omitted,p,a,r,b,A,B)
        a+=1
        x*=p

def prefixes():
    if sys.argv[1:]==["--restored-singleton"]:
        for omitted in bases:
            t = base_t//omitted
            s = base_s//(omitted**2+omitted+1)*(omitted+1)
            assert (77*t>64*s)==(omitted==41)
            if omitted==41:
                yield omitted,t,s,set(bases)|{67}
    elif not sys.argv[1:]:
        for omitted in bases:
            t=base_t//omitted**2
            s=base_s//(omitted**2+omitted+1)
            yield omitted,t,s,(set(bases)-{omitted})|{67}
    else:
        raise SystemExit("usage: check-two-powers.py [--restored-singleton]")

prefix_count = 0
for omitted,t,s,used in prefixes():
    prefix_count += 1
    A,B=77*t,64*s
    D=A-B
    assert D>0
    bound=(B+isqrt(B*B+D*A))//D
    for p in range(13,bound+1,2):
        if p in used or not prime(p) or D*p*p>=2*B*p+A:
            continue
        stats["smaller_prime_cases"]+=1
        if B%p==0:
            continue
        for a in (1,2,3):
            fixed_first(omitted,p,a,A,B,used)
        if A*p**4<=B*sigma(p,4):
            continue
        h=A*(p-1)-B*p
        assert h>0, (omitted,p)
        stable(omitted,p,A,B,h,used)

print("Deficient prefixes:",prefix_count)
for key,value in sorted(stats.items()):
    print(key,value)
print("Exact solutions over all positive exponents:",len(matches))
assert not matches
