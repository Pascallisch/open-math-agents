"""Subdivide unstable previous exponent boxes until every possible third prime lies in a short exact interval."""
from math import prod
from collections import Counter
from pathlib import Path
from fractions import Fraction
import json,hashlib
from sympy import primerange,isprime
from outer15_all_exponents import f,family
from outer15_three_rough import data
R=Path(__file__).resolve().parent
def run(qs,U,A,E=30):
    stats=Counter();hits=set();trace=hashlib.sha256()
    def ends(U,axes):
        h,s,up=data(qs,U,axes);assert up<2;ratio=up/(2-up)
        top=(ratio.numerator+ratio.denominator-1)//ratio.denominator
        low=max(qs[-1]+1,(s-E+(2*h-s)-1)//(2*h-s))
        return h,s,low,top
    def visit(U,axes):
        stats['boxes']+=1;h,s,low,top=ends(U,axes)
        if top-low<=24 or not axes:
            F=[i for i in range(len(qs)) if i not in axes]
            H=15*prod(f(qs[i],U[i])[0] for i in F);S=24*prod(f(qs[i],U[i])[1] for i in F)
            for r0 in primerange(low,top+1):
                r=int(r0);Q=tuple(qs[i] for i in axes)+(r,);L=tuple(U[i] for i in axes)+(1,)
                sol,ct,_=family(H,S,E,Q,L);stats['terminal_primes']+=1;stats['fixed_target_boxes']+=ct[0]
                for ex,n,sg in sol:
                    full=list(U)
                    for i,v in zip(axes,ex[:-1]):full[i]=v
                    hits.add((tuple(full)+(ex[-1],),tuple(qs)+(r,),n,sg))
            trace.update(f'{U} {axes} {low} {top}\n'.encode());return
        t=1;L=list(U);B=list(U)
        while True:
            for i in axes:B[i]=U[i]+t
            _,_,v,w=ends(B,axes)
            if w-v<=24:break
            t*=2
        visit(tuple(B),axes)
        for i in axes:
            rem=tuple(j for j in axes if i!=j)
            for j in range(U[i],B[i]):
                L[i]=j;visit(tuple(L),rem)
            L[i]=B[i]
    visit(tuple(U),tuple(A))
    return hits,stats,trace.hexdigest()
def main():
    rows=json.loads((R/'outer15-three-rough-prefixes.json').read_text())['rows'];rec=[];st=Counter()
    for w,(qs,U,A,cap) in enumerate(rows):
        hits,x,dig=run(tuple(qs),tuple(U),tuple(A));st.update(x);rec.append([w,x,dig])
        if hits:
            full,pr,n,sg=min(hits);out=dict(N=n,sigma=sg,E=30,F=((3,1),(5,1))+tuple(zip(pr,full)),small_D=[i for i in range(1,31) if int(n)%i==0])
            (R/'ALERT-outer15-three-rough.json').write_text(json.dumps(out)+'\n');raise RuntimeError(str(out))
    (R/'outer15-three-rough-all-exponents.json').write_text(json.dumps(dict(rows=rec,stats=st),separators=(',',':'))+'\n')
    print(len(rows),st,flush=True)
if __name__=='__main__':main()
