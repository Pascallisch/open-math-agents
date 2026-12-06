"""Exactly derive and check all three rational parameter lattices at the first surviving boundary."""
from sympy import Poly, Rational, symbols, cancel, resultant, factorint

t,v,u = symbols('t v u')
e = Rational(3,5)
def F(i,z):
    return z**4+(3+e)*z**3+4*z**2+3*z+1 if i%2 else z**4-3*z**3+4*z**2-(3+e)*z+1
x = {4:0,3:t}
for i in (3,2,1):
    x[i-1] = cancel((F(i,x[i])-1-x[i]*x[i+1])/(x[i]*(1+x[i]*x[i+1])))
    assert Poly(x[i-1],t).LC() == 1
P,y,z = (x[j] for j in (0,1,2))
p = P-1
q = P*(y*y+(3+e)*y+4-P*z)-p-y-(3+e)
H = 5*(p-y)
p,q,H=(Poly(w,t) for w in (p,q,H))
assert min(Poly(q.as_expr()-p.as_expr(),t).all_coeffs())>0
assert Poly((2*H.as_expr()-10)*(p.as_expr()**2+p.as_expr()+1)*(q.as_expr()+1)
            -2*H.as_expr()*p.as_expr()**2*q.as_expr()-6,t).is_zero

PD,pnum=p.clear_denoms()
QD,qnum=q.clear_denoms()
HD,hnum=H.clear_denoms()
assert (PD,QD,HD)==(125,625,25)
assert factorint(abs(int(resultant(pnum,hnum)))) == {3:2,5:41}
assert factorint(abs(int(resultant(qnum,hnum)))) == {2:3,5:51,26267:1}

def residue(poly,n,m):
    a,b=map(int,poly.eval(n).as_numer_denom())
    return a*pow(b,-1,m)%m

assert [i for i in range(5) if pnum.eval(i)%5==0]==[0]
assert [i for i in range(5) if p.eval(5*i).is_Integer]==[2]
# Leading p monomial is 5-adically unique when v_5(t)<-1.
for (k,),c in p.terms():
    assert (int(c.q) <= 5**(7-k) and 5**(7-k)%int(c.q)==0)
num = Poly((5**7*p.as_expr()).subs(t,u/5),u)
assert all(c.is_Integer for c in num.all_coeffs())
assert [i for i in range(1,5) if num.eval(i)%5==0]==[2]
N = Poly(num.as_expr().subs(u,2+5*v)/125,v)
assert all(c.is_Integer for c in N.all_coeffs())
assert [i for i in range(5) if N.eval(i)%5==0]==[1]
pole=[Poly(w.as_expr().subs(t,Rational(7,5)+5*v),v) for w in (p,q,H)]
assert all((c*5).is_Integer for w in pole for c in w.all_coeffs())
assert [i for i in range(5) if all(w.eval(i).is_Integer for w in pole)]==[0,4]

for start in (Rational(10),Rational(7,5),Rational(107,5)):
    line = [Poly(w.as_expr().subs(t,start+25*v),v) for w in (p,q,H)]
    assert all(c.is_Integer for w in line for c in w.all_coeffs())
    values=[tuple(residue(w,i,5) for w in line) for i in range(5)]
    assert set(values)=={(i,(-i)%5,3) for i in range(5)}
    print('Parameter lattice',start,'+25v; ordered p,q,H mod 5:',values)
assert [(residue(p,i,3),residue(q,i,3),residue(H,i,3)) for i in range(3)] == [(2,1,1),(0,2,0),(1,0,2)]
for i in (0,2,4):
    assert residue(p,i,2)==residue(q,i,2)==residue(H,i,2)==1
print('Exact mixed excess, positivity, freshness resultants, denominators and residue conditions verified.')
