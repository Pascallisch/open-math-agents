"""Independent exact-arithmetic replays for the new local filters."""
from fractions import Fraction as q
from itertools import combinations
from random import Random


def reconstruction(D,ps,es,F):
    P=sum(ps); n1=es.count(1)
    eta=tuple(e>=2 for e in es); M=1+2*sum(eta)+sum(e>=3 for e in es)
    z=tuple(q(p)-q(P,3) for p in ps); v=q(F-D*(n1+3),3)
    p2=sum(x*x for x in z)/6
    p1=-q(D,3)*sum(e*x for e,x in zip(eta,z))
    p0=(3*v*v-D*(6+2*sum(eta))*v+D*D*M)/6-q(9,2)*D*D
    q3=-sum(x**3 for x in z)/36
    l22=sum(x*x+x*y+y*y for x,y in combinations(z,2))+3*sum(e*x*x for e,x in zip(eta,z))
    q2=(D*l22-3*v*sum(x*x for x in z))/36
    h4=sum(x**4 for x in z)/216
    v=(p2*D*D+p1*D+p0)/F+q3*D/p2+q2/p2-q3*p1/p2**2+F*h4/p2**2-F*q3**2/p2**3
    return 9*F*v


def mod(x,M):
    return x.numerator*pow(x.denominator,-1,M)%M


def strip(z,p):
    z=tuple(q(x) for x in z)
    while all(x.numerator%p==0 for x in z):z=tuple(x/p for x in z)
    return z


rng=Random(470220)
units=[p for p in range(11,750,2) if p%3]
ct=[0]*5
for _ in range(15360):
    D=rng.choice((1,2,4,5,7,8)); es=rng.choices((1,2,3,4), k=3); n1=es.count(1)
    ps=sorted(rng.sample(units,3)); P=sum(ps)
    if P%3 or n1 not in (1,2): continue
    F=(D*(P+n1+3))%9+9*rng.randrange(1,901)
    rho=P//3; z=tuple(p-rho for p in ps); w=strip(z,3)
    U=tuple(mod(x,3) for x in w); eta=tuple(e>=2 for e in es); M=1+2*sum(eta)+sum(e>=3 for e in es)
    if 0 in U:
        assert set(U)=={0,1,2} and rho%3==ps[0]%3
        bracket=n1*n1+n1*rho+q(M,2);ct[0]+=1
    else:
        shape=[mod((x-w[0])/3,3) for x in w]
        j=next(i for i,x in enumerate(shape) if shape.count(x)==1)
        bracket=q(M,2)+n1*(1-n1+eta[j]);ct[1]+=1
    assert mod(reconstruction(D,ps,es,F),9)==mod(3*D*D*bracket,9)
for _ in range(9000):
    ps=sorted(rng.sample(units,3)); P=sum(ps); z=tuple(q(p)-q(P,3) for p in ps); w=strip(z,2)
    es=rng.choices((1,2,3,4), k=3); n1=es.count(1); eta=tuple(e>=2 for e in es)
    eidx,=[i for i,x in enumerate(w) if mod(x,2)==0]
    odd=[i for i in range(3) if i!=eidx]; T_o=sum(eta[i] for i in odd)
    C=rng.randrange(1,max(2,P//22))*4+1
    while 4*(P+n1+3)-18*C<=0:C-=4
    if C<=0:continue
    F=4*(P+n1+3)-18*C; f=F//2
    got=mod(reconstruction(4,ps,es,F),8)
    if mod(w[eidx],4)==0:
        assert got%2==1; ct[2]+=1
    elif T_o!=1:
        assert got%4==0; ct[3]+=1
    else:
        assert (got==F%8)==(mod(w[odd[0]]-w[odd[1]],8)==0);ct[4]+=1
print('mod-nine mixed opposite/repeated:',ct[:2])
print('mod-eight even-zero, wrong count, exact residue test:',ct[2:])
