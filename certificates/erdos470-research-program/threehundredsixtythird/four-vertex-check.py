"""Symbolic positivity certificates in a=105+x using exact integer coefficients."""
from math import prod
from sympy import Symbol,Poly,expand
x=Symbol('x');a=x+105
s=(-2,2,4,8)
def ratio_vertex(b,mode):
    primes=[4*a-b+j for j in s]
    n=[];d=[]
    for p,k in zip(primes,mode):
        if k==0:n.append(p);d.append(p-1)     # saturation
        elif k==1:n.append(p+1);d.append(p)
        else:n.append(p*p+p+1);d.append(p*p)
    return expand((a-1)*prod(n)-a*prod(d))
tests=[
 ('b3 saturated deficit',-ratio_vertex(3,(0,0,0,0))),
 ('b5 at most one repeated deficit',-ratio_vertex(5,(0,1,1,1))),
 ('b5 two largest squared surplus beyond 1000A',ratio_vertex(5,(1,1,2,2))-3000*a),
 ('b>=7 singleton surplus beyond 100A',ratio_vertex(7,(1,1,1,1))-300*a)]
for title,z in tests:
    coeff=Poly(z,x).all_coeffs()
    assert all(n>=0 for n in coeff) and coeff[-1]>0
    print(title,'coefficients descending',coeff)
