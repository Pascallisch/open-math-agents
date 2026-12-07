"""Independent arithmetic replay of director's unrestricted-rank complement bound."""
import json
from math import gcd,prod
from pathlib import Path
j=json.loads(Path(__file__).with_name('singleton-product-parameters.json').read_text())
z=2**607-1;v=317**4*631*22171*z;t=157*105*v*178**2-1
w=prod(s for s,_ in j['compatible_small_squares']);g=v*(t*w)**2
B=104*sum(317**i for i in range(5))*632*22172*(z+1)*(t*t+t+1)*prod(s*s+s+1 for s,_ in j['compatible_small_squares'])
C=105*g
assert 157<B<C<2*B and gcd(B,C)==1
# Continued-fraction separator: denominator v>2D and exact |C/B-u/v|<1/(2Dv).
def sep(D):
 n,d=C,B;u0,u=0,1;v0,v=1,0
 while d:
  a,r=divmod(n,d);n,d=d,r;u0,u=u,a*u+u0;v0,v=v,a*v+v0
  if v>2*D and 2*D*abs(C*v-B*u)<B:
   assert gcd(u,v)==1
   return u,v
 raise AssertionError('separator not found')
L=10**133
u1,v1=sep(L)
D=4*v1*L**2
u2,v2=sep(D)
assert 157*4*v1*L<B
Mbound=6*v2*L**2
R=(-157*pow(C,-1,B))%B
assert Mbound<R
assert len(str(v1))==134 and len(str(v2))==401
assert len(str(Mbound))==668 and len(str(R))==669
print('L:',L)
print('separator 1 numerator and denominator:',u1,v1)
print('separator 2 numerator and denominator:',u2,v2)
print('denominator limits digits:',len(str(L)),len(str(D)))
print('bound on M and required residue digits:',len(str(Mbound)),len(str(R)))
print('Exact determinant, 157(p-1)<B, and Mbound<R inequalities verified')
