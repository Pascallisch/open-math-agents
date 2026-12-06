"""Independently use SymPy integer resultants and compare quadratic modular norms."""
import sympy as sp
from random import Random
from math import gcd
X=sp.symbols('x')
rng=Random(293)

def val(n):
    return (n&-n).bit_length()-1

def polynomials(U,S,a):
    d=2*U-S
    G=d*X**(a+1)-2*U*X**a+2*X+S-2
    J=a*d*X**2+((a+1)*d*(S-2)//2-2*U*(a-1))*X-U*a*(S-2)
    return G,J

def compressed(U,S,a,b):
    d=2*U-S
    m=2**b
    inv=pow(a*d,-1,m)
    B=((a+1)*d*(S-2)//2-2*U*(a-1))*inv%m
    C=-U*a*(S-2)*inv%m
    def mul(P,Q):
        p0,p1=P;q0,q1=Q
        return ((p0*q0-C*p1*q1)%m,(p0*q1+p1*q0-B*p1*q1)%m)
    root=(0,1);R=(1,0);e=a
    while e:
        if e&1:R=mul(R,root)
        root=mul(root,root);e//=2
    new=mul((0,1),R)
    p=(d*new[0]-2*U*R[0]+S-2)%m
    q=(d*new[1]-2*U*R[1]+2)%m
    return (p*p-B*p*q+C*q*q)%m

def poly(x,a,U,S,m):
    p=pow(x,a,m);P=1
    for _ in range(a):P=(1+x*P)%m
    return (2*U*p-S*P+2)%m
src=[]
for q in (3,5,7,11,13,17,19):
    for e in (2,4,6,8):
        U=q**e; S=(q**(e+1)-1)//(q-1)
        src.append((U,S))
for i in range(64):
    q,r=rng.sample([3,5,7,11,13,17,19],2)
    U=(q*r)**2;S=(1+q+q*q)*(1+r+r*r)
    src.append((U,S))
n=lifts=post=0
for U,S in src:
    a=rng.choice((3,5,7,9,11,19,27,35))
    G,J=polynomials(U,S,a)
    R=int(sp.resultant(J,G,X))
    assert R
    r=val(abs(R));d=2*U-S
    for b in (r+1,r+4,r+7):
        m=2**b
        assert (compressed(U,S,a,b)*pow(a*d,a+1,m)-R)%m==0
    n+=1
    M=max(2*r+1,r+3)
    if M>14:continue
    cells=[1,3,5,7]
    for k in range(3,M+3):
        m=2**k
        cells=[x for x in cells if poly(x,a,U,S,m)==0]
        if k==M:
            classes={x%8 for x in cells}
            lifts+=len(classes)
        if k>M:assert {x%8 for x in cells}==classes
        cells.extend([x+m for x in cells[:]])
    post+=1
assert n==len(src) and lifts>5
print(f'{n} exact integer resultants versus compressed quadratic norms; {post} finite residue replays and {lifts} surviving cells checked at two further precisions')
