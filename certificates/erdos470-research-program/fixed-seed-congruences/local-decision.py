"""Decide fixed-modulus feasibility for arbitrarily rough prime-square extensions of a deficient odd seed."""
from collections import deque
from math import gcd
from itertools import count
import sys
from sympy import Poly, symbols, discriminant, factorint, divisor_sigma, primerange, sqrt_mod

def f(x):
    return x*x+x+1

def bad_primes(b,t):
    s=int(divisor_sigma(b))
    if b<1 or b%2==0 or s>=2*b:
        raise ValueError('require a positive odd deficient seed')
    x=symbols('x')
    for c in count(1):
        v=s*f(c); h=b*c*c
        a=v*f(x)-2*h*x*x
        d=Poly((v*f(x))**2-4*a*(v*f(x)-t),x)
        disc=int(discriminant(d.as_expr(),x))
        if d.degree()==4 and disc:
            bad=abs(int(d.LC())*disc*c*b*s*f(c))
            return c,sorted(set(factorint(bad))|set(primerange(2,41)))

def simple(b,s,t,l,c):
    if l==2:return False
    # Optional accelerators only. The finite monoid test below is exhaustive.
    for prefix in ((),(c,),(1,),(1,1),(1,1,1),(1,2),(2,)):
        if any(a%l==0 for a in prefix):
            continue
        h=b; v=s
        for a in prefix:
            h*=a*a;v*=f(a)
        for a0 in [None,*range(1,min(l,50))]:
            h1=h if a0 is None else h*a0*a0
            v1=v if a0 is None else v*f(a0)
            A=(v1-2*h1)%l; B=v1%l; C=(v1-t)%l
            if A:
                roots=[(int(z)-B)*pow(2*A,-1,l)%l for z in sqrt_mod((B*B-4*A*C)%l,l,all_roots=True)]
            elif B:
                roots=[-C*pow(B,-1,l)%l]
            else:
                continue
            if any(y%l and (2*A*y+B)%l for y in roots):
                return True
    return False

def feasible(b,s,t,l,m):
    good=lambda a:(s*a[1]-2*b*a[0]-t)%m==0
    seen={(1,1)}
    if good((1,1)):return True
    for a in range(1,m):
        if a%l==0:continue
        gen=(a*a%m,f(a)%m)
        if gen in seen:continue
        # Reach all products of earlier generators and any power of the new generator.
        todo=deque(seen)
        while todo:
            u,v=todo.popleft()
            w=(u*gen[0]%m,v*gen[1]%m)
            if w in seen:continue
            if good(w):return True
            todo.append(w);seen.add(w)
    return False

def decide(b,t):
    c,L=bad_primes(b,t);s=int(divisor_sigma(b))
    print('seed',b,'target',t,'auxiliary coordinate',c,'finite primes',L)
    for l in L:
        if simple(b,s,t,l,c):continue
        u=3 if l in (2,7) else 2
        d=4*b*(u*u-1);v=0
        while d%l==0:
            v+=1;d//=l
        for j in range(1,2*v+2):
            if not feasible(b,s,t,l,l**j):
                return 'obstruction modulo '+str(l**j)
    return 'passes every fixed modulus'

if __name__=='__main__':
    for i in range(1,len(sys.argv),2):
        print(decide(int(sys.argv[i]),int(sys.argv[i+1])),flush=True)
