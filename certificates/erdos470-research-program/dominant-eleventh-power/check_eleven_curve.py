"""Independent arithmetic on the genus-five model, without algebra-system field arithmetic."""
from fractions import Fraction
from itertools import product
from math import gcd
from sympy import Poly, symbols, discriminant

x=symbols('x')
F=sum(x**i for i in range(12))-2*x
G=(2**11*F.subs(x,x/2)).expand()
assert discriminant(F,x)==-2**10*31*239*71699
assert Poly(F,x).is_irreducible
assert (G-(32*x-64)**2).rem(x**2-2*x+4)==0 if hasattr(G,'rem') else Poly(G-(32*x-64)**2,x).rem(Poly(x**2-2*x+4,x)).is_zero

def v2(a):
    if not a:return 1000
    a=abs(a);return (a&-a).bit_length()-1

for u in [Fraction(-29),Fraction(-29,2)]:
    z=2*(sum(u**i for i in range(12))-2*u)
    a=v2(z.numerator);b=v2(z.denominator)
    assert (a-b)%2==0
    assert (z.numerator//2**a)*pow(z.denominator//2**b,-1,8)%8==1
    print('dyadic rational',str(u),a-b,'unit=1 mod8')

for s,t,A,B,m in [(2,2,42198,57638,16),(-1,-3,9792,25628,32)]:
    # w^2 = t w + s. Compute an actual approximate square root in integral coordinates.
    z=next((a,b) for a,b in product(range(m),repeat=2)
           if (a*a+s*b*b-A)%m==0 and (2*a*b+t*b*b-B)%m==0)
    a,b=z
    if m==16:
        val=lambda u,v:min(2*v2(u),1+2*v2(v))
    else:val=lambda u,v:min(v2(u),v2(v))
    assert val(a*a+s*b*b-A,2*a*b+t*b*b-B) > 2*val(2*a,2*b)
    print('quadratic Hensel root',s,t,z,'residual valuation',val(a*a+s*b*b-A,2*a*b+t*b*b-B))

local_masks=[0b00010110,0b01110110] # recomputed below from the signed tables
raw=[([-1,-1,1,1,1,-1,-1,-1],[-1,1,1,1,1,1,-1,-1]),
     ([1,-1,1,1,1,-1,1,-1],[1,1,-1,-1,1,1,1,1]),
     ([1,-1,1,1,1,-1,1,-1],[1,-1,1,-1,1,-1,-1,-1]),
     ([1,1,1,1,-1,1,1,-1],[1,1,-1,-1,1,-1,-1,-1])]
local_masks=[sum(1<<i for i in range(8) if a[i]*b[i]==-1) for a,b in raw]
# Norms negativity has bits 0,1,2,6; odd norm-valuation at 2 has bit 6.
rows=[0b01000111,0b01000000]+local_masks
sol=[z for z in range(256) if all((z&r).bit_count()%2==0 for r in rows)]
assert sol==[0,51,149,166]
print('global/local nullspace',rows,sol)

# Compute exact curve cardinalities by a polynomial-basis finite-field implementation.
counts=[]
for k in range(1,6):
    mod=next(Poly(x**k+sum(c*x**j for j,c in enumerate(cs)),x,modulus=3)
             for cs in product(range(3),repeat=k)
             if Poly(x**k+sum(c*x**j for j,c in enumerate(cs)),x,modulus=3).is_irreducible)
    coeff=[int(mod.nth(j))%3 for j in range(k)]
    def times(v,w):
        z=[0]*(2*k-1)
        for i in range(k):
            for j in range(k):z[i+j]+=v[i]*w[j]
        for j in range(2*k-2,k-1,-1):
            for i in range(k):z[j-k+i]-=z[j]*coeff[i]
        return tuple(d%3 for d in z[:k])
    elts=list(product(range(3),repeat=k)); zero=(0,)*k
    squares={times(t,t) for t in elts}
    c=1
    pol=[int(Poly(G,x).nth(j))%3 for j in range(12)]
    for a in elts:
        z=zero
        for h in reversed(pol):
            z=times(z,a);z=((z[0]+h)%3,)+z[1:]
        c+=1 if z==zero else 2 if z in squares else 0
    counts.append(c)
traces=[3**j+1-counts[j-1] for j in range(1,6)]
frob=[1]
for j in range(1,6):
    num=-sum(frob[j-i]*traces[i-1] for i in range(1,j+1))
    assert num%j==0
    frob.append(num//j)
frob += [frob[10-j]*3**(j-5) for j in range(6,11)]
assert sum(frob)==242 and counts[0]==3
print('field counts',counts,'Frobenius',frob,'Jacobian order',sum(frob))

# Calculate formal log rows at P via modular power-series coefficients.
# At x0=-2 the local square root is 64. h=1/(2Y) satisfies 4G h^2=1.
P=-2
coeff=[int(Poly(G.subs(x,x+P),x).nth(j))%3 for j in range(5)]
h=[pow(128,-1,3)]
for i in range(1,5):
    known=sum(4*coeff[j]*h[l]*h[m] for j in range(i+1) for l in range(i)
              for m in range(i) if j+l+m==i)
    lin=8*coeff[0]*h[0]
    h.append((-known*pow(lin,-1,3))%3)
def multrunc(a,b):
    return [sum(a[i]*b[j] for i in range(len(a)) for j in range(len(b)) if i+j==k)%3 for k in range(5)]
hs=[h]
for j in range(4):hs.append(multrunc(hs[-1],[P,1]))
# P-log case s4=6 and s5=-6 mod9. Q−2P has s1=6,s2=12.
u=[(z[3]+z[4])%3 for z in hs];v=[(2*(z[0]+z[1]))%3 for z in hs]
assert u==[0,0,2,1,0] and v==[2,0,1,2,0]
assert u[-1]==v[-1]==0 and u[2]*v[0]%3
finite=[(i,j) for i,j in product(range(3),repeat=2) if (j*j-int(G.subs(x,i)))%3==0]
assert finite==[(1,1),(1,2)]
assert all(pow(i,4,3)!=0 for i,j in finite)
print('formal rows',u,v,'rational residue disks',finite,'and infinity')

# Independent Pade reconstruction with A eliminated before row operations.
# This is a 120 x 121 coefficient matrix over Z/9, unlike the full 247 jets.
def conv(a,b,modulus):
    z=[0]*(len(a)+len(b)-1)
    for i,v in enumerate(a):
        for j,w in enumerate(b):z[i+j]=(z[i+j]+v*w)%modulus
    return z

gt=[int(Poly(G.subs(x,x-2),x).nth(j))%9 for j in range(12)]
yy=[64%9]
for k in range(1,247):
    gk=gt[k] if k<len(gt) else 0
    yy.append((gk-sum(yy[j]*yy[k-j] for j in range(1,k)))*pow(128,-1,9)%9)
M=[[yy[k-j] for j in range(121)] for k in range(127,247)]
piv=[]
for j in range(121):
    r=len(piv)
    if r==120:break
    hit=next((i for i in range(r,120) if M[i][j]%3),None)
    if hit is None:continue
    M[r],M[hit]=M[hit],M[r]
    inverse=pow(M[r][j],-1,9)
    M[r]=[(v*inverse)%9 for v in M[r]]
    for i in range(120):
        if i!=r and M[i][j]:
            h=M[i][j]
            M[i]=[(u-h*v)%9 for u,v in zip(M[i],M[r])]
    piv.append(j)
assert len(piv)==120
free=next(i for i in range(121) if i not in piv)
b=[0]*121
b[free]=1
for i,j in enumerate(piv):b[j]=(-M[i][free])%9
a=[(-v)%9 for v in conv(b,yy,9)[:127]]
an=conv(a,a,9);bn=conv(conv(b,b,9),gt,9)
f=[(v-(bn[j] if j<len(bn) else 0))%9 for j,v in enumerate(an)]
assert all(v==0 for v in f[:247])
u=[v*pow(f[-1],-1,9)%9 for v in f[247:]]
assert u==[6,6,0,0,0,1]
print('Pade free coefficient, unit pivot count, residual ascending',free,len(piv),u)
