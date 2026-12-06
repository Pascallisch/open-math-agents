"""Exact arithmetic controls. Formal T values need not solve the divisor-sum equation."""
from math import gcd,isqrt

def jac(a,n):
    assert n>0 and n%2==1
    a%=n
    j=1
    while a:
        while not a%2:
            a//=2
            if n%8 in (3,5):
                j=-j
        if a%4==3 and n%4==3:
            j=-j
        a,n=n%a,a
    return j if n==1 else 0

def prime(x):
    return x>1 and all(x%d for d in range(2,isqrt(x)+1))

count=holes=0
for p in range(23,191,2):
    if not prime(p):
        continue
    for h in range(2,15,2):
        n=(p**h+1)//2
        assert n%12==1
        for s in (-1,0,1):
            for t in range(1,6):
                a=2*h*t+s
                Q=sum(p**i for i in range(a+1))
                assert Q%n=={-1:0,0:1,1:1+p}[s]%n
                for j in range(1,25):
                    if (2*j*Q)%3:
                        continue
                    T=p+(2*j*Q)//3
                    c,d={-1:(3,0),0:(3,2*j),1:(3+2*j,2*j)}[s]
                    g=gcd(c,d);c//=g;d//=g
                    b,L=c*p+d,c**h+d**h
                    assert gcd(b,n)==gcd(b,L)
                    if gcd(b,L)>1:
                        holes+=1;continue
                    assert jac(T,n)==jac(2,b)*jac(b,L)
                    count+=1
print('finite nonsingular character controls:',count,'singular controls skipped:',holes)

for l,h,r,td,v in ((29,2,17,25,22),(641,4,256,59,621)):
    assert prime(l) and l==5**h+2**h and r==(-2*pow(5,-1,l))%l
    m=l*l
    euler=lambda z: pow(z%l,(l-1)//2,l)
    assert sum(euler(5*p+2)==1 for p in range(l))==(l-1)//2
    def F(p,t):
        return (3*p+2*(pow(p,2*h*t+2,m)-1)*pow(p-1,-1,m))%m
    # All exponent residues, each with all candidate prime-base lifts.
    for t in range(l):
        F0=F(r,t)
        assert F0%l==0
        derivative=(5+4*h*t*r*pow(r-1,-1,l))%l
        assert F0==F(r,t+l)
        if derivative==0:
            assert t==td and F0//l==v
        whole=[u for u in range(l) if F(r+l*u,t)==0]
        direct=[u for u in range(l) if (F0//l+u*derivative)%l==0]
        assert whole==direct and len(whole)==int(t!=td)
    print('exact singular local lift',l,'zero derivative at t',td,'nonzero valuation residue',v)
