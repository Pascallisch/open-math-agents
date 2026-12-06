"""Independent literal small-core shell + recursive primality and divisor proof."""
from bisect import bisect_right
from fractions import Fraction
from functools import cache
from math import gcd,prod,isqrt
from pathlib import Path
import json
here=Path(__file__).resolve().parent
C=10**12
P=10**6
B=C*P*P
low=Fraction(2*(P-1)**3,P**3)
s=bytearray(b'\1')*(P+1)
s[:7]=b'\0\0\0\0\0\0\0'
for p in (2,3,5,*range(7,isqrt(P)+1)):
    if p>=7 and not s[p]: continue
    s[p*p::p]=b'\0'*((P-p*p)//p+1)
primes=[p for p in range(7,P) if s[p]]
assert len(primes)>16 and 7**16>C
# The whole list of small bases is exact. At most 15 distinct blocks fit.
@cache
def caps(i):
    m=1; u=1
    c=[(1,1)]
    for p in primes[i:i+16]:
        m*=p; u*=p-1
        c.append((m,u))
        if m>C:break
    return [x for x,_ in c],c

def ub(i,room):
    norms,c=caps(i)
    m,u=c[bisect_right(norms,room)-1]
    return Fraction(m,u)
nodes=0; leaves={}
def visit(n,sig,i):
    global nodes
    nodes+=1
    G=gcd(sig,n)
    if sig>=2*n or 3%G:return
    if sig*low.denominator>n*low.numerator:
        leaves[n]=sig
    room=C//n
    for j in range(i,len(primes)):
        p=primes[j]
        if p>room:break
        if Fraction(sig,n)*ub(j,room)<=low:break
        if sig%p==0:continue
        # Exact geometric sums evaluated from a power rather than incremented.
        w=p
        while w<=room:
            visit(n*w,sig*((p*w-1)//(p-1)),j+1)
            w*=p
q=9
while q<=C:
    visit(q,(3*q-1)//2,0)
    q*=3
assert leaves=={3605427441:7210844160,932827226877:1865652264960}
print('independent deficient unitary small-core traversal',nodes,'native states;',len(leaves),'cores')
certs=json.loads((here.parent/'threehundredthirtyfourth/nine-shell-1e24-factor-certs.json').read_text())
for c in certs:
    A,S,D=c['A'],c['S'],c['d']
    assert leaves.pop(A)==S and D==2*A-S
    assert A*P**2<=B<A*P**3
    @cache
    def prime(q):
        if q==2:return True
        ff,g=c['certificate'][str(q)]
        assert 1<g<q and prod(r**a for r,a in ff)==q-1
        assert len({r for r,_ in ff})==len(ff)
        assert pow(g,q-1,q)==1
        for r,a in ff:
            assert 2<=r<q and a>0 and prime(r)
            assert gcd(pow(g,(q-1)//r,q)-1,q)==1
        return True
    # Rebuild phi and sigma from recursively proven input factorizations.
    fac=c['core']
    assert prod(p**e for p,e in fac)==A and all(p<P and prime(p) for p,_ in fac)
    assert prod(sum(p**j for j in range(e+1)) for p,e in fac)==S
    R=2*A*S-6*D
    assert R==c['resultant'] and prod(p**e for p,e in c['factors'])==R
    assert isqrt(R)**2!=R
    divs={1}
    for p,e in c['factors']:
        assert prime(p)
        divs={d*p**j for d in divs for j in range(e+1)}
    seen=0
    for x in sorted(divs):
        if x*x>=R:break
        seen+=1
        y=R//x
        u,h=divmod(x+S,D)
        v,k=divmod(y+S,D)
        assert h or k or not (P<=u<v and u%2==v%2==1 and A*u*v<=B)
    assert seen==c['small_divisors']
    print(A, 'short divisors',seen,'exact ordered pairs',0)
assert not leaves
