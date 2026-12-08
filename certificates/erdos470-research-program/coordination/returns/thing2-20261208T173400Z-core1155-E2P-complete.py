#!/usr/bin/env python3
"""Exact polynomial intervals for E=2P, terminal height one; all early heights."""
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
def polynomials(d,hs,ceiling=False,k=5,high=False,upper=False):
    B,A=[1],[1]
    for shift,h in zip((d,4,8),hs):
        p=[shift,3]
        if h==k and ceiling:
            B=mul(B,add(p,[-1])); A=mul(A,p)
        else:
            B=mul(B,apo(p,h)); A=mul(A,geom(p,h))
    W=mul([-1,1], A)
    D=add(mul([0,1],B),scale(W,-1))
    if high:
        N=mul([0,1],B)
        if not upper:
            N=add(mul([0,0,12],N),scale(D,-1))
            D=mul([0,0,12],D)
    else:
        N=W if ceiling else add(W,[0,-1])
    Q,R=divrem(N,D)
    assert len(Q) <= 3 and add(mul(Q,D),R) == N
    return N,D,Q,R

def boxed_check(k,high=False):
    out={}
    for d in (-2,2):
        peak=0; audit=[]; failed=[]; cells=0; exact_intervals=0
        for hs in product(range(1,k+1),repeat=3):
            a,b=polynomials(d,hs,False,k,high,False),polynomials(d,hs,k in hs,k,high,True)
            den=lcm(*(x.denominator for f in (a,b) for x in f[2]))
            if a[2]!=b[2] or not a[3] or not b[3] or (a[3][-1]>0)!=(b[3][-1]>0):
                failed.append((hs, a[2]==b[2], a[3][-1] if a[3] else 0,b[3][-1] if b[3] else 0));continue
            bound=max(exact_cutoff(f[1],scale(f[3],den)) for f in (a,b))
            peak=max(peak,bound)
            cells+=1
            for L in range(385,bound,385*384):
                exact_intervals+=1
                assert min(evaluate(f[1],L) for f in (a,b))>0
                vals=[Fraction(evaluate(f[0],L),evaluate(f[1],L)) for f in (a,b)]
                assert vals[0]<=vals[1]
                if -((-vals[0].numerator)//vals[0].denominator)<=vals[1].numerator//vals[1].denominator:
                    audit.append((hs,L,vals))
        out[d]=dict(peak=peak,cells=cells,exact_intervals=exact_intervals,failed=failed,audit=audit)
    return out

if __name__=='__main__':
    for high in (False,True):
        data=boxed_check(4,high)
        print(high,data)
        assert all(v['cells']==64 and not v['failed'] and not v['audit'] for v in data.values())
