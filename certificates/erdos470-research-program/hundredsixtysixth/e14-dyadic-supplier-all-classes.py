#!/usr/bin/env python3
"""Exact monotone cover for both order-one and order-two odd suppliers."""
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
desc=[]
def cover(r,q,rep):
    ps=(*P,r) if rep else P
    floor=(*START,3) if rep else START
    if q is not None:
        ps=(*ps,q);floor=(*floor,3)
    start=tuple((e,True) for e in floor)
    steps=[2]*len(ps)
    if q is not None:steps[-1]=4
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
counts=[]
for orderclass in (1,6):
    for dyadic in (1,3,5,7):
        residue=next(p for p in range(1,841) if p%7==orderclass and p%8==dyadic and p%3==p%5==1)
        first=next(p for p in range(residue,10000,840) if isprime(p))
        M=Q0*F(first,first-1)
        r_bound=1+M/(T-M)
        r_values=[r for r in range(17,int(r_bound)+1) if r<r_bound and r%8==3*dyadic%8 and r%3==1
                  and isprime(r) and r not in P and all((r+1)%p for p in P) and base_min*F(r+1,r)<T]
        part={'q mod 7':orderclass,'q mod 8':dyadic,'residue':residue,'min_q':first,'r_values':r_values,
              'prefixes':[],'terminals':[]}
        for r in r_values:
            for rep in (False,True):
                upper,trace=cover(r,None,rep)
                part['prefixes'].append({'r':r,'repeated':rep,'trace':trace,'upper':str(upper)})
                if upper is None:continue
                cutoff=3/(3-2*upper)
                for q in range(first,int(cutoff)+1,840):
                    if q in (*P,r) or q>=cutoff or not isprime(q):continue
                    _,terminal=cover(r,q,rep)
                    part['terminals'].append({'r':r,'q':q,'repeated':rep,'trace':terminal})
        counts.append((len(r_values),len(part['terminals']),sum(len(x['trace']) for x in part['prefixes']),
                       sum(len(x['trace']) for x in part['terminals'])))
        print(orderclass,dyadic,first,counts[-1])
        desc.append(part)
assert counts==[(1,2,2,16),(5,12,14,32),(3,3,22,13),(1,10,2,50),
                (1,4,2,18),(1,2,6,2),(13,30,42,122),(1,9,2,65)]
path=Path(__file__).with_suffix('.json')
data=json.dumps(desc,indent=2)+"\n"
if path.exists():assert path.read_text()==data
else:path.write_text(data)
print('Counts: r-list incidences, pair-height cases, prefix nodes, terminal nodes:',
      tuple(sum(x[i] for x in counts) for i in range(4)))
