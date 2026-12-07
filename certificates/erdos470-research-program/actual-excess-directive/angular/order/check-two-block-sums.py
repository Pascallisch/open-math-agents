"""Exhaust all positive-defect singleton pairs via a direct zone and a sum-congruence tail."""
from math import gcd, isqrt
H=334327308492315994556868331522501109405319923070673
S=337541994150894980134074313910589794092818781700096
p=345874484812139
for name,h,sigma in (('H',H,S), ('Hprime',H*p*p,S*(p*p+p+1))):
 a=104*sigma;b=105*h;d=b-a;r0=a//d+1
 for k in (-157,1,19):
  c=a*b+d*k
  y=r0+1
  assert gcd(d,b*(a+k))==1 and d>1 and a+k>0
  assert d*r0*r0-a*(r0+1)<0
  height = 6 if name=="H" else 5
  assert (d*y-b)*y**(height-1)>b*abs(a+k)+d*abs(k)*y
  # split smaller base into near range and a tail with a bounded sum.
  size=max(1,isqrt(c//d**3))
  hits=[]
  for r in range(r0,r0+size):
   s, rem=divmod(a*(r+1)+k,d*r-a)
   if rem==0 and s>=r:hits.append((r,s))
  lb=r0+size; x=d*lb-a
  ub=(2*a+x+c//x)//d
  residue=(-1-k*pow(a,-1,d))%d
  first=2*lb+(residue-2*lb)%d
  count=0
  if x*x<=c:
   for t in range(first,ub+1,d):
    count+=1
    prod,rem=divmod(a*(t+1)+k,d)
    assert rem==0
    disc=t*t-4*prod
    if disc<0:continue
    g=isqrt(disc)
    if g*g==disc and (t-g)%2==0 and (t-g)//2>=lb:hits.append(((t-g)//2,(t+g)//2))
  assert not hits
  print(name,k,size,count,hits)
