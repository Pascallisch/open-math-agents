"""Trial division, Pocklington, and exact arithmetic for the sixth-power controls."""
from math import gcd,isqrt,prod
L=sum(43**j for j in range(5))
def prime(p):return p>1 and all(p%d for d in range(2,isqrt(p)+1))
assert L==3500201 and prime(L) and gcd(12,L-1)==4
out=[]
for q,qs in ((134923,(89,379)),(189523,(47381,))):
    assert q%2184==1699 and (q%24,q%7,q%13)==(19,5,9)
    assert prime(q) and all(prime(r) for r in qs) and q+1==4*prod(qs)
    assert all(pow(105,(r-1)//2,r)==1 for r in qs)
    c=(-7*pow(15*q*43**4,-1,L))%L
    assert pow(c,(L-1)//2,L)==1
    out.append((q,c,pow(c,(L-1)//4,L)))
assert out==[(134923,820649,1),(189523,2993181,L-1)]
Z=120547934639675608922684101
factor={2:2,3:2,5:2,7:1,13:1,17:1,31:1,73:1,103:1,149:1,653:1,7351:1,519349:1}
assert prod(p**e for p,e in factor.items())==Z-1 and all(prime(p) for p in factor)
witness={}
for p in factor:
    witness[p]=next(a for a in range(2,200) if pow(a,Z-1,Z)==1 and gcd(pow(a,(Z-1)//p,Z)-1,Z)==1)
# Pocklington's theorem uses the wholly factored F=Z−1>sqrt(Z).
assert (Z-1)**2>Z
q=189523;H=43**2*149**6;N=q*H**2
S=(q+1)*sum(43**k for k in range(5))*sum(149**k for k in range(13))
assert S==4*47381*L*Z and gcd(N,S)==gcd(105,S)==1
assert (13*S-15*N-7)%16==0 and N%13==3
assert all(pow((-105*q)%p,(p-1)//2,p)==1 for p in (47381,L,Z))
assert 13*S-15*N-7==-124171014921416325379835661637117627440
print(out,'exact controls and large output prime verified by Pocklington',witness)
