"""Independent relative replay using the earlier certified local group shapes."""
from math import gcd, isqrt, prod
B=9*313*17047**4*2159636974787**2
S=1607873326905379712329945478310556484633947114
T=(-22,-20,-16,14)
A={3,313,17047,2159636974787}
D={2,13,157,95467,84453435623223761,48854911779665276071}
assert prod(D)==S

def safe(c,p):
    return all((c+t)%p for t in T) and all((c-r)%p for r in (7,-1))

def prime(p): return p>=2 and all(p%d for d in range(2,isqrt(p)+1))

for p,m in ((2,16),(3,3),(13,169)):
    assert (S-2*B+8)%m==0 and all((B+t)%p for t in T)
    assert ((B-7)//2)*((B+1)//2)%p
for p,k in ((79,5),(157,0),(313,0)):
    # Actual local group element (1,313)^k, no fullness assumption.
    y=1 if not k else pow(313,k,p)
    assert y and (S*y-2*B+8)%p==0 and safe(B,p)
for p in A-{3,313}:
    assert S%p and safe(0,p)
for p in D-{2,13,157}:
    assert B%p and safe(4,p)
    assert pow(4*pow(B,-1,p)%p,(p-1)//gcd(312,p-1),p)==1
small=0
for p in range(2,7*312+2):
    if not prime(p) or p in {2,3,13,79,157,313} or p in A|D: continue
    if (p-1)//gcd(312,p-1)>7: continue
    x={B*pow(s,312,p)%p for s in range(1,p)}
    assert any(c!=4 and safe(c,p) for c in x),p
    small+=1
print('Explicit group exceptions and singulars; actual input/output primes; small power subgroups:',small)
print('Every other ordinary residue group has more than seven available first coordinates')
