"""All exponent-pattern cutoffs, independent of prior ceilings at 241 or 251."""
from math import isqrt
from fractions import Fraction as F
from pathlib import Path
from collections import Counter
limit=32*10**21
T2=105*13**2
assert F(208,105)*F(524,523)**5 < 2-F(6,T2*101**5)
assert F(208*13**2-16,2*13**2+16)>99
def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))
P=[x for x in range(101,524,2) if prime(x)]
expect={(2,0):(499,538464754812291708),
        (2,1):(293,200681761557028902328),
        (2,2):(233,52254447523717306702417),
        (4,0):(523,114734407953374867581),
        (4,1):(313,44753044329108738587137),
        (6,0):(523,19417345217971107335488)}
def lower(a,r):
    T=105*13**a;S=208*13**a-16;D=2*T-S
    z=min((F(T*x**(r+1)*(4*S*(x+1))**4,(D*x-S)**4),x)
           for x in P if D*x>S)
    return z[1],int(z[0])
for a,r in ((*expect,(6,1),(8,0))):
    x,val=lower(a,r)
    if (a,r) in expect:assert expect[a,r]==(x,val)
    else:assert val>limit
    print('seed exponent',a,'repetitions',r,'minimizing first prime',x,'floor',val)
assert all(lower(a,0)[1]<limit for a in (2,4,6))
assert lower(2,1)[1]<limit<min(lower(2,2)[1],lower(4,1)[1],lower(6,1)[1],lower(8,0)[1])
assert 2*limit**2*(limit-2)**3>671*10**110
counts=Counter(); patterns=set()
for row in Path(__file__).with_name('check-height-uncapped.out').read_text().splitlines():
    r=row.split()
    a,j,n,p,te,h=map(int,r[1::2])
    patterns.add((a,j));counts.update(nodes=n,prime_steps=p,terminal=te,hits=h)
assert patterns=={(2,j) for j in range(-1,5)}|{(4,-1),(6,-1)} and counts['hits']==0
print('checked independent patterns:',len(patterns),dict(counts))
