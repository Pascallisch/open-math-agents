#!/usr/bin/env python3
"""Director exact complement for odd supplier exponents 1 modulo 4."""
from math import prod,isqrt
from fractions import Fraction as F
from pathlib import Path
import json
P=(5,7,89,97); START=(2,4,2,4)
T=F(3,2); Q0=F(302155,202752)
def isprime(p):
    return p>1 and all(p%i for i in range(2,isqrt(p)+1))
def I(p,e):
    return F(p**(e+1)-1,p**e*(p-1))
base_min=prod(I(p,e) for p,e in zip(P,START))
assert prod(F(p,p-1) for p in P)==Q0
def cover(r,q,rep):
    ps=(*P,r) if rep else P
    floor=(*START,3) if rep else START
    if q is not None:
        ps=(*ps,q);floor=(*floor,13 if q%7==1 else 1)
    start=tuple((e,True) for e in floor)
    steps=[2]*len(ps)
    if q is not None:steps[-1]=28 if q%7==1 else 4
    stack=[start];nodes=[];leaves=[]
    while stack:
        row=stack.pop()
        if len(nodes)>15000:raise RuntimeError('Unresolved endpoint')
        total=prod(p**e for p,(e,_) in zip(ps,row))*(1 if rep else r)
        lo=(F(1) if rep else F(r+1,r))*prod(I(p,e) for p,(e,_) in zip(ps,row))
        hi=(F(1) if rep else F(r+1,r))*prod(F(p,p-1) if free else I(p,e) for p,(e,free) in zip(ps,row))
        assert lo!=T and hi!=T
        audit={'cell':row}
        nodes.append(audit)
        if q is None and lo>T:
            audit['reason']='already above';continue
        if hi<T:
            audit['reason']='upper below';leaves.append(hi);continue
        if q is not None and total*(2*lo-3)>7:
            audit['reason']='true excess too large';continue
        active=[(p**(e+1),i) for i,(p,(e,free)) in enumerate(zip(ps,row)) if free]
        if not active:
            if q is not None and total*(2*lo-3)==7:raise ArithmeticError(('Exact E14 equality',r,q,row,total))
            if q is None:raise AssertionError('Unclassified fixed prefix')
            audit['reason']='fixed exact nonmatch';continue
        _,i=min(active)
        e,_=row[i];audit.update(reason='split',axis=i)
        stack.append(row[:i]+((e+steps[i],True),)+row[i+1:])
        stack.append(row[:i]+((e,False),)+row[i+1:])
    return (max(leaves,default=None),nodes)

def assess(ps,es):
    I0=prod(F(p,p-1) if e is None else I(p,e) for p,e in zip(ps,es))
    n=prod(p**e for p,e in zip(ps,es)) if None not in es else None
    return I0,None if n is None else n*(2*I0-3)
small=[q for q in range(17,181) if q not in P and isprime(q) and q%3==1 and q%5!=4 and q%7 in (1,6)]
assert small==[43,127]
assert all(q%7==1 for q in small)
assert assess((*P,43),(*START,13))[1]>7
assert assess((*P,127),(4,4,2,4,13))[1]>7
U,_=assess((*P,127),(2,None,None,None,None))
assert U<T
cap=F(3)/(3-2*U)
assert cap==F(34214400,226279)
def good_r(r):
    return r not in P and isprime(r) and r%3==1 and all((r+1)%p for p in P) and base_min*F(r+1,r)<T
small_r=[r for r in range(17,int(cap)+1) if r<cap and r!=127 and good_r(r)]
assert small_r==[73,103,151]
assert not [r for r in small_r if r%8==3*127%8]
print('q=43 overshoots at the lowest core. For q=127 relaxed r values',small_r,'all fail q*r=3 mod 8.')
M=Q0*F(181,180)
Rcap=1+M/(T-M)
assert Rcap==F(10948608,10597)
R=[r for r in range(17,int(Rcap)+1) if r<Rcap and good_r(r)]
desc=[];all_q=set();total_prefix=total_terminal=total_cases=0
for r in R:
    for repeated in (False,True):
        hi,pre=cover(r,None,repeated)
        row={'r':r,'repeated':repeated,'prefix':pre,'terminal':[]}
        desc.append(row)
        total_prefix+=len(pre)
        if hi is None:continue
        upper=F(3)/(3-2*hi)
        for q in range(181,int(upper)+1,2):
            if q>=upper or q%3!=1 or q%5==4 or q%7 not in (1,6) or q%8!=3*r%8 or q%49==48 or q==r or not isprime(q):
                continue
            _,tr=cover(r,q,repeated)
            row['terminal'].append({'q':q,'trace':tr})
            all_q.add(q);total_cases+=1;total_terminal+=len(tr)
assert (len(R),total_prefix,total_cases,total_terminal,len(all_q))==(44,108,163,715,64)
print('q>=181 all exact branches closed:',len(R),total_prefix,total_cases,total_terminal,len(all_q))
path=Path(__file__).with_suffix('.json')
data=json.dumps(desc,indent=2)+"\n"
if path.exists():assert path.read_text()==data
else:path.write_text(data)
