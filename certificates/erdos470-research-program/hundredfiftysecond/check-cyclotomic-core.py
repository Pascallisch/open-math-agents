from pathlib import Path
from runpy import run_path
from itertools import product
from math import gcd
from functools import cache

A=8633; P=[89,97]
SC={p:{q*q%p for q in range(1,p)} for p in P}

def char(z,p):
    z%=p
    if not z:return 0
    return 1 if z in SC[p] else -1

def divmonic(num,den):
    num=num[:]; quotient=[0]*(len(num)-len(den)+1)
    while len(num)>=len(den):
        off=len(num)-len(den); x=num[-1];quotient[off]=x
        for j,v in enumerate(den):num[off+j]-=x*v
        assert num[-1]==0;num.pop()
    assert num==[0]*len(num)
    return quotient

@cache
def phi(n):
    p=[-1]+[0]*(n-1)+[1]
    for d in range(1,n):
        if n%d==0:p=divmonic(p,phi(d))
    return p

def f(v,poly,p):
    z=0
    for a in poly[::-1]:z=(z*v+a)%p
    return z

def direct(n,ws=None):
    pair=set(product(range(1,89),range(1,97)));size=[]
    if ws is None:ws=[w for w in range(2,n+1) if n%w==0]
    for w in ws:
        a={r:char(f(r,phi(w),89),89) for r in range(1,89)}
        b={r:char(f(r,phi(w),97),97) for r in range(1,97)}
        pair={(r,t) for r,t in pair if a[r]*b[t]==1};size.append(len(pair))
    return pair,size

g=run_path(str(Path(__file__).with_name('odd-cyclotomic-screen.py')))
for w in range(2,141):
    for p in P:
        assert g['signs'](w,p)=={r:char(f(r,phi(w),p),p) for r in range(1,p)},(w,p)
assert direct(48,[3,6,12,16,24,48])[1]==[4138,2024,896,256,128,0]
for m in [48,60,84,132,140]:assert not direct(m)[0]
assert len(direct(24)[0])==48
for p,r in [(89,34),(97,22)]:
    assert r*r%p==p-1 and char(r,p)==1 and char(r+1,p)==-1
    assert all(char(f(r,phi(n),p),p)==1 for n in range(3,141) if n%4)
for l in [5,7,13,17,19,23,29,31,37,41,43,47]:
    # Independently compare the transfer signature to the actual monic division
    # for all six new factors at 12*l, not to the derivative's implementation.
    if gcd(l,1056)!=1:continue
    q=run_path(str(Path(__file__).with_name('successor-prime-classifier.py')))
    for d in q['D']:
        for p in P:
            for r in range(1,p):
                sign0,b=q['signatures'](p,d,r,l)
                assert sign0*char(l,p)**b==char(f(r,phi(d*l),p),p),(d,l,r,p)
print('direct polynomial cross-check over both fields on w=2..140 and transfer samples passed')
print('48 six masks: 4138,2024,896,256,128,0; 24 leaves 48; all of 48,60,84,132,140 fail')
print('Gaussian order-four universal pair and base 140 signatures agree')
