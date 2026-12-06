"""Alternate exact division replay, adapted from Team Nonexistence's audit."""
from sympy import symbols, div, Poly, Integer

X, Y = symbols('X Y')
extra_cells = {(1,1):(3,), (5,1):(13,), (5,3):(5,), (5,5):(3,13), (5,7):(5,)}

for e in (1,3,5,7):
    F = [Y**4 - 3*Y**3 + 4*Y**2 - (3+e)*Y + 1,
         Y**4 + (3+e)*Y**3 + 4*Y**2 + 3*Y + 1]
    terms = []
    for j in (0,1):
        Q, R = div(F[1-j] - Y**4*F[j].subs(Y,X), 1+X*Y, X,Y)
        assert R == 0
        U, R = div(Q-1,Y,X,Y)
        assert R == 0
        terms.append([(i,k,int(c)) for (i,k),c in Poly(U,X,Y).terms()])
    excluded = {d:set() for d in (1,3,5,7)}
    for m in range(3,51):
        Hvals = set()
        for t in range(8):
            init,R = div(F[(m-1)%2]-1,Y,Y)
            assert R == 0
            init = (Integer(0),t,int(init.subs(Y,t))%8)
            a,b,c = init
            for step in range(48):
                if step == m-2:
                    P,y,z = c,b,a
                    p = P-1
                    q = P*(y*y+(3+e)*y+4-P*z)-p-y-(3+e)
                    if (p%2,y%2,z%2,q%2) == (1,0,1,1):
                        Hvals.add((p-y)%8)
                j = (m-1-step)%2
                a,b,c = b,c,(c**3*(1+a*b)+sum(v*b**i*c**k for i,k,v in terms[j]))%8
            assert (a,b,c) == init
        for d, hits in excluded.items():
            if not any((d*h)%8 != 7 or d%4 != 1 for h in Hvals):
                hits.add(m%48)
    for d,hits in excluded.items():
        assert hits == {m for m in range(48) if m%4 == 2 or m%16 in extra_cells.get((d,e),())}
    print('Independent exact quotient replay: e mod 8 =',e)
