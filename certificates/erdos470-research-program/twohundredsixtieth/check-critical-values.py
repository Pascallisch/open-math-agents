"""Exact sign certificate for every nonpositive core-polynomial fiber."""
from sympy import Poly, gcd, resultant, symbols

t,z=symbols('t z')
A=Poly.from_list([125,1350,6235,16107,25270,24135,12955,3025],t)
R=Poly(resultant(A.as_expr()-z,A.diff().as_expr(),t),z)
expected=(514714375,-238144430634,38827735961475,-3233263574098250,
          148925546056991250,-3606862401173250000,35570028215232421875)
c,S=R.primitive()
assert c>0 and tuple(S.all_coeffs())==expected
assert all((-1)**j*a>0 for j,a in enumerate(expected))
assert S.eval(0)>0
print('Positive scalar',c,'times alternating primitive coefficients',expected)
print('No nonpositive real critical value, including zero.')
assert Poly(A.as_expr(),t,modulus=13).is_irreducible
assert gcd(A,A.diff()).degree()==0
print('Core polynomial is irreducible and squarefree.')
