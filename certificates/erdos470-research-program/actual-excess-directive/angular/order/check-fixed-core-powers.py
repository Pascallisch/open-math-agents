"""Verify the finite abelian group data and the two prime-block applications."""
from math import gcd, prod, isqrt
from fractions import Fraction

def prime(p):
    return p>=2 and all(p%i for i in range(2,isqrt(p)+1))

def factors(n):
    out = {}
    trial = 2
    while trial*trial <= n:
        while n%trial==0:
            n //= trial
            out[trial] = out.get(trial,0)+1
        trial += 1
    if n>1:
        out[n]=1
    return out

blocks = [(3,2),(5,1),(7,1),(317,4),(967,1),(991,1),(997,1),(1033,1),(1051,1),
          (1087,1),(1951,1),(68311,1),(173592403,1)]
V=prod(p**a for p,a in blocks)
S=prod((p**(a+1)-1)//(p-1) for p,a in blocks)
x=88494327859513
assert gcd(S,2*V)==6
M=S//6
components={2:31,11:4,13:1,17:1,31:1,47:1,61:1,263:1,311:1,499:1,8539:1,2961121:1,43398101:1}
assert all(prime(p) for p in components)
assert prod(p**a for p,a in components.items())==M and gcd(x,M)==1
cyclic={}
for p,a in components.items():
    if p==2:
        cyclic.setdefault(2,[]).extend([(2,2,False),(2,2**(a-2),False)])
        continue
    size=(p-1)*p**(a-1)
    for q in factors(size):
        cyclic.setdefault(q,[]).append((p,size,pow(x,size//q,p**a)!=1))
bad=(2,3,5,31)
print('Other primary factors:')
for q,entries in sorted(cyclic.items()):
    if q not in bad:
        assert len(entries)==1 and entries[0][2]
        print(q,entries[0][0])
dims={}
for q in bad:
    assert any(generates for p,size,generates in cyclic[q])
    dims[q]=len(cyclic[q])-1
assert dims=={2:13,3:5,5:5,31:1}
index=prod(q**k for q,k in dims.items())
assert index==192844800000
assert Fraction(prod(q-1 for q in bad),index)==Fraction(1,803520000)
for E in (630,942):
    A=(-E//6)*pow(2*V//6,-1,M)%M
    assert gcd(A,M)==1
    for q,moduli in [(2,(31 if E==630 else 11,)),(3,(8539,)),(5,(61,)),(31,(311,2961121))]:
        allowed=set(range(q))
        for p in moduli:
            chi=lambda z: pow(z,(p-1)//q,p)
            admitted={j for j in range(q) if pow(chi(x),j,p)==chi(A)}
            allowed &= admitted
            print(E,q,p,sorted(admitted))
        assert not allowed
print('quotient dimensions',dims,'unit-class count',index)
for p,d,targets in [(317,5,(2,3,5,31,199)),(631,2,(2,3,13))]:
    sigma=(p**d-1)//(p-1)
    for k in targets:
        witnesses=[]
        for ell in factors(sigma):
            if (ell-1)%k==0:
                residue=(-157*p)*pow(105,-1,ell)%ell
                if pow(residue,(ell-1)//k,ell)!=1:
                    witnesses.append(ell)
        assert witnesses
        print('full block',p,d,'excluded cofactor power',k,'witness moduli',witnesses)
