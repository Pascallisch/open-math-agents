"""Exact refinement of all unbounded exponents left by the interval sieve."""
from math import prod
from pathlib import Path
from sys import argv

PRIMES=(3,13,23,29,31)
FLOORS=(12,6,4,4,6)
LIMIT=10**21

def sigma_power(r, x):
    return (r*x-1)//(r-1)

def refine(n, sigma, tails, targets):
    stack=[(n,sigma,tails)]
    visited=0
    found=set()
    while stack:
        n,s,free=stack.pop()
        visited+=1
        lower_n=n*prod(x for r,x,jump in free)
        lower_s=s*prod(sigma_power(r,x) for r,x,jump in free)
        # If the floor is already over the target, increasing any exponent
        # increases both its abundancy and its size.
        if lower_s-2*lower_n>max(targets):
            continue
        if s*prod(r for r,x,jump in free)<=2*n*prod(r-1 for r,x,jump in free):
            continue
        if not free:
            if s-2*n in targets: found.add((n,s-2*n))
            continue
        r,x,jump=min(free,key=lambda v:v[0]*v[1])
        rest=tuple(t for t in free if t[0]!=r)
        stack.append((n*x,s*sigma_power(r,x),rest))
        stack.append((n,s,rest+((r,x*jump,jump),)))
    return visited,found

def cell(line):
    *es,p,q,i,j=map(int,line.split())
    assert len(es)==5 and 524309<=p<q<=1719019 and i in (1,2) and j in (1,2)
    n=11**4
    s=16105
    tails=[]
    for r,e,floor in zip(PRIMES,es,FLOORS):
        if e<0:
            e=floor
            while r**(e+1)<LIMIT:e+=2
            tails.append((r,r**e,r*r))
        else:
            n*=r**e
            s*=sigma_power(r,r**e)
    for r,e in ((p,i),(q,j)):
        if e==1:
            n*=r;s*=r+1
        else:
            tails.append((r,r*r,r))
    return refine(n,s,tuple(tails),{6,18})

if __name__=='__main__':
    assert (945,30) in refine(35,48,((3,27,9),),{30})[1]
    data=Path(argv[1]).read_text().splitlines()
    boxes=0; hits=set()
    for line in data:
        t,m=cell(line)
        boxes+=t;hits.update(m)
    print('retained exterior classes',len(data),'exact boxes',boxes,'solutions',sorted(hits))
