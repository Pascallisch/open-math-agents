from sympy import primerange, factorint, kronecker_symbol
from fractions import Fraction
ok=[]
for p in primerange(11,100001):
    if p%3!=2 or (p*p+p+1)%7==0:
        continue
    if any(kronecker_symbol(-10,r)!=1 for r in factorint(p*p+p+1)):
        continue
    ok.append(p)
a=Fraction(1,1)
for p in ok:a*=Fraction(p,p-1)
assert len(ok)==881 and a<Fraction(1136,1000)<Fraction(43218,36413)
print('SymPy factorization: 881 complete admissible bases; exact saturated bound reproduced')
