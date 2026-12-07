"""Independent exact local arithmetic for the sparse-core 930 congruence."""
from math import gcd, isqrt, prod
from collections import defaultdict

def factors(n):
    out={}; p=2
    while p*p<=n:
        while n%p==0:
            out[p]=out.get(p,0)+1
            n//=p
        p=3 if p==2 else p+2
    if n>1: out[n]=out.get(n,0)+1
    return out

def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))

blocks=[(3,2),(5,1),(7,1),(317,4),(967,1),(991,1),(997,1),
        (1033,1),(1051,1),(1087,1),(1951,1),(68311,1),(173592403,1)]
V=prod(p**a for p,a in blocks)
S=prod((p**(a+1)-1)//(p-1) for p,a in blocks)
x=88494327859513
assert gcd(S,2*V)==6
M=S//6
fac={2:31,11:4,13:1,17:1,31:1,47:1,61:1,263:1,311:1,
     499:1,8539:1,2961121:1,43398101:1}
assert all(prime(p) for p in fac) and prod(p**a for p,a in fac.items())==M
assert gcd(x,M)==gcd(2*V//6,M)==1
A={E:(-(E//6)*pow(2*V//6,-1,M))%M for E in (630,942)}
assert all(gcd(v,M)==1 for v in A.values())
assert all(gcd(E,M)==2 for E in A)
assert x%8==1 and A[630]%8==5

def char(E,ell,q):
    assert prime(ell) and (ell-1)%q==0 and prime(q)
    w=(ell-1)//q
    return pow(x,w,ell),pow(A[E],w,ell)
assert char(942,11,2)==(1,10)
assert char(630,8539,3)==(1,2552)
assert char(942,499,3)==(1,359)
for E,ell,q,want in [(630,11,5,4),(630,31,5,0),
                     (942,11,5,1),(942,31,5,0),
                     (630,311,31,11),(630,2961121,31,29),
                     (942,311,31,8),(942,2961121,31,28)]:
    z,t=char(E,ell,q)
    assert z!=1 and [j for j in range(q) if pow(z,j,ell)==t]==[want]

incidence=defaultdict(list)
for p,e in fac.items():
    if p==2:continue
    mod=p**e; phi=(p-1)*p**(e-1)
    for q in factors(phi):incidence[q].append((mod,phi))
expected={11,23,83,131,199,1423,433981}
assert set(incidence)-{2,3,5,31}==expected
for q in expected:
    assert len(incidence[q])==1
    mod,phi=incidence[q][0]
    assert pow(x,phi//q,mod)!=1
assert [len(incidence[q]) for q in (2,3,5,31)]==[12,6,6,2]
index=2**13*3**5*5**5*31
assert index==192844800000 and index//240==803520000
print('PASS','M=',M,'odd-primary unique=',sorted(expected),
      'index=',index,'units_mod_930=',240)
