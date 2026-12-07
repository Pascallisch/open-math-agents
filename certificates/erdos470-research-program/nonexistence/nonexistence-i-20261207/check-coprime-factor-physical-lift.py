from fractions import Fraction as F
from math import gcd


def digit_set(m):
    values={0}
    for d in range(1,m+1):
        if m%d==0:
            values.update([a+d for a in values])
    return values


for m, intervals in [(1125, [(293,335),(348,555),(568,610)]),
                     (405, [(39,66),(84,102),(120,201)])]:
    digits=digit_set(m)
    for l,r in intervals:
        assert set(range(l,r+1))<=digits
    print('verified seeds',m,intervals)


def solve(B,h2,h3,t):
    g=gcd(B,gcd(h2,h3)); n=B//g
    h2,h3=h2//g,h3//g
    rhs=-t//g
    d=gcd(n,h2)
    a3=rhs*pow(h3,-1,d)%d if d>1 else 0
    a2=((rhs-a3*h3)//d)*pow(h2//d,-1,n//d)%(n//d) if n//d>1 else 0
    assert (h2*a2+h3*a3-rhs)%n==0
    return n,a2,a3


checked=0
for B in [7,11,13,17,19,23,29,31,37,41,43,47,49,77,91,101,103,131,7**3,7*11*13,101**2,101*103,101**2*103]:
    for hs in [(0,1),(1,0),(2,5),(7,0),(0,11),(7,11),(11,7),(101,103),(103,101),(101,0),(0,103)]:
        g=gcd(B,gcd(*hs))
        if g==B: continue
        for tower in [3,5]:
            base=1125 if tower==5 else 405
            tau=2 if tower==5 else 1
            q=1
            while base*q<1000*B:q*=tower
            M=base*q
            for c2,c3 in [(1,2),(2,2)]:
                if tower==5:
                    pts=(525,525,600) if c2==1 else (450,450,450)
                    ivals=[(296,335),(351,555),(571,610)]
                else:
                    pts=(125,90,95) if c2==1 else (165,60,60)
                    ivals=[(42,66),(87,102),(123,201)]
                gamma=1 if c2==1 else 2
                L=F(sum(pts),base)
                z=B//g
                n=2 if gamma*z==7 else round(gamma*z*(F(4,15)-(L-F(tau,gamma))/B))
                t=g*n
                high=round(F((t-tau)*M,gamma*B))
                assert 0<=high<=M//2
                # Split the high total in base 3 or 5 across the two equal rows.
                # The fifth digit 2 is 1+1, the ternary digit 2 is likewise 1+1.
                b1=b2=0
                k=0
                remainder=high
                while remainder:
                    remainder,digit=divmod(remainder,tower)
                    choices=[0,1] if tower==3 else [0,1,3,4]
                    i,j=next((i,j) for i in choices for j in choices if i+j==digit)
                    b1+=tower**k*i; b2+=tower**k*j
                    k+=1
                assert b1+b2==high
                n,x,y=solve(B,*hs,t)
                a2=x+n*round(F(pts[1]*q-x,n))
                a3=y+n*round(F(pts[2]*q-y,n))
                a1=t*M-gamma*B*high-c2*a2-c3*a3
                assert all(any(q*l<=a<=q*r for l,r in ivals)
                           for a in (a1,a2,a3))
                z=(B*b1+a1,B*b2+a2,a3) if gamma==1 else (a1,B*b1+a2,B*b2+a3)
                assert (z[0]+(c2+M*hs[0])*z[1]+(c3+M*hs[1])*z[2])%(M*B)==0
                assert F(208,1000)<=F(sum(z),M*B)<=F(314,1000)
                checked+=1
print('prime, composite, prime-power and nonunit coefficient reconstructions',checked)
