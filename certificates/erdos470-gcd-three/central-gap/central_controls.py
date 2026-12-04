# Controls: the central gap IS reached once an exterior prime is allowed below E.
# For deficient G cores h (d not dividing 2h) and the single prime q = ceil(s/d) (when prime, coprime, d not dividing s),
# E(hq) = sigma(h)(q+1) - 2hq lies in (s,h). Lemma S then decides hq exactly (q < E, so q is in c_E).
import sys
from sympy import divisors, divisor_sigma as S, isprime
def G(n):
    ds=divisors(n)[:-1]; s=sum(ds); B=1
    for d in ds: B|=B<<d
    return s>=4 and (((1<<(s+1))-1)&~B)==((1<<2)|(1<<(s-2)))
def Y(n):
    B=1
    for d in divisors(n): B|=B<<d
    return B
MM=int(sys.argv[1]); hits=0
for m in range(1,MM+1,2):
    h=105*m; sg=int(S(h))
    if sg>=2*h or not G(h): continue
    s=sg-h; d=2*h-sg
    q=-(-s//d)
    if s%d==0 or not isprime(q) or h%q==0: continue
    N=h*q; E=int(S(N))-2*N
    assert s<E<h
    semi=bool((Y(N)>>E)&1); hits+=1
    print(h,"d",d,"d|2h",(2*h)%d==0,"q",q,"E",E,"in (s,h)",s<E<h,"q<E",q<E,"semiperfect",semi)
print("central-gap hits with one small exterior prime:",hits)
