# Exact event-process reconstruction for Dot 19444f3c.
from fractions import Fraction
from math import gcd

def factor(n):
    f=[]; d=3
    while d*d<=n:
        if n%d==0:
            a=0
            while n%d==0: n//=d; a+=1
            f.append((d,a))
        d+=2
    if n>1: f.append((n,1))
    return f

def sigma_pp(p,a):
    return (p**(a+1)-1)//(p-1)

def events(fac):
    ev=set()
    for p,a in fac:
        ev.add(p); ev.add(p**a)
    return sorted(ev)

def state(fac,x):
    """R=U/D (unreduced) before next event x. returns U,D, classes"""
    U=1;D=1; ex=[];pa=[];un=[]
    for p,a in fac:
        n=p**a
        if n<x:
            U*=sigma_pp(p,a); D*=n; ex.append((p,a))
        elif p<x<=n:
            U*=p; D*=p-1; pa.append((p,a))
        else:
            un.append((p,a))
    return U,D,ex,pa,un

def sigma(fac):
    s=1
    for p,a in fac: s*=sigma_pp(p,a)
    return s

def prod(fac):
    n=1
    for p,a in fac: n*=p**a
    return n
