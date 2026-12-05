from pathlib import Path
from math import gcd,prod
from functools import cache
import json

db=json.loads(Path(__file__).with_name('overlap-primality-certificate.json').read_text())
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
q=11433663794474879609268869706846077752331
expected=130728667765085702026238195400238140619073452243103058906527870002068323053685893
R=sum(r**j for j in range(6))
BR=B*R
def crt(rows):
    M=2*BR
    z=q0%M
    for p,w in rows:
        assert gcd(M,p)==1
        z+=M*((w-z)*pow(M,-1,p)%p)
        M*=p
    assert gcd(z,M)==1
    return z,M
base=[(5,1),(41,1),(89,35),(97,17)]
b,M=crt(base+[(r,3889),(1723,825)])
assert q==b+321*M
hr=64419202918957191083
assert hr%r==3889
assert (BR*1723*(hr**2+hr+1)+1)%r**5==0
b5,M5=crt(base+[(r**5,hr),(1723,825)])
assert b5==53025418554281921224641005309460808711671852243863051
assert M5==286221738419976187028285670958894750695351250854827520
assert prime(q) and prime(r) and prime(s)
L=q*q+q+1
assert L==expected and pow(2,L-1,L)==1
assert (L-1)%(2*q)==0 and (2*q)**2>L
assert all(gcd(pow(2,(L-1)//d,L)-1,L)==1 for d in (2,q))
fixed=[2,3,3,7,13,19,1579,51907,29909419]
assert all(prime(p) for p in fixed) and prod(fixed)==R and prime(1723)
S=1723*L
U=(s*q)**2
V=r**5*U
k,rem=divmod(A*U-r,R)
J,rem2=divmod(r-1+k*r**5,B)
assert rem==rem2==0 and k>0 and k%(2*B)==16000 and J%2==1
assert V%B==5513 and R*S%89==28 and R*S%97==82
assert gcd(V,R*S)==gcd(V,906465)==1
assert all(pow(A*r,(l-1)//2,l)==1 for l in [*fixed,1723,L] if l!=2)
D=gcd(J,S)
C=A*r
assert D==1723 and gcd(D,C)==1 and (J-S)%(2*C*D)==0
assert J!=S and BR*(J-S)==A*V-BR*S-1
assert (BR*S+1)%q !=0 and (J-S)%q!=0
assert B*S<=A*U
assert abs(J-S)*8064<569*S
assert S//D> (2*C*8064)//569
print('prime q',q,'prime Phi3(q)',L,'Lucas nodes',len(db))
print('verified output divisor D',D,'additional input/source congruence C=A*r',C)
print('floor sufficient unmatched cutoff', (2*C*8064)//569)
print('actual unmatched portion',S//D)
print('nonzero exact residual',BR*(J-S))
