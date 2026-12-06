"""Check the reciprocal polynomial updates and the first two possible zero families."""
from sympy import symbols, expand, div, Poly, Rational

X,Y,t,e=symbols('X Y t e')
def F(i,Z):
    return Z**4+(3+e)*Z**3+4*Z**2+3*Z+1 if i%2 else Z**4-3*Z**3+4*Z**2-(3+e)*Z+1
for n in (2,3):
    Q,rem=div(expand(F(n,Y)-Y**4*F(n-1,X)),1+X*Y,Y)
    assert rem==0 and Q.subs(Y,0)==1
    _,rem=div(Q-1,Y,Y)
    assert rem==0
for m in (3,4):
    x,y=t,0
    for i in range(m-1,0,-1):
        N=Poly(expand(F(i,x)-1-x*y),t)
        D=Poly(expand(x*(1+x*y)),t)
        prev,r=N.div(D)
        assert r.is_zero
        x,y=prev.as_expr(),x
        if i==2:z=y
    P=x
    p=P-1
    # Recover x_2 directly from the initial product identity.
    z,r=Poly(expand(F(1,y)-1-P*y),t).div(Poly(expand(y*(1+P*y)),t))
    assert r.is_zero
    z=z.as_expr()
    q=P*(y*y+(3+e)*y+4-P*z)-p-y-(3+e)
    assert Poly(p,t).degree()==2*m-1 and Poly(q,t).degree()==2*m+1
    assert Poly(p,t).LC()==Poly(q,t).LC()==1
    if m==3:
        assert expand(p-(t**5-6*t**4+17*t**3-27*t*t+24*t-10+e*(-t*t+3*t-4)))==0
        assert all((i*i-3*i+4)%5 for i in range(5))
    print('Zero index',m,'monic degrees',Poly(p,t).degree(),Poly(q,t).degree())
print('Reciprocal update is polynomial; the first zero boundary fails the exact mod-five integrality test at δ=10,E=6.')
