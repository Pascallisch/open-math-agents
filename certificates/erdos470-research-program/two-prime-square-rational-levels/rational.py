"""All p<q with a prescribed reduced denominator of 1+((pq)^2-1)/S."""
from fractions import Fraction as F
from math import gcd, isqrt
import sys

def solve(b):
    if b<2:
        raise ValueError("use a denominator greater than one")
    # At K=3 all integral H>=6 fall between consecutive squares.
    for h in (3,4,5):
        g=h**3-5*h*h+11*h-12
        discr9=g*g+4*(2*h*h-6*h+9)
        assert (isqrt(discr9)**2==discr9)==(h==4)
    cutoff=max(64,16*b+36)
    found=set()

    def record(p,q):
        s=(p+1)*q*q+(p*p+p+1)*(q+1)
        c=1+F((p*q)**2-1,s)
        assert p>=2 and p<q and c.denominator==b
        assert (c-1)*(p*p+p+1)*(q*q+q+1)==c*(p*q)**2-1
        found.add((p,q,c.numerator))

    small=0
    for p in range(2,cutoff):
        for a in range(b+1,b*(p+1)):
            if gcd(a,b)!=1:
                continue
            c=F(a,b)
            if c>=p+F(1,p+1):
                continue
            small+=1
            aa=b*p*p-(a-b)*(p+1)
            bb=(a-b)*(p*p+p+1)
            disc=bb*bb+4*aa*(bb+b)
            y=isqrt(disc)
            if y*y==disc and (bb+y)%(2*aa)==0:
                q=(bb+y)//(2*aa)
                if q>p:
                    record(p,q)
    profiles=0
    for j in range(2*b+1,4*b**4):
        h=F(j,b)
        modulus=j+b
        first=3*b**3 % modulus or modulus
        for k in range(first,4*b**4,modulus):
            if k==3*b**3:
                continue
            profiles+=1
            amp=F(k,b**3)
            ell=h*(h-2)*(h*h+2)/amp
            v=(ell+3*h)/(h+1)
            if v.denominator!=1:
                continue
            d=(v*v+h*(h-4))/ell
            if (d-1).denominator!=b:
                continue
            product=d*(v-3)-h+4
            if product.denominator!=1:
                continue
            vsum,prod=int(v),int(product)
            disc=vsum*vsum-4*prod
            if disc<=0:
                continue
            root=isqrt(disc)
            if root*root!=disc or (vsum-root)%2:
                continue
            p,q=(vsum-root)//2-1,(vsum+root)//2-1
            if cutoff<=p<q:
                record(p,q)
    print('denominator',b,'cutoff',cutoff,'small quadratics',small,
          'large rational parameter pairs',profiles,'solutions (p,q,a)',sorted(found))
    return sorted(found)

if __name__=='__main__':
    for b in map(int,sys.argv[1:]):
        solve(b)
