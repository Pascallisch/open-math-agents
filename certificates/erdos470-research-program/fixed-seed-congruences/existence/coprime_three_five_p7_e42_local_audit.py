"""Symbolic discriminant, small-field nonsingular witnesses, and 2-adic checks."""
import json,sympy as s
X,Y=s.symbols('X Y');f=lambda z:z*z+z+1;G=s.expand(4*f(X)*f(Y)-7*X*X*Y*Y-21);D=s.factor(s.discriminant(G,Y));Q=s.expand(D/4);assert Q==16*X**4+4*X**3-71*X**2+60*X+72
Delta=int(s.discriminant(Q,X));assert Delta==-2**8*3**4*7**5*2539 and s.isprime(2539)
F=lambda x,y:4*(x*x+x+1)*(y*y+y+1)-7*x*x*y*y-21
Dx=lambda x,y:4*(2*x+1)*(y*y+y+1)-14*x*y*y
Dy=lambda x,y:4*(x*x+x+1)*(2*y+1)-14*x*x*y
rows=[]
for p in list(s.primerange(3,41))+[2539]:
 found=None
 for x in range(1,p):
  if p==3 and x!=2:continue
  for y in range(1,p):
   if p==3 and y!=2:continue
   if p==7 and (x!=1 or y!=2):continue
   if F(x,y)%p==0 and (Dx(x,y)%p or Dy(x,y)%p):found={'prime':int(p),'x':x,'y':y,'dx':Dx(x,y)%p,'dy':Dy(x,y)%p};break
  if found:break
 assert found is not None
 rows.append(found)
assert (-47)%8==1 and (41-9)**2>4*41
print(json.dumps({'quartic_coefficients':[16,4,-71,60,72],'quartic_discriminant':Delta,'bad_primes':[2,3,7,2539],'odd_unit_hensel_witnesses':rows,'two_adic_square_residue':(-47)%8,'hasse_removed_points_upper_bound':10},indent=2))
