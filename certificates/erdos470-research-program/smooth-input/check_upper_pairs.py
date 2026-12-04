"""Exact target search in the surviving two-exterior cells; the final prime is unbounded."""
from fractions import Fraction as F
from functools import cache
from math import prod,gcd
from pathlib import Path
from collections import Counter
from sympy import primerange
import json,sys

P=(3,5,7,11,13,17,19,23,29,31)
here=Path(__file__).resolve().parent

def scan(E,rows):
    stats=Counter(); hits=set()
    @cache
    def omission(n):
        bits=1;mask=(1<<(E+1))-1
        for v in range(1,E+1):
            if n%v==0:
                bits=(bits|bits<<v)&mask
        return bits>>E
    def split(n,s,U,axes,fixed,visit,*args):
        v,p=min(axes);rest=tuple(item for item in axes if item[1]!=p)
        block=(v-1)//(p-1)
        if (not E%2 or block%2):
            visit(n,s,U*F(v-1,v),rest,fixed*block,*args)
        visit(n*p,s//block*(p*block+1),U,rest+((v*p,p),),fixed,*args)
    def terminal(n,s,U,axes,fixed):
        stats['last-prime boxes']+=1
        if E%gcd(fixed,n) or U<=2 or s>2*n+E:return
        if s==2*n+E:
            hits.add((n,bool(omission(n))));return
        if not axes:return
        # Positive equality is checked unconditionally, including ordinary solutions.
        split(n,s,U,axes,fixed,terminal)
    def prefix(n,s,U,axes,fixed,start,end):
        stats['prefix boxes']+=1
        # If the preceding one-exterior divisor were nondeficient, it would
        # already be semiperfect. For E<r a positive excess is also impossible.
        if E%gcd(fixed,n) or s>=2*n:return
        d=2*n-s
        start=max(start,(s-E+d-1)//d)
        if U<2:
            endcap=(2*U.denominator-1)//(2*U.denominator-U.numerator)
            end=min(end,endcap) if end is not None else endcap
        if end is not None and start>end:return
        if not axes or end is not None and end-start<=18:
            assert end is not None
            for r in primerange(start,end+1):
                if U*r>2*(r-1) and E%gcd(fixed,n*r)==0:
                    terminal(n*r,s*(r+1),U*F(r,r-1),axes+((r*r,r),),fixed)
            return
        split(n,s,U,axes,fixed,prefix,start,end)
    for _,powers,flex in rows:
        fixed=prod((p**(a+1)-1)//(p-1) for i,(p,a) in enumerate(zip(P,powers)) if i not in flex)
        n=prod(p**a for p,a in zip(P,powers));s=prod((p**(a+1)-1)//(p-1) for p,a in zip(P,powers))
        U=prod(F(p,p-1) if i in flex else F(p**(a+1)-1,p**a*(p-1)) for i,(p,a) in enumerate(zip(P,powers)))
        assert U<2
        cap=(4*U.denominator-1)//(2*U.denominator-U.numerator)
        base=tuple((P[i]**(powers[i]+1),P[i]) for i in flex)
        for q in primerange(37,cap+1):
            if U*q*q<=2*(q-1)*(q-1):continue
            prefix(n*q,s*(q+1),U*F(q,q-1),base+((q*q,q),),fixed,q+1,None)
    return {'target':E,'cells':len(rows),'counts':dict(stats),'hits':sorted(hits)}

if __name__=='__main__':
    if sys.argv[1]=='control':
        ans=scan(90,[(90,(2,1,1,0,0,0,0,0,0,0),())])
        assert (315*107*3739,True) in ans['hits']
        print(json.dumps(ans));raise SystemExit
    all_rows=json.loads((here/'reduced-boxes-13.json').read_text())
    for E in map(int,sys.argv[1:]):
        answer=scan(E,[r for r in all_rows if r[0]==E])
        print(json.dumps(answer),flush=True)
        if any(not covered for n,covered in answer['hits']):
            (here/('ALERT-upper-'+str(E)+'.json')).write_text(json.dumps(answer))
