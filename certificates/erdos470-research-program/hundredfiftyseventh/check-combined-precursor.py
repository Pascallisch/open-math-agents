from pathlib import Path
from math import gcd,prod
from functools import cache
import json

db=json.loads(Path(__file__).with_name('combined-primality-certificate.json').read_text())
@cache
def prime(p):
    if p==2:return True
    assert p>=3 and p%2==1
    row=db[str(p)]
    f=row['factorization']
    a=row['witness']
    assert all(2<=d<p and e>=1 and prime(d) for d,e in f)
    assert len({d for d,e in f})==len(f) and prod(d**e for d,e in f)==p-1
    assert pow(a,p-1,p)==1 and all(gcd(pow(a,(p-1)//d,p)-1,p)==1 for d,e in f)
    return True

A,B,r,s=8633,8064,9473,41
q0=1437488828916334639166987
q=6852312104203842528931914338487836171
expected=46954181173418492072661805403624064043619020451176024393869738064223777413
R=sum(r**j for j in range(6))
M=2*B*R
z=q0%M
for p,w in [(5,1),(41,1),(89,35),(97,17),(r,1)]:
    assert gcd(M,p)==1
    z+=M*((w-z)*pow(M,-1,p)%p)
    M*=p
assert (z,M)==(3657373007310115109179072667911691,20628478106013651848863660439216640)
assert gcd(z,M)==1 and q==z+332*M
assert prime(q) and prime(r) and prime(s)
L=q*q+q+1
assert L==expected
# Pocklington with known prime factors 2 and q of L-1.
F=2*q
assert (L-1)%F==0 and F*F>L and pow(2,L-1,L)==1
assert all(gcd(pow(2,(L-1)//p,L)-1,L)==1 for p in (2,q))
fixed=[2,3,3,7,13,19,1579,51907,29909419]
assert all(prime(p) for p in fixed) and prod(fixed)==R and prime(1723)
Sp=1723*R*L
V=r**5*(s*q)**2
k,rem=divmod(A*(s*q)**2-r,R)
assert rem==0 and k>0 and k%(2*B)==16000
assert (r-1+k*r**5)%B==0 and ((r-1+k*r**5)//B)%2==1
assert V%B==5513 and Sp%89==28 and Sp%97==82
assert gcd(V,Sp)==gcd(V,906465)==1
out=[*fixed,1723,L]
assert all(pow(A*r,(p-1)//2,p)==1 for p in out if p!=2)
h=r**5*s*s
Y=B*R*1723
D=A*h-Y
assert D>0 and D*31**2-Y*32-1>0 and 2*D*31>Y
res=A*V-B*Sp-1
assert res==D*q*q-Y*(q+1)-1 and res>0
print('q',q,'L',L,'k',k)
print('k modulo 2B',k%(2*B),'V modulo B',V%B,'sigma modulo 89,97',Sp%89,Sp%97,'gcd',gcd(V,Sp))
print('every odd output splits; recursive Lucas nodes',len(db),'; L Pocklington base 2')
print('exact precursor residual',res)
