"""Effective exponent restrictions for every odd inverse h at N=h*n*q^a of excess 2h."""
from collections import Counter
from itertools import product
from math import gcd,lcm,prod
from pathlib import Path
from sympy import factorint,n_order,primerange
import json,sys
R=Path(__file__).resolve().parent
def val(n,p):
 v=0
 while n%p==0:n//=p;v+=1
 return v
def birch(l,q,cap=None):
    pw=1;b=0
    while cap is None or 2*pw*l<=cap:
        b+=1;pw*=l;T=2*pw;ds=[];x=1
        while x<=T:
            y=x
            while y<=T:ds.append(y);y*=q
            x*=l
        ds.sort();v=1;mask=(1<<(T+1))-1
        for i,x in enumerate(ds):
            v|=(v<<x)&mask
            if v>>T:break
        else:continue
        # Construct just the positive certificate by recomputation at each step.
        rem=T;O=[]
        for j in reversed(range(i+1)):
            w=1;m=(1<<(rem+1))-1
            for z in ds[:j]:w|=(w<<z)&m
            if w>>rem:continue
            O.append(ds[j]);rem-=ds[j];assert rem>=0
        assert rem==0 and sum(O)==T and len(O)==len(set(O)) and all(q**(b-1)*pw%z==0 for z in O)
        return [b,O]
def oracle(n,q,plants=None,search=False):
    assert n%q and n>0
    orders={int(r):int(n_order(q,r)) for r in factorint(n+q) if r>2}
    F={}
    for o in orders.values():
        for p in factorint(o):
            e=F.get(p,0)
            while p**(e+1) in orders.values():e+=1
            F[p]=max(e,F.get(p,0))
    if q%4==3:
        j=1
        while 2**(j+1) in orders.values():j+=1
        F[2]=j
    ram={}
    for l in factorint(gcd(q-1,n+1)):
        if l==2:continue
        cert=(plants or {}).get((l,q))
        if cert is None and search:cert=birch(l,q)
        if not cert:raise ValueError(('pending Birch certificate',n,q,l))
        b=cert[0];v=val(n+q,l);F[l]=v+b-1;ram[l]=[v,cert]
    vals=[1]
    for p,k in F.items():vals=[i*p**e for i in vals for e in range(k+1)]
    return dict(n=n,q=q,orders=orders,ramified=ram,admissible_a=sorted(z-1 for z in vals if z>1))
def main():
    pairs=[(3,7),(3,13),(3,19),(3,31),(5,11),(5,31),(7,29),(7,43)]
    plants={}
    for l,q in pairs:
        Z=birch(l,q,50000000);print('Birch',l,q,Z,flush=True)
        if Z:plants[l,q]=Z
    rows=[]
    for n,q in [(23,3),(25,3),(243,5),(5,7),(11,13),(5,19),(29,31),(9,11),(13,29),(13,43),(3,11),(7,29),(15,17),(31,127)]:
        try:z=oracle(n,q,plants)
        except ValueError as err:print(err,flush=True);continue
        rows.append(z);print('oracle',n,q,z['orders'],z['admissible_a'],flush=True)
    data=dict(plants={f'{l},{q}':v for (l,q),v in plants.items()},rows=rows);(R/'direct-exponent-orders.json').write_text(json.dumps(data,separators=(',',':'))+'\n')
if __name__=='__main__':
    if len(sys.argv)==3:print(json.dumps(oracle(int(sys.argv[1]),int(sys.argv[2]),search=True)))
    else:main()
