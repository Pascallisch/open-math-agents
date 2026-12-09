import sympy as sp
A,D,p=sp.symbols('A D p', positive=True); a=sp.symbols('a', integer=True, positive=True)
s=2*A-D
be=s*D*(p**(a+1)-1)/(p-1)
al=D*(D*p**a - s*(p**a-1)/(p-1))
L=D*p-2*A
print(sp.simplify(sp.expand(L*be - p*s*al + 2*A*s*D)))
