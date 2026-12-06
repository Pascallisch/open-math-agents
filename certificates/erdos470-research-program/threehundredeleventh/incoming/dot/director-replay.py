"""Independent replay of Dot's R310 arithmetic controls."""
from math import gcd, isqrt
def sigma(n):
    r=isqrt(n)
    ds=[k for k in range(1,r+1) if n%k==0]
    return sum(k+n//k for k in ds)-(r if r*r==n else 0)

counts=[0]*5
for M in range(11,122,2):
    for d in range(2,M,4):
        g=gcd(2*M,d); K=2*d*(M-d)
        for p in (5,7,11,13,17,19,23,29,31,37):
            if gcd(M,p)!=1:continue
            A=M*p*p
            d1=2*A-(2*M-d)*(1+p+p*p)
            h=d*p-2*M
            assert d1==d+h*(p+1)
            for q in (11,17,23,29,31,37,41,47,53,59,61):
                if q<=p or gcd(M,q)!=1:continue
                k=d1*q-2*A
                w=d*p*p-h*q-(d+h)*(p-1)
                assert (p+1)*w==d*q+d+h-k
                l=h*w-K
                assert (p+1)*l==h*h+3*d*h+3*d*d-d*w-h*k
                assert l%8==4 and l%(g*g)==0
                counts[0]+=1; counts[1]+=l>0; counts[2]+=l<0
                if g==6:
                    counts[3]+=1
                    assert l%72==36
                if 0<l<h:
                    counts[4]+=1
                    assert l==(-K)%h and w==K//h+1
                    assert q==(d*p*p-(d+h)*(p-1)-w)//h
assert counts==[70063,3238,66825,5839,1], counts
for H,M,g in ((315,35,2),(1155,231,6)):
    assert sigma(H)==2*H-6 and gcd(2*M,sigma(M))==g
    assert sigma(M)%4==0
print(counts, "total, positive, negative, gcd six, least positive remainder; both actual deficit-six controls passed")
