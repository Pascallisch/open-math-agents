"""Rational proposed center. Its nearest integer is certified only in the theorem's range."""
from fractions import Fraction as Q
from math import comb
from itertools import combinations
import argparse,json

def center(D,F,gaps,classes):
    R=len(gaps)
    assert R>=3 and len(classes)==R and D>0 and F>0
    assert all(a<b for a,b in zip(gaps,gaps[1:])) and gaps[0]==0
    assert all(e in (1,2,3) for e in classes)
    T=2*R
    z0=Q(sum(gaps),R)
    n1=classes.count(1)
    eta=[e>=2 for e in classes]
    S1=F-D*(n1+comb(R,2))
    X=[D*(k-z0)+Q(S1,R) for k in gaps]
    assert sum(X)==S1
    S={j:sum(x**j for x in X) for j in (2,3,4)}
    L1=(R-1)*S1+2*sum(x for x,flag in zip(X,eta) if flag)
    L2=sum(x*x+x*y+y*y for x,y in combinations(X,2))+3*sum(x*x for x,flag in zip(X,eta) if flag)
    M3=comb(R,3)+(R-1)*sum(eta)+classes.count(3)
    P=(S[2]-D*L1+D**2*M3)/T-Q(D**2*T**2,8)
    b=(D*L2-S[3])/(T*T*F)
    c=S[4]/(T**3*F)
    a=P/F
    if a<=0:raise ValueError('Nonpositive leading term, outside the large-height recovery branch.')
    v=a+b/a+c/a**2-b**2/a**3
    C=(2*v.numerator+v.denominator)//(2*v.denominator)
    p=(Q(2*R*R*C+F,D)-sum(gaps)-n1-comb(R,2))/R
    return dict(center=str(v), proposed_core=C,
                reconstructed_primes=[str(p+g) for g in gaps],
                scope='Candidate only. Use theorem threshold and check the original equations.')
if __name__=='__main__':
    arg=argparse.ArgumentParser(description=__doc__)
    arg.add_argument('D',type=int)
    arg.add_argument('F',type=int)
    arg.add_argument('gaps',help='Comma-separated increasing gaps, starting at 0')
    arg.add_argument('classes',help='Comma-separated exponent classes: use 3 for any exponent >=3')
    z=arg.parse_args()
    print(json.dumps(center(z.D,z.F,[int(x) for x in z.gaps.split(',')],[int(e) for e in z.classes.split(',')]),indent=2))
