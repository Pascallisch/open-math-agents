#!/usr/bin/env python3
"""Exact polynomial intervals for the first positive four-block actual excess shifts."""
from fractions import Fraction
from itertools import product
from math import lcm

def trim(a):
    while a and a[-1] == 0:
        a.pop()
    return a

def add(a, b):
    out = [0] * max(len(a), len(b))
    for f in (a, b):
        for i, x in enumerate(f):
            out[i] += x
    return trim(out)

def scale(a, c):
    return trim([x*c for x in a])

def mul(a, b):
    return add_many([([0]*i) + scale(b, x) for i, x in enumerate(a)])

def add_many(a):
    out = []
    for f in a:
        out = add(out, f)
    return out

def apo(a, n):
    out = [1]
    for _ in range(n):
        out = mul(out, a)
    return out

def geom(a, n):
    return add_many(apo(a, i) for i in range(n+1))

def evaluate(a, z):
    out = 0
    for x in reversed(a):
        out = out*z + x
    return out

def divrem(a, b):
    rem = list(a)
    q = [0] * (len(a)-len(b)+1)
    while len(rem) >= len(b):
        gap = len(rem)-len(b)
        q[gap] = Fraction(rem[-1], b[-1])
        rem = add(rem, [0]*gap + scale(b, -q[gap]))
    return trim(q), rem

def pad(a, n):
    return a+[0]*(n-len(a))

def exact_cutoff(D, R):
    n, m = len(D)-1, len(R)-1
    assert n > m >= 0 and D[-1] > 0
    # A positive leading term dominates the sum of all adverse terms
    # at B and forever after, after dividing by its leading power.
    low = [min(0, x) for x in D[:-1]]+[D[-1]]
    absol = [abs(x) for x in R]
    lead = [-abs(x) for x in R[:-1]]+[abs(R[-1])]
    B = 385
    while evaluate(add(low, scale(pad(absol,n+1),-1)),B) <= 0 or evaluate(lead,B) <= 0:
        B *= 2
    return B
def pset(shifts,hs,upper=False):
    B,A=[1],[1]
    for s,h in zip(shifts,hs):
        p=[s,3]
        if h==4 and upper:
            A=mul(A,p);B=mul(B,add(p,[-1]))
        else:
            A=mul(A,geom(p,h));B=mul(B,apo(p,h))
    W=mul([-1,1],A)
    D=add(mul([0,1],B),scale(W,-1))
    return B,A,W,D

def bounds(shifts,hs,delta,high,upper):
    B,A,W,D=pset(shifts,hs,upper)
    if high:
        N=mul([0,1],B)
        if not upper:
            _,_,W1,D1=pset(shifts,(1,1,1))
            N=add(mul(N,W1),scale(mul(D,D1),-3))
            D=mul(D,W1)
    else:
        N=W if upper and 4 in hs else add(W,[-delta,-1])
    Q,R=divrem(N,D)
    assert add(mul(Q,D),R)==N
    return N,D,Q,R

def check(delta):
    fails=[]
    peak=0
    failures_poly=0
    cases=0
    for a,b,j in ((2,6,-2),(4,6,2),(4,10,2),(6,10,2)):
        d=6*delta-j
        shifts=(d,d+a,d+b)
        for high in (False,True):
            for hs in product(range(1,5),repeat=3):
                z=[bounds(shifts,hs,delta,high,upper) for upper in (False,True)]
                if z[0][2]!=z[1][2] or not z[0][3] or not z[1][3] or z[0][3][-1]*z[1][3][-1]<=0:
                    failures_poly+=1
                    fails.append((a,b,j,high,hs,'poly'))
                    continue
                K=lcm(*(x.denominator for f in z for x in f[2]))
                B=max(exact_cutoff(f[1],scale(f[3],K)) for f in z)
                peak=max(peak,B)
                for L in range(385+385*384,B,385*384):
                    if 5*d>=3*L: continue
                    if any(evaluate(f[1],L)<=0 for f in z):
                        fails.append((a,b,j,high,hs,'bad denom',L));continue
                    ar=[Fraction(evaluate(f[0],L),evaluate(f[1],L)) for f in z]
                    cases+=1
                    if -((-ar[0].numerator)//ar[0].denominator)<=ar[1].numerator//ar[1].denominator:
                        fails.append((a,b,j,high,hs,'integer window',L,ar))
    return peak,cases,failures_poly,fails

if __name__=='__main__':
    for delta in [4,6,10,12,16,18,22,24,28,30,34,36,40,42,46,48]:
        B,c,f,hits=check(delta)
        print(delta,B,c,f,len(hits),flush=True)
        assert f==0 and not hits
