"""All deficient odd inputs, finite lcm reduction at each deletion t through 51."""
from fractions import Fraction
from math import isqrt,lcm

def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))

margins=[]
for t in range(3,52,2):
    multiple=lcm(*range(1,t+1,2))
    profiles=[(1,1)]
    for p in range(3,t+1,2):
        if not prime(p):
            continue
        powers=[1]
        while powers[-1]*p<=t:
            powers.append(powers[-1]*p)
        minimum=1
        while t%(p*minimum)==0:
            minimum*=p
        options=[(pk,(pk*p-1)//(p-1)) for pk in powers if pk>=minimum]
        profiles=[(u*pk,s*sp) for u,s in profiles for pk,sp in options]
    weighted=[(d,multiple//d) for d in range(1,t+1,2)]
    best=0; winner=0; visited=0
    for u,sigma in profiles:
        assert not u%t and not multiple%u
        if sigma>=2*u: continue
        visited+=1
        value=multiple//t+sum(w for d,w in weighted if u%d==0)
        if value>best:
            best,winner=value,u
    delta=Fraction(2*multiple-best,multiple)
    assert delta>=Fraction(8,315)
    margins.append(delta)
    print(t,winner,delta,visited)
assert min(margins)==Fraction(8,315)
