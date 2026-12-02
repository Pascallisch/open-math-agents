"""Check the interval certificate for the 25-prime semiperfectness theorem.

Use Python 3.10+ with assertions enabled. Run min_excess_check.cpp as well.
For an ordered list of divisors with sum T, write g = max(d - sum(earlier d)).
Suppose all subset sums in [L,T-L] are attainable. When a new prime p is
adjoined, append the p-scaled list after the old list. Each new element pd
extends the current interval if pd <= 1 + T - 2L + p*sum(earlier d).
The sufficient condition p*g <= T-2L+1 also shows that the new ordering
gap is at most g (g >= 1). Total becomes (p+1)T and L stays fixed.
The seed omits its largest divisor. Every extension therefore uses proper
divisors. A subset with sum E leaves proper divisors with sum n.
"""
from functools import cache
from math import gcd, isqrt, prod

MIN_EXCESS=464833381567011058903344370894637846

@cache
def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

@cache
def seed(primes):
    b = prod(primes)
    ds = sorted(x for x in range(1,b) if b%x==0)
    total = sum(ds)
    sums = 1
    s = g = 0
    for x in ds:
        g=max(g,x-s)
        s+=x
        sums|=sums<<x
    low = max((x+1 for x in range(total//2+1) if not ((sums>>x)&1)),default=0)
    assert low<=total//2
    assert all((sums>>x)&1 for x in range(low,total-low+1))
    return total,g,low

def solve(k):
    nodes = pairs = 0
    seeds=set()
    def visit(path, m, s, r, total, g, low):
        nonlocal nodes,pairs
        nodes+=1
        if len(path)==4:
            total,g,low=seed(path)
            seeds.add(path)
        last=path[-1] if path else 1
        deficit=2*m-s
        assert deficit>0
        if r==2:
            rhs=s*s+deficit*(s-2)
            if rhs<=0:return
            upper=(s+isqrt(rhs))//deficit
            lower=max(last+1, s//deficit+1)
            # p yielding a nondeficient prefix is handled by induction in k.
            if lower>upper:return
            if len(path)<4:
                # For at most 5 prime factors, enumerate the penultimate primes to prove
                # the returned coarse upper bound contains no admissible completion.
                for p in range(lower,upper+1):
                    if not prime(p) or gcd(p+1,m)!=1 or s%p==0:continue
                    upperq=(s*(p+1)-1)//(deficit*p-s)
                    assert not any(prime(q) and gcd(q+1,m*p)==1 and s*(p+1)%q for q in range(p+1,upperq+1))
                return
            pairs+=1
            assert upper*g<=total-2*low+1
            qmax=(s*(lower+1)-1)//(deficit*lower-s)
            # qmax decreases with p, and the interval available before adjoining q grows.
            assert qmax*g <= total*(lower+1)-2*low+1, (k,path,lower,upper,qmax)
            assert low<=MIN_EXCESS
            # E < s*(p+1), whereas the total of our final divisors is
            # total*(p+1)*(q+1), even with the initial base divisor omitted.
            assert (total*(lower+1)-s)*(lower+1)>=low
            return
        def eligible(p):
            while not prime(p) or gcd(m,p+1)!=1 or s%p==0:
                p+=2
            return p
        end=last
        window=[]
        for _ in range(r):
            end=eligible(end+2)
            window.append(end)
        while s*prod(p+1 for p in window)>2*m*prod(window):
            p=window.pop(0)
            if s*(p+1)<2*m*p:
                if len(path)>=4:
                    assert p*g<=total-2*low+1
                visit(path+(p,),m*p,s*(p+1),r-1,total*(p+1),g,low)
            end=eligible(end+2)
            window.append(end)
    visit((),1,1,k,0,0,0)
    print(k,nodes,pairs,sorted(seeds),flush=True)

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Run without -O so all certificates are checked")
    print("k visited_prefixes final_pair_ranges seeds_considered")
    for k in range(2,26):
        solve(k)
