#!/usr/bin/env python3
from math import gcd,isqrt,prod

def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def sigma(F):return prod(sum(p**j for j in range(e+1)) for p,e in F)
Hf=[(3,4),(11,1),(17,1)];H=prod(p**e for p,e in Hf);S=sigma(Hf);D=2*H-S
p,q=5,7;s=297
assert all(prime(r) for r in (3,5,7,11,17))
assert (H,S,D)==(15147,26136,4158) and S<2*H
assert gcd(H,p*q)==1 and p!=q and q==2*H//D
assert D%q==0 and D%(q*q)!=0
assert H==s*(q*q+q-p) and S==2*s*(q*q-p)
for name,F,cert,expected in [
 ('singleton',Hf+[(p,1)],(891,4455),(1350,-702,-198,-4158)),
 ('square',Hf+[(q,2)],(1377,3969),(-2322,-10800,-4554,-2970)),
]:
 N=prod(r**e for r,e in F); Sn=sigma(F);E=Sn-2*N
 assert E==5346 and D<E<S and len(set(cert))==len(cert) and sum(cert)==E
 assert all(N%d==0 and d<N for d in cert)
 dels=[]
 for r,e in F:
  red=[(z,a-(z==r)) for z,a in F];dels.append(sigma(red)-2*(N//r))
 assert tuple(dels)==expected
 print(name,'N',N,'sigma',Sn,'excess',E,'certificate',cert,'deletions',list(zip([r for r,e in F],dels)))
