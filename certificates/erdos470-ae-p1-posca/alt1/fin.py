"""Final reduced form.  Solution (c>=1) <=>  al r^c - be sigma(r^{c-1}) = 6D,  al=D Ea, be = s D sigma(p^a).
Divide by D:   Ea r^c - s sigma(p^a) sigma(r^{c-1}) = 6.
Now sigma(p^a) = p^a + sigma(p^{a-1}) and Ea = D p^a - s sigma(p^{a-1}), so s sigma(p^{a-1}) = D p^a - Ea:
   s sigma(p^a) = s p^a + D p^a - Ea = 2A p^a - Ea.
=>  Ea r^c - (2A p^a - Ea) sigma(r^{c-1}) = 6
=>  Ea ( r^c + sigma(r^{c-1}) ) - 2A p^a sigma(r^{c-1}) = 6
=>  Ea * sigma(r^c) = 2A p^a sigma(r^{c-1}) + 6.
=>  Ea(p) * sigma(r^c) - 2A p^a sigma(r^{c-1}) = 6.
Check. Also symmetric version: E_c(r) sigma(p^a) - 2A r^c sigma(p^{a-1}) = 6."""
import sympy as sp
A,D,p,r=sp.symbols('A D p r', positive=True)
a,c=sp.symbols('a c', integer=True, positive=True)
s=2*A-D
Sa=(p**(a+1)-1)/(p-1); Sam1=(p**a-1)/(p-1)
Sc=(r**(c+1)-1)/(r-1); Scm1=(r**c-1)/(r-1)
Ea=D*p**a - s*Sam1; Ec=D*r**c - s*Scm1
orig = Ea*Ec - 6*D - 2*A*s*Sam1*Scm1     # = D*(deficiency(P)-6)
new = Ea*Sc - 2*A*p**a*Scm1 - 6
print('ratio new/orig:', sp.factor(sp.simplify(new/orig)))
new2 = Ec*Sa - 2*A*r**c*Sam1 - 6
print('ratio sym/orig:', sp.factor(sp.simplify(new2/orig)))
