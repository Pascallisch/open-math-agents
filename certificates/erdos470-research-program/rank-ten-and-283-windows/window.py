"""Use an exact integer denominator table and rational upper bounds on dyadic intervals."""
from math import isqrt
from pathlib import Path
from fractions import Fraction as F
import json
base=Path(__file__).resolve().parent
W=3396
classes=280
unit=10**15
def ceiling(x):
    return -((-x.numerator)//x.denominator)
def log_bounds(a,terms=18):
    z=(a-1)/(a+1)
    lower=sum((2*z**(2*i+1)/(2*i+1) for i in range(terms)), F(0))
    return lower,lower+2*z**(2*terms+1)/((2*terms+1)*(1-z*z))
log2=log_bounds(F(2))[1]
small=F(1245937,10**6)
budget=log_bounds(2/small)[0]
G=[tuple(map(int,l.split())) for l in (base/'denominators.txt').read_text().splitlines()]
X=10**7;start=X
S=0;best=0
rows=[]
for j in range(1,45):
    # The floating choice only selects a legal R. The subsequent bound uses rational arithmetic.
    _,r,g=min(((float(log2)/W+(1+r*r)/X)/g,r,g) for r,g in G if r<X)
    raw=classes*unit*unit/F(g)*(log2/W+F(1+r*r,X))
    S+=ceiling(raw)
    X*=2
    gap=budget-F(S,unit)-F(1,2*start)
    n=ceiling(gap/F(X+1,X**2))
    rows.append(dict(window=j,upper=str(X),radius=r,denominator_floor=g,cumulative_ceil=S,tail_bases=n))
    if n>best:
        best=n
        print('best',j,X,n,'gap',float(gap),'upper',S/unit)
(base/'windows.json').write_text(json.dumps(rows,indent=2)+'\n')
