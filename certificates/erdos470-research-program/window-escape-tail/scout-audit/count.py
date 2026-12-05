from fractions import Fraction as F
from sympy import primerange
H=906465; S=1693440; B=10**20
r=F(2*H-S,2*H+S)
base=sum((2*r**(2*j+1)/ (2*j+1) for j in range(10)),F(0))
tail=2*r**21/(21*(1-r*r))
assert base>0
lo_tar=base.numerator*B//base.denominator
hi_tar=((base+tail).numerator*B+(base+tail).denominator-1)//(base+tail).denominator
L=U=0;cnt=0;prev=None
for p in primerange(393397,977271):
 cnt+=1;den=2*p-1
 lo=(2*B)//den
 # remainder after 2/den bounded above by 2/[3 den(den²−1)]
 rem=(2*B +3*den*(den*den-1)-1)//(3*den*(den*den-1))
 hi=(2*B+den-1)//den+rem
 if cnt==43533:prev=(cnt-1,L,U,p)
 L+=lo;U+=hi
 if cnt==43533:
  assert U-hi<lo_tar and L>hi_tar
  print('previous count',cnt-1,'interval margin',lo_tar-(U-hi),'units 10^-20')
  print('crossing',cnt,'last prime',p,'interval margin',L-hi_tar,'units 10^-20')
  print('first prime',next(primerange(393397,977271)))
  break
assert cnt==43533 and p==977269
