"""Classify exponent boxes of the rank-two prefixes before an unrestricted third exterior prime at E30."""
from fractions import Fraction
from math import prod
from pathlib import Path
from collections import Counter
from sympy import primerange
import json,sys
from outer15_all_exponents import f,leastmax
R=Path(__file__).resolve().parent
def data(qs,U,axes):
    n=15*prod(f(p,e)[0] for p,e in zip(qs,U));s=24*prod(f(p,e)[1] for p,e in zip(qs,U));upper=Fraction(s,n)
    for j in axes:
        p=qs[j];w,t=f(p,U[j]);upper*=Fraction(p*w,(p-1)*t)
    return n,s,upper
def partitions(qs):
    found=[];st=Counter()
    def visit(U,axes):
        n,s,up=data(qs,U,axes);st['prefix_boxes']+=1
        if s>=2*n:st['abundant_or_perfect']+=1;return
        assert up!=2
        if up<2:
            rmax=(2*up.denominator-1)//(2*up.denominator-up.numerator)
            if rmax>qs[-1]:found.append((tuple(U),axes,rmax))
            return
        assert axes
        step=1;L=list(U);B=list(U)
        while True:
            for q in axes:B[q]=U[q]+step
            N=15*prod(f(p,e)[0] for p,e in zip(qs,B));S=24*prod(f(p,e)[1] for p,e in zip(qs,B))
            if S>=2*N:break
            step*=2
        for q in axes:
            nxt=tuple(i for i in axes if i!=q)
            for j in range(U[q],B[q]):
                L[q]=j;visit(tuple(L),nxt)
            L[q]=B[q]
    visit((1,)*len(qs),tuple(range(len(qs))))
    return found,st
def main():
    base=json.loads((R/'outer15-two-rough-all-exponents.json').read_text())['local_choices'];rows=[];stats=Counter()
    for T in base:
        I=leastmax(T)
        for p in primerange(31,2000):
            if I*Fraction(p,p-1)**3<=2:break
            J=I*Fraction(p,p-1)
            assert J<2
            for q in primerange(p+1,3000):
                if J*Fraction(q,q-1)**2<=2:break
                qs=tuple(sorted(T+[int(p),int(q)]));B,st=partitions(qs);stats.update(st)
                for U,A,cap in B:rows.append([qs,U,A,cap])
            else:raise RuntimeError('second cap')
        else:raise RuntimeError('first cap')
    out=dict(rows=rows,stats=stats);(R/'outer15-three-rough-prefixes.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
    print(len(rows),stats,'max',max(r[-1] for r in rows),'top',sorted([r[-1] for r in rows],reverse=True)[:8],'raw sums',sum(r[-1]-r[0][-1] for r in rows))
if __name__=='__main__':main()
