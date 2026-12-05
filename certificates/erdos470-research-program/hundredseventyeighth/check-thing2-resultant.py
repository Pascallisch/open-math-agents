"""Independent Sylvester-determinant checks of the optional signed inverse."""
from sympy import Matrix, Poly, symbols
x=symbols('x')
count=0
for a in range(4,29):
    for e in range(1,7):
        d=(a*a+e)%(a-1)+1
        s=a-d
        f=Poly(d*x**e-s*sum(x**j for j in range(e)),x).all_coeffs()
        g=[a]+[0]*(e-1)+[1]
        sx=Matrix([[0]*k+z+[0]*(e-k-1) for z in (f,g) for k in range(e)])
        num=a**(e+1)*(s+1)**e+d**e
        assert num%(a+1)==0
        assert abs(sx.det())==num//(a+1)
        count+=1
print(count,'independent integer Sylvester determinants agree with the signed resultant.')
