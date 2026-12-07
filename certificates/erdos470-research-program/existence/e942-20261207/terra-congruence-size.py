"""Director's two-singleton congruence argument and its two-square extension."""
import json
from math import gcd,prod
from pathlib import Path
j=json.loads(Path(__file__).with_name('singleton-product-parameters.json').read_text())
z=2**607-1;v=317**4*631*22171*z;t=157*105*v*178**2-1
w=prod(s for s,_ in j['compatible_small_squares']);g=v*(t*w)**2
b=104*sum(317**i for i in range(5))*632*22172*(z+1)*(t*t+t+1)*prod(s*s+s+1 for s,_ in j['compatible_small_squares'])
a=105*g-b
assert a>0 and b>157 and gcd(a,b)==1
s0=b//a+1;smax=(2*b+a)//a
tmax=(b*s0+b-157)//(a*s0-b)
R=157*pow(b,-1,a)%a
single_res=(R-1)%a
assert (s0,smax,tmax)==(130111113650,260222227300,54854150808665764997982)
assert single_res>smax+tmax
print('Singletons: s0, smax, tmax:',s0,smax,tmax)
print('Singletons: residue digits and size-bound digits:',len(str(single_res)),len(str(smax+tmax)))
K=lambda p:a*p*p-b*(p+1)
p0=s0
while K(p0)<=0:p0+=1
assert p0==130111113651 and K(p0-1)<=0 and 2*a*(p0-1)>b
pmax=(2*b+4*a)//a
h0=b*(p0*p0+p0+1)
qmax=h0//K(p0)+1
assert (pmax,qmax)==(260222227303,54854150807299686014330)
Lmax=pmax*pmax*qmax+pmax*qmax*qmax+pmax*pmax+qmax*qmax+pmax*qmax+pmax+qmax+1
assert 0<Lmax<R
print('Squares: p0, pmax, qmax:',p0,pmax,qmax)
print('Squares: residue digits and L upper-bound digits:',len(str(R)),len(str(Lmax)))
print('No extensions beyond exactly two singletons or exactly two squares are excluded.')
