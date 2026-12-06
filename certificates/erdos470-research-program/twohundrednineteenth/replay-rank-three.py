"""Exact controls across all rank-three masks. No actual terminals asserted."""
from fractions import Fraction as q
from itertools import combinations,product
from random import Random


def at_shape(D,ps,es,F):
    total=sum(ps); n1=es.count(1)
    eta=tuple(e>=2 for e in es); M=1+2*sum(eta)+sum(e>=3 for e in es)
    z=tuple(q(p)-q(total,3) for p in ps); v=q(F-D*(n1+3),3)
    # Polynomial-part terms, built from the R213 moments at n=D.
    P2=sum(x*x for x in z)/6
    P1=-q(D,3)*sum(e*x for e,x in zip(eta,z))
    P0=(3*v*v-D*(6+2*sum(eta))*v+D*D*M)/6-q(9,2)*D*D
    Q3=-sum(x**3 for x in z)/36
    L22=sum(x*x+x*y+y*y for x,y in combinations(z,2))+3*sum(e*x*x for e,x in zip(eta,z))
    Q2=(D*L22-3*v*sum(x*x for x in z))/36
    H4=sum(x**4 for x in z)/216
    n=D
    value=(P2*n*n+P1*n+P0)/F+Q3*n/P2+Q2/P2-Q3*P1/P2**2+F*H4/P2**2-F*Q3**2/P2**3
    measured=9*F*value
    assert measured.denominator%3
    got=measured.numerator*pow(measured.denominator,-1,9)%9
    if total%3:
        expected=3*D*D*(n1+q(M,2)+q(n1*sum(e*p for e,p in zip(eta,ps)),total))
    else:
        assert n1 in (0,3)
        expected=q(3*D*D*M,2)
    assert got==expected.numerator*pow(expected.denominator,-1,9)%9
    return got


rng=Random(470219)
units=[p for p in range(5,500,2) if p%3]
counts=dict(unit_sum=0,zero_sum=0,unit_F=0,obstruction=0)
for D in (1,2,4,5,7,8):
    for es in product((1,2,3), repeat=3):
        for _ in range(50):
            ps=sorted(rng.sample(units,3)); P=sum(ps)
            if not P%3 and es.count(1) not in (0,3): continue
            F=(D*(P+es.count(1)+3))%9+9*rng.randrange(1,601)
            out=at_shape(D,ps,es,F)
            counts['unit_sum' if P%3 else 'zero_sum']+=1
            counts['unit_F']+=bool(F%3)
            counts['obstruction']+=bool(out)
print(counts)
