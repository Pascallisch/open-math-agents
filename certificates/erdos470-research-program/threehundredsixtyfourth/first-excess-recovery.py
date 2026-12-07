"""Certify exact integer exclusions for E=2A+k. Height label 5 means >=5."""
from itertools import product,combinations
from math import lcm
from sympy import Symbol,Poly,QQ
import sys
X=Symbol('A')
def P(x):return Poly(x,X,domain=QQ)
one=P(1);zero=P(0);A=P(X)
def multi(vs):
    r=one
    for x in vs:r*=x
    return r
def fracdiv(num,den):return num.div(den)[0]
def positive(p,c):
    return p.eval(c)>0 and min(p.shift(c).all_coeffs())>=0
def den_lcm(G):return lcm(*(int(c.q) for c in G.all_coeffs()))
C=int(sys.argv[1]) if len(sys.argv)>1 else 10**9
def run(offsets,half_excess):
    xs=[A+d for d in offsets]
    geom=[{i:sum((r**k for k in range(i+1)),zero) for i in range(1,6)} for r in xs]
    failures=[]; left=0;right=0
    ds=set()
    for heights in product(range(1,6),repeat=3):
        W=multi(r**j for r,j in zip(xs,heights))
        U=multi(g[j] for g,j in zip(geom,heights))
        upperN=multi((r if j==5 else g[j]) for r,g,j in zip(xs,geom,heights))
        upperD=multi((r-one if j==5 else r**j) for r,j in zip(xs,heights))
        Dlo=A*W-(A-3)*U
        Dhi=A*upperD-(A-3)*upperN
        TL=(A*W,Dlo)
        TU=(A*upperD,Dhi)
        try: assert positive(Dlo,C) and positive(Dhi,C), 'nonpositive deficit'
        except AssertionError as exc:
            failures.append((heights,str(exc)))
            continue
        G=fracdiv(*TL);d=den_lcm(G);ds.add(d)
        TNum,TDen=TL
        # For repeated terminal t: T0 - 1/T0 - (E/2)/(A*W) < t < T0.
        repL=(TNum*TNum-TDen*TDen-half_excess*TDen,TNum*TDen)
        repU=TU
        # For singleton terminal, t+1=(1-(E/2)/(A*Wactual))*T0.
        sLo=(TNum-half_excess,TDen)
        sHi=((TU[0] if 5 in heights else (TNum-half_excess)),(TU[1] if 5 in heights else TDen))
        for mode,L,H in (('repeat',repL,repU),('single',sLo,sHi)):
            n,m=L;x,y=H
            lo=n-m*G;hi=x-y*G
            # Strictly to one side of G, within 1/d.
            if positive(lo,C) and positive(y-d*hi,C):right+=1
            elif positive(-hi,C) and positive(m+d*lo,C):left+=1
            else: failures.append((heights,mode,lo.degree()-m.degree(),str(lo.LC()),hi.degree()-y.degree(),str(hi.LC()),d))
    print(offsets,'threshold',C,'left',left,'right',right,'lattice denominators',sorted(ds),'unsettled',len(failures),flush=True)
    for f in failures[:18]:print('UNSETTLED',f,flush=True)
    return len(failures)
if __name__=='__main__':
    high=int(sys.argv[2]) if len(sys.argv)>2 else 0
    total=0
    for k in range(0,high+1,6):
        triples=list(combinations((-2,2,4,8),3)) if k else [(-2,4,8),(2,4,8)]
        failures=sum(run(tuple(k+c for c in menu),A+QQ(k,2)) for menu in triples)
        print('offset',k,'unsettled total',failures,flush=True)
        total+=failures
    sys.exit(bool(total))

