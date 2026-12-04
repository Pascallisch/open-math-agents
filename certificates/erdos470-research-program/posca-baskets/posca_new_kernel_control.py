"""A positive small-divisor gap and a planted pair for Posca's alternative kernel K=315."""
from math import gcd,isqrt,prod
from pathlib import Path
import json,sympy as sp
root=Path(__file__).resolve().parent
def pair(P,C):
    m=prod(P);S=104*prod(p+1 for p in P);d=105*m-S
    assert d>0
    M=S*S+d*(S-C);assert M>0
    low=max(631,max(P)+1,S//d+1);upper=(S+isqrt(M))//d
    while upper>=low and (d*upper-S)**2>=M:upper-=1
    rows=[];count=0
    for p in sp.primerange(low,upper+1):
        count+=1;den=d*p-S;num=S*(p+1)-C
        if num%den:continue
        q=num//den
        if q<=p or not sp.isprime(q):continue
        assert S*(p+1)*(q+1)==105*m*p*q+C
        assert (d*p-S)*(d*q-S)==M
        rows.append([int(p),int(q)])
    return dict(prefix=P,C=C,m=m,S=S,d=d,low=low,high=upper,tested=count,pairs=rows)
def main():
    P=[631,641,643,647,653];Q=P+[659];cases=[(P,659,661),(Q,3547,1000003)]
    out=[]
    for h,p,q in cases:
        assert all(sp.isprime(x) for x in [*h,p,q])
        C=104*prod(i+1 for i in h+[p,q])-105*prod(h+[p,q])
        assert C>0 and 105*prod(h)*p>104*prod(i+1 for i in h)*(p+1)
        row=pair(h,C);assert [p,q] in row['pairs'];out.append(row)
    actual=pair(P,105)
    assert sum(int(d) for d in sp.divisors(315))==624<630
    assert prod(sp.Rational(p,p-1) for p in [*P,659])<sp.Rational(105,104)
    value=dict(K=315,E=630,B=104,A=105,min_support=7,controls=out,actual_first_prefix=actual)
    (root/'posca-new-kernel-control.json').write_text(json.dumps(value))
    print('controls',[(r['C'],r['pairs']) for r in out],'actual',actual,flush=True)
if __name__=='__main__':main()
