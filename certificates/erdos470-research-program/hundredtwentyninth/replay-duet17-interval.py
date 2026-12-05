"""Independent congruence-restricted exact interval replay of one Duet checkpoint claim."""
from math import gcd, isqrt

A,B,C,L=8633,8064,906465,10**8
r=pow(A,-1,B)
assert r%256==137 and r%9==5 and r%7==4
def sigma(n):
    s=1
    p=2
    while p*p<=n:
        if n%p==0:
            power=local=1
            while n%p==0:
                n//=p
                power*=p
                local+=power
            s*=local
        p=3 if p==2 else p+2
    return s*(1+n if n>1 else 1)
eligible=0
sol=[]
for v in range(r,L+1,B):
    if gcd(v,C)!=1:
        continue
    eligible+=1
    if A*v-B*sigma(v)==1:
        sol.append(v)
assert not sol
print("V residue modulo 8064:",r,"values checked coprime to seed:",eligible,"ceiling inclusive:",L,"hits:",sol)
print("last-block inversion at rank one V=p^a forces composite base:",B//(A-B)+1)
assert B//(A-B)+1==15

# Independent uncapped two-prime argument.
from fractions import Fraction as F
assert A-B*F(14,13)<0
assert F(A,B)-F(1,B*31*37)>F(31,30)**2
thresholds={17:3,19:3,23:2,29:2}
q_rows={}
for p,a0 in thresholds.items():
    lim=F(B*p,(A-B)*p-A)
    finite=[]
    for a in range(1,a0+1):
        v=p**a
        Y=B*((p*v-1)//(p-1))
        d=A*v-Y
        assert d>1
        finite.append(Y//d+1)
    assert finite[-1]-1<=lim<finite[-1]
    q_rows[p]=finite
assert q_rows=={17:[91,129,132],19:[59,70,71],23:[39,42],29:[29,30]}
Y,d=B*20,A*19-B*20
assert (Y%d,d-1)==(1954,2746) and (d-1)%(Y%d)
v=19**3
rho=42*v-31808
assert 0<rho<121*v+447<72*rho
assert 42<121<72*42  # inequality slopes in v
print("Unrestricted two-prime terminal q rows (last value then stable):",q_rows)
print("Both prime q residuals (p=19,q=59 or 71) fail the exact inverse.")
