"""Independent trial division and Euler-criterion replay of the control."""
from math import gcd, prod, isqrt
def factors(n):
    out=set()
    p=2
    while p*p<=n:
        while n%p==0:
            out.add(p)
            n//=p
        p+=1
    if n>1:out.add(n)
    return out
def pos(x,p):return pow(x%p,(p-1)//2,p)==1
assert factors(8191**2+1)=={2,41,101,8101}
assert all(not pos(210,p) for p in (101,8101))
q=10711
assert factors(q+1)=={2,13,103}
assert factors(q*q+1)=={2,57362761}
blocks=((q,3),(71,2),(509,2),(2957,2))
assert all(all(p%d for d in range(2,isqrt(p)+1)) for p,n in blocks)
V=prod(p**n for p,n in blocks)
S=prod((p**(n+1)-1)//(p-1) for p,n in blocks)
assert gcd(V,S)==1 and all(pos(-105*q,l) for l in factors(S) if l>2)
assert all(pow(q%l,(l-1)//2,l)==pow(2,(l-1)//2,l) for l in factors(q*q+1) if l>2)
E=13*S-15*V-7
assert E==-25015792250425954132708207200 and E%43680==0
print('Independent factorwise replay passes including l=13; exact residual',E)
