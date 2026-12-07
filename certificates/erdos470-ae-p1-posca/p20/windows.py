# Leading-order J windows per pair: J is the even integer T(q-1)-k r.
import sympy as sp
T,u,v=sp.symbols('T u v',positive=True)
PAIRS=[(1,1),(1,2),(2,1),(2,2),(2,3),(3,1),(3,2)]
q=u*T; r=v*T
for a,b in PAIRS:
    U=q**a; V=r**b
    lo=(T-1)*(q*U+r*V-1)/(U*V)
    hq=(T-1)*(U+r*V-1)*q/(U*V)
    hr=(T-1)*(q*U+V-1)*r/(U*V)
    def lead(x):
        x=sp.simplify(x)
        for n in (2,1,0):
            c=sp.limit(x/T**n,T,sp.oo)
            if c!=0: return n,sp.simplify(c)
        return 'o(1)',0
    print((a,b),'J >',lead(lo),' J < [N/q]',lead(hq),' J < [N/r]',lead(hr))
