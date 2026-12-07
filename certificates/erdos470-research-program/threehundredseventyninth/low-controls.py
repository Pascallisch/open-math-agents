"""Direct reconstruction of a from low excess, independent of the height and sign arguments."""
from collections import Counter
from itertools import product
from math import gcd, isqrt
from sympy import divisors, expand, symbols

def sieve(n):
    s=bytearray([1])*(n+1)
    s[:2]=bytes(2)
    for p in range(2,isqrt(n)+1):
        if s[p]:
            s[p*p::p]=bytes((n-p*p)//p+1)
    return [p for p in range(7,n+1) if s[p]]

limit=1200
extent=6
ps=sieve(limit)
blocks={p:[(p**u,(p**(u+1)-1)//(p-1)) for u in range(1,extent+1)] for p in ps}
used=Counter()
examples={}
for i,p in enumerate(ps):
    for q in ps[i+1:]:
        for u,(x,sx) in enumerate(blocks[p],1):
            for v,(y,sy) in enumerate(blocks[q],1):
                n=x*y
                z=sx*sy
                T=z-n
                for d in (2,3):
                    a=d*z//(2*T)+1
                    S=2*a-d
                    e=S*z-2*a*n
                    if not (a%2 and a-d>=4 and a-d+1<p and gcd(a,n)==1 and 0<e<q):
                        continue
                    used['low',d]+=1
                    if d==2 and (e%p==a-1 and e>=a-1+2*p):
                        assert (u,v) in ((1,1),(2,1),(2,2))
                        assert v!=2 or (p%4==1 and (2*q+1)**2%p==p-1)
                        used['gap',d,u,v]+=1
                        examples.setdefault((d,u,v),(a,p,q,e))
                    if d==3 and e in (a-1,a-2):
                        # The core sigma(A) is odd. At the odd target the outside cofactor must be a square.
                        if e==a-2 and n!=isqrt(n)**2:
                            continue
                        assert e==a-1 and a%12!=1 and a%3!=0
                        assert u<=3 and v<=3 and (u,v) not in ((1,3),(3,1),(3,3))
                        used['gap',d,u,v]+=1
                        examples.setdefault((d,u,v),(a,p,q,e))
assert examples[3,1,1]==(35,43,47,34)
assert used['gap',3,1,1] and used['gap',2,1,1]
print('primes bounded by',limit,'heights 1 through',extent)
for k,c in sorted(used.items()):
    print(k,c)
print('first formal fixtures by branch',dict(sorted(examples.items())))
# Integer identities used at u=v=2, d=3, e=a-2, K=3.
P,H,L,Z=symbols('P H L Z')
T=H*L+L**2+3*L+3
F=(3*H+3)*(2*T-1)-2*L*(3*(H**2+T)-2)
assert expand(4*F.subs({H:(P**2-Z)/4,L:P-1})) == expand(15*P**2+40*P+20-(24*P-9)*Z)
allowed=[int(n) for n in divisors(2375) if n%8==5]
assert allowed==[5,125]
print('8P-3 candidates',allowed)
# Low-target all-rank parity and mod-three conditions on exponent/base residue classes.
count=0
blocks=tuple(product((1,5,7,11),range(1,13)))
for n in (1,2,3):
    for state in product(blocks,repeat=n):
        a=1
        V=1
        sigma=1
        for p,f in state:
            V=V*pow(p,f,12)%12
            sigma=sigma*sum(pow(p,j,12) for j in range(f+1))%12
        for r in (1,2):
            if ((2*a-3)*sigma-2*a*V-a+r)%12:
                continue
            genuine_odd = r==2 and all(f%2==0 for _,f in state)
            odd=[(p,f) for p,f in state if f%2]
            genuine_even = r==1 and len(odd)==1 and all(p%4==1 and f%4==1 for p,f in odd)
            if not (genuine_odd or genuine_even):
                continue
            assert any(p%3==1 and f%6==4 for p,f in state) or (genuine_even and odd[0][0]%12==1 and odd[0][1]%12==9)
            count+=1
print('admissible modular fixtures checked',count)
