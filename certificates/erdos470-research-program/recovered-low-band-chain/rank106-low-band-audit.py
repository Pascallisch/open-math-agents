from fractions import Fraction
from math import gcd
W0=140289176831443395
a=Fraction(5*(W0-393),4*W0-41265)
assert a<Fraction(1251,1000)
assert 3*(Fraction(251,1000)*W0+393)<W0-393
assert 2*W0-302>Fraction(1251,1000)*W0+92
units=[x for x in range(1000) if gcd(x,210)==1]
spans=[units[i+100]-units[i] for i in range(48)]
assert min(spans)==432
assert max(sum(gcd(x,210)==1 for x in range(k,k+393)) for k in range(210))==92
W=210*10000+105;s=W-210;g=92;L=s-183
q=next(x for x in range(W-392,W,2) if gcd(x,210)==1)
S=next(x for x in range(q+432,q+500,2) if gcd(x,210)==1)
for R in (next(x for x in range(S+2,S+100,2) if gcd(x,210)==1),next(x for x in range((125*W)//100-100,(125*W)//100,2) if gcd(x,210)==1)):
 d=S-q;delta=R-q
 assert q>L and d>=432 and 3*delta<=L and R<1.251*W
 j1=(q+g,R+s-g+W)
 i2=(q+R+g,q+R+s-g)
 middle=(S+R+g,S+R+s-g)
 shifted=(i2[0]+W,i2[1]+W)
 j3=(3*q+g,3*R+s-g+W)
 bands=[j1,i2,middle,shifted,j3]
 assert all(bands[i+1][0]<=bands[i][1]+1 for i in range(4))
 assert R-L<W
 print('synthetic:',W,q,S,R,'bridge joins; delta',delta)
print('wheel minimum span',min(spans),'max units/393',92,'R bound',a)
