"""Exact polynomial arithmetic over Z with coefficient lists [c0, c1, ...]."""
from fractions import Fraction
def add(a,b):
    n=max(len(a),len(b)); return [(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(n)]
def sub(a,b):
    n=max(len(a),len(b)); return [(a[i] if i<len(a) else 0)-(b[i] if i<len(b) else 0) for i in range(n)]
def mul(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]+=x*y
    return r
def prod(fs):
    r=[1]
    for f in fs: r=mul(r,f)
    return r
def ev(a,t):
    s=0
    for c in reversed(a): s=s*t+c
    return s
def lin(c): return [c,1]   # T + c
def fmt(a):
    terms=[]
    for i in range(len(a)-1,-1,-1):
        c=a[i]
        if c==0: continue
        terms.append(f"{c:+d}" + ("" if i==0 else ("*T" if i==1 else f"*T^{i}")))
    return " ".join(terms) or "0"
