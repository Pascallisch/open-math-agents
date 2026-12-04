"""Order-83 osculation modulo 25 on the genus-three curve, and independent point counts."""
from itertools import product
from math import comb

mod=25
x0=-2
# Coefficients in ascending powers of z=X+2, with X the monic model variable.
curve=[2**(7-i)*(-1 if i==1 else 1) for i in range(8)]
g=[sum(curve[j]*comb(j,i)*x0**(j-i) for j in range(i,8))%mod for i in range(8)]
y=[16]
for n in range(1,83):
    y.append(((g[n] if n<len(g) else 0)-sum(y[i]*y[n-i] for i in range(1,n)))*pow(32,-1,mod)%mod)

# 83P+three residual points is the zero divisor of A(z)-B(z)Y,
# with pole at infinity of order 86. Degrees are bounded by 43 and 39.
matrix=[[y[k-j] for j in range(40)] for k in range(44,83)]
pivots=[]
for col in range(40):
    i=len(pivots)
    pos=next((j for j in range(i,39) if matrix[j][col]%5),None)
    if pos is None:
        continue
    matrix[i],matrix[pos]=matrix[pos],matrix[i]
    inv=pow(matrix[i][col],-1,mod)
    matrix[i]=[v*inv%mod for v in matrix[i]]
    for j in range(39):
        if j!=i:
            c=matrix[j][col]
            matrix[j]=[(a-c*b)%mod for a,b in zip(matrix[j],matrix[i])]
    pivots.append(col)
assert len(pivots)==39
free,=set(range(40))-set(pivots)
B=[0]*40
B[free]=1
for i,j in enumerate(pivots):
    B[j]=-matrix[i][free]%mod
def mult(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,ai in enumerate(a):
        for j,bj in enumerate(b):
            out[i+j]=(out[i+j]+ai*bj)%mod
    return out
BY=mult(B,y)
assert not any(BY[44:83])
A=BY[:44]
assert A[-1]%5
G=mult(mult(B,B),g)
norm=mult(A,A)
for j,v in enumerate(G):
    norm[j]=(norm[j]-v)%mod
assert not any(norm[:83])
factor=pow(norm[-1],-1,mod)
c=[v*factor%mod for v in norm[83:]]
s=[(-c[2])%mod,c[1],(-c[0])%mod]
assert s==[15,15,15]
# Local sums of integrals at 3P, using Newton's identities.
inv2y=[pow(2*y[0],-1,mod)]
for n in (1,2):
    inv2y.append(-inv2y[0]*sum(2*y[i]*inv2y[n-i] for i in range(1,n+1))%mod)
L=[]
basis=[1]
for j in range(3):
    h=mult(basis,inv2y)
    v=sum((-1)**i*h[i]*s[i] for i in range(3))%mod
    assert v%5==0
    L.append(v//5)
    basis=mult(basis,[x0,1])
assert L==[4,2,0]
print("unit pivots",len(pivots),"residual monic coefficients",c,"symmetric coordinates mod 25",s,"log(80D)/5 mod 5",L)

# N_d=#C(F_{5^d}) for d<=3. Moduli t, t²+2 and t³+t+1;
# the latter two have no roots mod 5 and are irreducible.
counts=[]
for f in ([0,1],[2,0,1],[1,1,0,1]):
    d=len(f)-1
    if d>1: assert all(sum(a*x**i for i,a in enumerate(f))%5 for x in range(5))
    elements=list(product(range(5),repeat=d))
    def mul(a,b):
        out=[0]*(2*d-1)
        for i in range(d):
            for j in range(d): out[i+j]+=a[i]*b[j]
        for k in range(2*d-2,d-1,-1):
            for j in range(d): out[k-d+j]-=f[j]*out[k]
        return tuple(v%5 for v in out[:d])
    squares={}
    for e in elements:
        val=mul(e,e)
        squares[val]=squares.get(val,0)+1
    total=1
    for e in elements:
        val=(0,)*d
        for a in reversed(curve):
            z=mul(val,e)
            val=((z[0]+a)%5,)+z[1:]
        total+=squares.get(val,0)
    counts.append(total)
N1,N2,N3=counts
# Zeta numerator up to degree 3 by Newton's identities, then symmetry.
S1,S2,S3=[5**i+1-n for i,n in enumerate(counts,1)]
a1=-S1
a2=-(S2+a1*S1)//2
a3=-(S3+a1*S2+a2*S1)//3
size=1+a1+a2+a3+5*a2+25*a1+125
assert N1==3 and size==80
print("curve point counts",counts,"Jacobian over F5",size)
