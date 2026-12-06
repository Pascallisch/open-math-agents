"""Exact small controls of the numerical margins in the three proofs."""
from fractions import Fraction as Q
from math import gcd,isqrt
def prime(n):return n>1 and all(n%d for d in range(2,isqrt(n)+1))
def coeffs(s,j):
 c=Q(1)
 yield c
 for i in range(1,j+1):
  c*=Q((i-1)*s+1,i*s)
  yield c
P=[n for n in range(3,100,2) if prime(n)]
num=[0,0,0]
for x in P:
 for q in P:
  X=x**q
  W=(X**q-1)//(X-1)
  Y=x**(q-1)
  assert Y**q<W<(Y+1)**q
  for s in [2]+P:
   if (q-1)%s==0:
    j=(q-1)//s
    cs=list(coeffs(s,j))
    T=sum(cs[i]*X**(j-i) for i in range(j+1))
    assert T.denominator==cs[-1].denominator<X-1
    assert (T-Q(1,X-1))**s<W<(T+Q(1,X-1))**s
    num[0]+=1
   if s<q and (q-1)%s and x**(s-1)>=s**s:
    j=(q-2)//s+1
    cs=list(coeffs(s,j-1))
    D=cs[-1].denominator
    F=sum(cs[i]*X**i for i in range(j))
    assert D**s*W < X**(j*s)
    assert (D*F).denominator==1 and 0<D*F<X**j
    assert F==1 if j==1 else F.denominator==D>1
    inv=pow(D,-1,X**j)
    assert pow((D*F).numerator*inv,s,X**j)==W%(X**j)
    num[1]+=1
  if x<q and (q-1)%x:
   u,r=divmod(q-1,x)
   assert 1<=r<=x-2
   t=(q-1-Q(1,x-1))*(u+1)
   assert t>=Q(q*(q-1)+1,x)
   M=-(-t.numerator//t.denominator)
   F=sum(c*X**i for i,c in enumerate(coeffs(x,u)))
   assert F.denominator==1 and 0<F**x<W<x**(x*M)
   assert pow(F.numerator,x,x**(M+1))==W%(x**(M+1))
   num[2]+=1
print('controls: archimedean, small-s principal unit, input-prime:',*num)
