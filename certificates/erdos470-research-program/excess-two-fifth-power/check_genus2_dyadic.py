"""Dyadic-only descent for the scout's dominant fifth-power curve; no p-adic libraries."""
from fractions import Fraction
from itertools import product
from sympy import Matrix

f=(1,-1,1,1,1,1)
one=(1,0,0,0,0)
def mul(a,b):
    d=[0]*9
    for i,u in enumerate(a):
        for j,v in enumerate(b):d[i+j]+=u*v
    for k in range(8,4,-1):
        for j in range(5):d[k-5+j]-=d[k]*f[j]
    return tuple(d[:5])

def norm_matrix(a):
    return Matrix.hstack(*(Matrix(mul(a,tuple(int(i==j) for i in range(5)))) for j in range(5)))

G=[(-1,0,0,0,0),(0,1,0,0,0),(0,-1,-2,-1,-1),(0,1,1,0,0),(1,1,1,0,0)]
H=[(26,-2,0,0,0),(3,-2,0,0,0),(-3,-1,1,0,0)]
norms=[int(norm_matrix(z).det()) for z in G]
assert norms==[-1,-1,-1,2,4]
inv=[norm_matrix(z).inv() for z in G[-2:]]
squares={tuple(int(v)%8 for v in mul(w,w)) for w in product(range(8),repeat=5)}

def local_square(a):
    w=Matrix(a)
    for mat in inv:
        v=0
        while True:
            u=mat*w
            if any(t.q!=1 for t in u):break
            v+=1; w=u
        if v%2:return False
    return tuple(int(v)%8 for v in w) in squares

def products(gens):
    b=[one]
    for g in gens:b.extend([mul(old,g) for old in b])
    return b

def normmask(mask):
    n=1
    for i,norm in enumerate(norms):
        if mask>>i&1:n*=norm
    return n in (1,4)
def rat_square2(x):
    x=Fraction(x)
    a,b=x.as_integer_ratio()
    va=(a&-a).bit_length()-1;vb=(b&-b).bit_length()-1
    return (va-vb)%2==0 and ((a>>va)-(b>>vb))%8==0
for q in [13,Fraction(3,2)]:
    assert rat_square2(2*sum(c*q**i for i,c in enumerate(f)))
# y²=60w+80 for w²=w+3. After stripping 4, norm on the unramified quadratic units reduces to mod 8.
root=next((a,b) for a,b in product(range(8),repeat=2) if (a*a+3*b*b-20)%8==0 and (2*a*b+b*b-15)%8==0)
H8=products(H)
assert [j for j,h in enumerate(H8) if local_square(h)]==[0]
survived=[]
for i,g in enumerate(products(G)):
    if not normmask(i):continue
    match=[j for j,h in enumerate(H8) if local_square(mul(g,h))]
    print("norm-square mask",i,"dyadic image",match)
    if match:survived.append(i)
assert survived==[0,19]
print("residue squares mod 8 in O_K",len(squares),"quadratic-point root mod 8",root,"survivors",survived)
