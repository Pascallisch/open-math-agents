"""Exact rational controls for the 3-adic nonintegrality, not terminals."""
from fractions import Fraction as Q
from itertools import combinations


def via_ray_coefficients(ps,F):
    middle=Q(sum(ps),3)
    g=tuple(p-middle for p in ps)
    s=next(z for p,z in zip(ps,g) if p%3==1)
    V=sum(z*z for z in g);U=sum(z**3 for z in g)
    a=V/(6*F)
    b=Q(5)*s/(3*F)-U/(6*V)
    c=Q(25,12)-Q(F,36)-Q(125,9*F)-5*s*s/(2*V)+5*U*s/(3*V**2)-F*U**2/(6*V**3)
    return 25*a+5*b+c


def via_prior_center(ps,F):
    g=tuple(Q(3*p-sum(ps),3) for p in ps)
    eta=tuple(int(p%3==2) for p in ps)
    v=Q(F-20,3)
    # P_2, P_1, P_0, Q_3, Q_2, H_4 directly from R213 sums.
    P2=sum(x*x for x in g)/6
    P1=(sum(2*v*x for x in g)-10*sum(e*x for e,x in zip(eta,g)))/6
    P0=(3*v*v-50*v+125)/6-Q(225,2)
    Q3=-sum(x**3 for x in g)/36
    L22=sum(x*x+x*y+y*y for x,y in combinations(g,2))+3*sum(e*x*x for e,x in zip(eta,g))
    Q2=(5*L22-3*v*sum(x*x for x in g))/36
    H4=sum(x**4 for x in g)/216
    n=5
    return ((P2*n*n+P1*n+P0)/F+Q3/P2*n+Q2/P2-Q3*P1/P2**2+
            F*H4/P2**2-F*Q3*Q3/P2**3)


count=0
for ps in combinations(range(5,84,2),3):
    if sorted(p%3 for p in ps)!=[1,2,2] or sum(ps)%9!=5:continue
    for F in (9,27,45,63,117,243,1008,10017):
        C=via_ray_coefficients(ps,F)
        assert C==via_prior_center(ps,F)
        t=9*F*C
        assert t.denominator%3 and t.numerator*pow(t.denominator,-1,9)%9==3
        assert C.denominator>1
        count+=1
print(count,'rational coefficient comparisons; residue 3 mod 9 in every case')
