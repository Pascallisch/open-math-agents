"""Exact derivative and rational bisection controls using synthetic data only."""
from fractions import Fraction as Q
from itertools import product
from math import prod
import runpy
z=runpy.run_path(__file__.replace('check-inversion.py','recover-any-width.py'))
problem,state,recover,residual,bracket_round,rounded=[z[k] for k in ('problem','state','recover','residual','bracket_round','rounded')]
c=0
d=0
for R in range(3,7):
    for D in range(1,2*R):
        for classes in (tuple([1]*R), tuple([3]*R), tuple(1+(i%3) for i in range(R))):
            for gaps0 in (list(range(R)), [i*i for i in range(R)]):
                for F,scale in ((1,10**6),(10000,300000),(10**9,10**7)):
                    gaps=[scale*x for x in gaps0]
                    T,X,M,t0,tmin,K,cfloor=problem(D,F,gaps,classes)
                    assert M>=T*t0 and M*M>256*T*K
                    a=lambda t:residual(t,T,D,X,classes)
                    for t in [tmin,tmin+1,3*tmin,100*tmin,10000*tmin]:
                        v,L,J,G=state(t,T,D,X,classes)
                        dp=[-Q(T,D)*u*u for u in v]
                        # Direct differentiate each geometric polynomial and the full product.
                        dJ=sum(dp[i]*sum(j*v[i]**(j-1) for j in range(1,classes[i]+1))*prod(L[:i]+L[i+1:]) for i in range(R))
                        dG=-Q(D,2)*G**2/(t*t)
                        deriv=Q(T*T,D)*(2*t*(J-G)+t*t*(dJ-dG))
                        assert deriv<=-Q(T,4)*M*M/(T*t+M)**2<0
                        c+=1
                    C,why=bracket_round(a,tmin)
                    if C is not None:
                        assert a(max(Q(C)-Q(1,2),tmin))>=0
                        assert a(Q(C)+Q(1,2))<=0
                        d+=1
assert bracket_round(lambda t:Q(21,2)-t,Q(1))[0] is None
assert bracket_round(lambda t:Q(41,4)-t,Q(1))[0]==10
assert bracket_round(lambda t:Q(43,4)-t,Q(1))[0]==11
assert bracket_round(lambda t:Q(10)-t,Q(10))[0]==10
print('exact derivative controls',c,'bisections with an integer rounding cell',d)
print('wide synthetic example',recover(5,300000,[0,90000,150000],[1,2,2]))
