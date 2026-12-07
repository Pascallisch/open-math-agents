"""Independent arithmetic replay of director's two-base all-height exclusion."""
import json
from math import gcd,prod
from pathlib import Path
j=json.loads(Path(__file__).with_name('singleton-product-parameters.json').read_text())
z=2**607-1;v=317**4*631*22171*z;t=157*105*v*178**2-1
w=prod(s for s,_ in j['compatible_small_squares']);g=v*(t*w)**2
B=104*sum(317**i for i in range(5))*632*22172*(z+1)*(t*t+t+1)*prod(s*s+s+1 for s,_ in j['compatible_small_squares'])
C=105*g;A=C-B
assert A>0 and gcd(C,B)==1
p0=B//A+1
if p0%2==0:p0+=1
assert p0==130111113651 and A*(p0-1)>B
qmax=B*p0//(A*(p0-1)-B)+1
assert qmax==54854150808665764997983 and qmax<10**23
# Obtain convergents and verify claimed approximation bounds exactly.
def convergent_over(limit):
 n,d=C,B; hm2,hm1=0,1; km2,km1=1,0
 while d:
  a,r=divmod(n,d); h=a*hm1+hm2; k=a*km1+km2
  hm2,hm1=hm1,h;km2,km1=km1,k;n,d=d,r
  if k>limit:
   assert abs(C*k-B*h)*k<B
   return h,k
 raise AssertionError('no convergent above requested limit')
h1,d1=convergent_over(2*10**46)
h2,d2=convergent_over(2*10**120)
assert d1==22360472752952385670341607910496555975462988767
assert d2==5420795801698358169904959612757118117950146583184755899185714534670358830549234353338356017186592802346068424938655097217
small_upper=16*10**46*d1
large_upper=8*10**120*d2
assert small_upper<10**94 and large_upper<10**242
R=(-157*pow(C,-1,B))%B
assert R>10**336 and len(str(R))==669
print('minimum odd base:',p0,'maximum base:',qmax)
print('first convergent numerator, denominator:',h1,d1)
print('second convergent numerator, denominator:',h2,d2)
print('smaller and larger prime-power upper-bound digits:',len(str(small_upper)),len(str(large_upper)))
print('least positive product residue digits:',len(str(R)))
print('Product bound < 10^336 < residue; no two-new-base completion at any positive exponents.')
