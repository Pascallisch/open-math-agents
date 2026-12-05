from math import gcd,isqrt,prod
def divisors(n):
    return sorted({u for d in range(1,isqrt(n)+1) if n%d==0 for u in (d,n//d)})
def sigma(n):return sum(divisors(n))
def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def sums(ds):
    s={0}
    for q in ds:s|={t+q for t in s}
    return s

for N,E,d,w,representation in (
  (43065,270,165,87,[165,87,3,15]),
  (7245,486,345,483,[483,3]),
):
    check=[q for q in divisors(N) if prime(q)]
    assert all(2*(N//q)>sigma(N//q) for q in check)
    assert sigma(N)-2*N==E and N%d==0 and gcd(N//d,d)>1 and sigma(N)%sigma(d)==0
    assert d<=E<2*d and N%d==0 and N%w==0
    g=gcd(d,sigma(d))
    m=d//g
    assert g==3 and E%g==0 and (E-d)//g not in sums(divisors(m)[:-1])
    assert len(representation)==len(set(representation)) and sum(representation)==E
    assert all(0<x<N and N%x==0 for x in representation)
    c=gcd(d,w)
    u,v=d//c,w//c
    assert gcd(u,v)==1 and (N//d)%v==0 and m%u==0
    assert (m//u)*v==w//g
    print('normalized control:',N,E,d,g,m,(E-d)//g,w,representation)
A,k=8633,14632
for ell,roots,signs in ((17,[4],[-1]),(257,[16,48],[-1,+1])):
    assert prime(ell) and (ell-1)&(ell-2)==0
    got=[r for r in range(1,ell) if (r-1+k*pow(r,5,ell))%ell==0]
    assert got==roots
    assert [1 if pow(A*r,(ell-1)//2,ell)==1 else -1 for r in roots]==signs
    print('supplier roots/signs:',ell,list(zip(roots,signs)))
p=next(x for x in range(1,2000,257) if x%2 and prime(x))
assert p==1543 and A*p**256>(2*k+1)*10**815
assert sum(pow(p,i,257**2) for i in range(257))%257**2==257
print('first supplier:',p,'exponent at least 256, and r>10^163 for a=5')
