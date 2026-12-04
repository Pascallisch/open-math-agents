"""Independent integer replay using a resultant at small p and divisors of the other parameter at large p."""
from math import gcd, isqrt
import sys
from sympy import divisors

def audit(b):
    assert b>=2
    hits=set()
    def inspect(p,q):
        if p<2 or q<=p:
            return
        t=(p*q)**2
        s=(p*p+p+1)*(q*q+q+1)-t
        common=gcd(t-1,s)
        if s//common==b:
            hits.add((p,q,b+(t-1)//common))

    cutoff=max(64,16*b+36)
    for p in range(2,cutoff):
        a=p*p+p+1
        res=(p+1)**2*(p*p+1)*(p**4+1)
        for s in divisors(b*res):
            if s<=a:continue
            disc=a*a+4*(p+1)*(s-a)
            root=isqrt(disc)
            q,rem=divmod(root-a,2*(p+1))
            if root*root==disc and rem==0:
                inspect(p,q)

    for k in range(1,4*b**4):
        gap=abs(k-3*b**3)
        if gap==0:continue
        for d in divisors(gap):
            j=d-b
            if j<=2*b:continue
            v,rem=divmod(j*((j-2*b)*(j*j+2*b*b)+3*k),k*d)
            if rem:continue
            ad,rem=divmod(k+b*b*d*v+3*j*b*b,d*d)
            if rem or gcd(ad,b)!=1:continue
            product,rem=divmod(ad*(v-3)-j+4*b,b)
            discr=v*v-4*product
            if rem or discr<=0:continue
            root=isqrt(discr)
            if root*root==discr and (root+v)%2==0:
                p,q=(v-root)//2-1,(v+root)//2-1
                if p>=cutoff: inspect(p,q)
    print(b,sorted(hits))

for arg in sys.argv[1:]:
    audit(int(arg))
