"""Search for odd squarefree weird numbers of excess six divisible by three.

For n = 3*m with gcd(m,15) = 1, the equation is 2*sigma(m) = 3*(m+1).
The search below covers m with 2 through 9 distinct prime factors. Run with
Python 3 and SymPy; the divisor enumerations use certified factorizations.
"""
from functools import cache
from itertools import count
from math import gcd, isqrt, prod
from sympy import factorint

@cache
def is_prime_small(p):
    return p > 1 and all(p%d for d in range(2,isqrt(p)+1))

@cache
def next_prime(last):
    p=last+2
    while not is_prime_small(p):
        p+=2
    return p

def eligible(last,m):
    p=next_prime(last)
    while gcd(p+1,m)>1:
        p=next_prime(p)
    return p

@cache
def certified_prime(p):
    if p < 65536:
        return is_prime_small(p)
    factors=exact_factors(p-1)
    # Lucas primality criterion: the order of a unit is divisible by
    # each full prime-power factor of p-1, so phi(p) >= p-1.
    for base in count(2):
        if pow(base,p-1,p)!=1:
            return False
        if all(pow(base,(p-1)//r,p)!=1 for r,_ in factors):
            return True

def exact_factors(n):
    fs=[(int(p),int(e)) for p,e in factorint(n).items()]
    if prod(p**e for p,e in fs)!=n or any(e<1 or not certified_prime(p) for p,e in fs):
        raise ValueError(f"Unverified factorization of {n}")
    return fs

def factors_up_to(n,limit):
    ds=[1]
    for base,exponent in exact_factors(n):
        previous=ds.copy()
        power=1
        for _ in range(exponent):
            power*=base
            ds.extend(x*power for x in previous if x*power<=limit)
    return ds

def visit(m,s,last,r,stats):
    # s = 2*sigma(m). Every proper nonempty prefix must have 3*m>s,
    # since a nondeficient prefix b and a nontrivial cofactor t give
    # 2*sigma(b*t)>=3*b*(t+1)>3*b*t+3, and b>1.
    d=3*m-s
    if r==2:
        rhs=s*s+d*(s-3)
        if rhs<=0:return
        root=isqrt(rhs)
        upper=(s+root)//d
        lower=max(last,s//d)
        if lower>=upper:return
        stats[0]+=1
        # For p<q, (dp-s)(dq-s)=rhs with both factors positive.
        if upper-lower<=6000:
            ps=range(lower+1+(lower%2),upper+1,2)
        else:
            stats[1]+=1
            ps=((f+s)//d for f in factors_up_to(rhs,root) if (f+s)%d==0)
        for p in ps:
            if p<=lower or p>upper or gcd(p+1,m)>1:continue
            q,rem=divmod(s*(p+1)-3,d*p-s)
            if rem or q<=p:continue
            if certified_prime(p) and certified_prime(q):
                assert s*(p+1)*(q+1)==3*m*p*q+3
                print("FOUND",3*m*p*q,m,p,q,flush=True)
                stats[2]+=1
        return
    end=last
    window=[]
    for _ in range(r):
        end=eligible(end,m)
        window.append(end)
    while s*prod(p+1 for p in window)>3*m*prod(window):
        p=window.pop(0)
        if s*(p+1)<3*m*p:
            visit(m*p,s*(p+1),p,r-1,stats)
        end=eligible(end,m)
        window.append(end)

if __name__=="__main__":
    for k in range(2,10):
        stats=[0,0,0]
        visit(1,2,5,k,stats)
        print(k,*stats,flush=True)
