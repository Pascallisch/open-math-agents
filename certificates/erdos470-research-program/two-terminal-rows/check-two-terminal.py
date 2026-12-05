"""Integer replay for the algebra and relative scales, not actual recovered seeds."""
from fractions import Fraction as Q
from math import gcd

boxes={(1,1),(1,2),(2,1),(2,2),(3,1),(2,3),(3,2)}

def total(p,a):
    return (p**(a+1)-1)//(p-1)

def abundant(l,p,q,a,b):
    return (l-1)*total(p,a)*total(q,b)>l*p**a*q**b

def truncate(a,b):
    if a==1: return a,min(b,2)
    if b==1: return min(a,3),b
    if a==2: return a,min(b,3)
    return 3,2

def replay_grid(M,S,F,sW,p,q,a,b):
    B=S-M-2*F+1
    assert 2*p<=B
    seen={(0,0)}
    for d in range(1,a+b):
        cells=sorted((p**i*q**(d-i),i,d-i) for i in range(a+1) if 0<=d-i<=b)
        assert len(cells)>=2
        u,i,j=cells[0];v,k,n=cells[1]
        assert (i-1,j) in seen and i>=1 and B>=2*u
        assert 2*v<=u*sW and 210*u<=v*sW and 210*v<=u*S
        B+=S*(u+v)
        seen.update({(i,j),(k,n)})
        if d==1:B+=M
        prev=v
        for x,i,j in cells[2:]:
            assert prev*S>=210*x and B>=210*x
            B+=S*x;seen.add((i,j));prev=x
    assert B+2*F-1==S*(total(p,a)*total(q,b)-p**a*q**b)
    E=S*total(p,a)*total(q,b)-2*M*p**a*q**b
    assert (B>=210*p**a*q**b)==(E>=2*F-1)

L=1+8064*10**11
M=105*L;S=2*M-210
F=10**7;sW=10**9
samples=0;grids=0
for t in (2,4,210,L//10-1,L//2-1):
    t+=t%2;p=L+t
    for target in [p+2,2*p+1,2_000*p+1,10**6*p+1,(L*p)//(2*t)+1]:
        q=target+1-target%2
        if q<=p or q>=Q(L*p,t):continue
        B=L*(p+q-1)-p*q
        if B<=0:continue
        assert B%4==0 and L%8064==1 and t%2==0
        assert (L-1)*Q(q,p**3)+(L-1)*Q(p,q**2)<Q(3,2)
        for a in range(1,8):
            for b in range(1,8):
                e=L*p**a-(L-1)*total(p,a)
                assert e==1+t*total(p,a-1)
                if abundant(L,p,q,a,b):
                    aa,bb=truncate(a,b);assert (aa,bb) in boxes
                    assert abundant(L,p,q,aa,bb)
                samples+=1
        if 2*q<=p*sW:
            for a,b in boxes:
                replay_grid(M,S,F,sW,p,q,a,b)
                grids+=1

assert grids and samples>=100
print(f"Exact abundance/truncation: {samples} synthetic exponent pairs.")
print(f"Exact lower-grid width, row disjointness and top overlap: {grids} synthetic boxes.")
# Actual, independent arithmetic control for sorted complete subset gaps.
W=43785
from sympy import divisors
sww=sum(divisors(W))-W
assert W-sww==210
for proper,deltacap in [(True,2),(False,210)]:
    ds=divisors(W)[:-1] if proper else divisors(W)
    sm=0
    for d in ds:
        assert d-sm<=deltacap
        sm+=d
print("Actual deficient control W=43785 (not the recovered seed) has expected gaps.")
