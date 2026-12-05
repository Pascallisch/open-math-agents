"""Use the closed power inverse, independent of iterative excess crossing."""
from math import gcd,isqrt,prod
from sympy import factorint, kronecker_symbol
Z=21609; E=5
blocks=((23,4),(43,4),(67,4),(79,4),(83,2),(89,2),(101,2),(103,4),(107,4),(127,4),(131,2),(139,4))
prime=lambda p:p>1 and all(p%d for d in range(2,isqrt(p)+1))
assert all(prime(p) for p,a in blocks) and len({p for p,a in blocks})==len(blocks)
Sbase=(3**3-1)//2*((7**5-1)//6)
coeffs=tuple((p,p**a,(p**(a+1)-1)//(p-1)) for p,a in blocks)
fs=prod(u[2] for u in coeffs)*Sbase; fn=prod(u[1] for u in coeffs)*Z
assert fn*2>fs and gcd(fn,fs)==1 and {kronecker_symbol(-10,r) for r in factorint(fs)}=={1}
count=[0,0,0,0]; seen=[]
for i in range(1<<len(blocks)):
    data=[v for j,v in enumerate(coeffs) if i>>j&1]
    S=Sbase*prod(v[2] for v in data); T=Z*prod(v[1] for v in data); d=2*T-S
    assert d>0
    q=S//d+1
    if q<=7 or not prime(q) or gcd(q,T)!=1:continue
    count[0]+=1
    A=S+(q-1)*E; C=S-d*(q-1)
    if A%q:continue
    count[1]+=1
    if A%(q*q):continue
    count[2]+=1
    seen.append((i,q))
    if C<=0 or A%C:continue
    u=A//C; h=0
    while u%q==0:u//=q;h+=1
    if u==1 and h>=2 and h%2==0:count[3]+=1
assert count==[923,35,2,0] and seen==[(1146,11),(2191,17)]
print('Closed integer power inverse',count,'survivors before exact equality',seen)
