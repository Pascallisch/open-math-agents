"""Enumerate all product residues down to the pole 2h/g, using arbitrary-size integers."""
from argparse import ArgumentParser
from collections import Counter
from math import gcd,isqrt
A,B=16588800,16588957

def prime_interval(lo,hi):
    flags=bytearray([1])*(hi-lo+1)
    base=bytearray([1])*(isqrt(hi)+1)
    for t in range(2,len(base)):
        if not base[t]:continue
        if t*t<len(base):base[t*t::t]=bytes((len(base)-1-t*t)//t+1)
        start=max(t*t,-(-lo//t)*t)
        if start<=hi:flags[start-lo::t]=bytes((hi-start)//t+1)
    return (lo+i for i,flag in enumerate(flags) if flag)

def products(q,b,d,count):
    h=q+1
    assert d*h>b
    if gcd(b+d,4*b)!=1:return
    low=h*h
    high=h*(b*(h+1)-1)//(d*h-b)
    residue=-pow(b+d,-1,4*b)%(4*b)
    for u in range(low+(residue-low)%(4*b),high+1,4*b):
        count['products']+=1
        t,rem=divmod(d*u+1,b);assert not rem
        dsq=(t-1)**2-4*u
        if dsq<=0:continue
        z=isqrt(dsq)
        if z*z==dsq and (t-1-z)%2==0:
            r,s=(t-1-z)//2,(t-1+z)//2
            if h<=r<s and r%2 and s%2:
                assert d*r*s==b*(r+s+1)-1
                yield (r,s)

def main():
    ap=ArgumentParser(description=__doc__)
    ap.add_argument('p',type=int);ap.add_argument('lo',type=int);ap.add_argument('hi',type=int);a=ap.parse_args()
    assert __debug__ and list(products(3,62,23,Counter()))==[(5,7)]
    p=a.p;h=A*(p+1);g=B*p-h
    assert list(prime_interval(p,p))==[p] and gcd(B,p+1)==1 and a.lo<=a.hi and g*a.lo>2*h
    ct=Counter()
    for q in prime_interval(a.lo,a.hi):
        ct['primes']+=1
        if gcd(q+1,B)!=1:continue
        ct['eligible pairs']+=1
        b=h*(q+1);d=g*q-h
        assert d*(q+1)-b==(q+1)*(g*q-2*h)
        for rr in products(q,b,d,ct):raise RuntimeError(('ordered integer roots',p,q,rr))
    print('p',p,'q',a.lo,a.hi,dict(ct),'ordered odd completions',0)
if __name__=='__main__':main()
