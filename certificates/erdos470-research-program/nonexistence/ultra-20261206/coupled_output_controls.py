"""Exact controls for the global output valuations. No numerical asymptotic fit."""
from math import gcd, isqrt, prod
from sympy import factorint
from escaped_lattice_controls import sigma_power


def check(factors):
    A = prod(r**e for r, e in factors.items())
    sigmas = {r: sigma_power(r, e) for r, e in factors.items()}
    sigma = prod(sigmas.values())
    h = gcd(A,sigma)
    a, S, U = A//h, sigma//h, max(sigmas.values())
    high = [(r,e) for r,e in factors.items() if e>=4]
    M = prod(r**e for r,e in high)
    sigM = prod(sigmas[r] for r,e in high)
    Aminus = prod(r*r for r,e in factors.items() if e==2 and r%3==2)
    assert a*sigM % Aminus == 0
    out = factorint(sigma)
    W = prod(t**z for t,z in out.items() if t%15==1)
    def in_L(t):
        return not any(i%15==1 for i in factorint(t*t+t+1))
    Z = prod(t**z for t,z in out.items() if t%5==1 and not in_L(t))
    bad2 = [r for r,e in factors.items() if e==2 and not in_L(r)]
    bad4 = [r for r,e in high if e==4 and any(t%5==1 and not in_L(t) for t in factorint(sigmas[r]))]
    def val_part(n, choose):
        return prod(t**k for t,k in factorint(n).items() if choose(t))
    assert W % prod(val_part(sigmas[r],lambda t:t%15==1) for r in bad2)==0
    assert Z % prod(val_part(sigmas[r],lambda t:t%5==1 and not in_L(t)) for r in bad4)==0
    assert sum(e==2 and r%3==1 for r,e in factors.items())<=out.get(3,0)
    assert sum(e==4 and r%5==1 for r,e in factors.items())<=out.get(5,0)
    print("blocks, W, Z, exceptional square/quartic inputs:",factors,W,Z,bad2,bad4)


check({3:10,5:2,31:2,47:4})
check({5:2,11:4,17:6,31:2,47:4,61:4})
for t in [31,61,151]:
    assert sum((r*r+r+1)%t==0 for r in range(t))==2
for t in [11,31,41,61]:
    assert sum(sigma_power(r,4)%t==0 for r in range(2,t))==4
for a,p,q in [(35,43,47),(575,757,773),(3823,4987,5209)]:
    S=2*a-3
    assert S*(p+q)==3*p*q-a+2
    U=(2*a*p*q+a-2)//(a-1)
    assert p*q<2*(a-1)**2 and U<(2*a-1)**2
    assert isqrt(U)<=S+1
print("two independent root counts and three sharp singleton caps verified")
