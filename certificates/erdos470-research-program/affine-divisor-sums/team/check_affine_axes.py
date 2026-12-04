"""Compare the exact shape unions at integer heights with direct proper-divisor sums."""
from fractions import Fraction as F
from math import gcd
from itertools import product
from grid_language import divisors
from grid_sums import grid,subset


def shape(h,p):
    c0=min(h,p);ds=divisors(h);S=sum(ds);C=set();A=F(0);J=0
    for b in ds:
        d=F(b);j=0
        while d>=c0:
            if d!=h:C.add(d);J=max(J,j)
            d/=p;j+=1
        A+=d*p/(p-1)
    return sorted(C),A,F(S,p-1),J

def endpoints(h,p):
    C,A,B,J=shape(h,p);t=p**J;Y=1
    for c in C:Y|=Y<<int(t*c)
    b=F(h*t)-A*t;a=h*t
    left=bool(Y>>a&1)
    right=b.denominator==1 and b>=0 and bool(Y>>int(b)&1)
    l=max(0,1+b.numerator//b.denominator)
    inside=bool(l<a and (Y>>l)&((1<<(a-l))-1))
    return left,inside,right

def compare(h,p,first,last,F0):
    # Independent direct raw divisors, sorted by their integer values.
    ds=divisors(h);G={x for x in range(F0) if not grid(h,p,F0)>>x&1}
    C,A,B,J=shape(h,p);matches=[]
    for a in range(first,last+1):
        n=h*p**a;ds0=sorted(b*p**j for b in ds for j in range(a+1) if b*p**j!=n)
        if p**a*A<B or a<J:continue
        wc=p**a*A-B;assert wc.denominator==1;w=int(wc)
        low=next((i for i,d in enumerate(ds0) if d>=min(h,p)*p**a),len(ds0))
        assert w==sum(ds0[:low])
        prefix=subset(ds0[:low],w)
        if w<2*F0:continue
        template=(1<<(w+1))-1
        for g in G:template&=~((1<<g)|(1<<(w-g)))
        if prefix!=template:continue
        for c in C:
            v=c*p**a;assert v.denominator==1
            template|=template<<int(v)
        raw=subset(ds0,sum(ds0));assert raw==template
        matches.append(a)
    assert matches
    return matches

def main():
    for h,p,F0,first,last in [(35,3,3,4,8),(55,3,23,4,8),(65,3,12,4,8),(87,5,447,4,7),(174,23,46,2,3),(15,2,0,3,7),(6,7,0,2,5)]:
        print('all exact proper sums matched',h,p,'heights',compare(h,p,first,last,F0),'endpoint profile',endpoints(h,p))
    found={}
    for h in range(2,301):
        for p in (2,3,5,7,11,13,17,19,23,29,31):
            if h%p==0:continue
            e=endpoints(h,p)
            if e not in found:found[e]=(h,p)
    print('endpoint profiles (left,interior,right), illustrative unconditional geometry',found)
if __name__=='__main__':main()
