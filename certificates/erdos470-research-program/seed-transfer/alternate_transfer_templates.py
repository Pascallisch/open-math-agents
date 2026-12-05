"""All-height classification of two fresh-prime factor templates."""
from sympy import divisors,isprime
for B,shift,numerator in ((315,104,10920),(1155,384,147840)):
 valid=[]
 for t in divisors(numerator):
  t=int(t);p=shift+t
  if t%2==0 or not isprime(p):continue
  h=3*t;K=(B//3)+numerator//t;W=B*p
  assert W==h*K
  if K%12==1 and K>200 and K>2*h:valid.append((W,h,K,p))
 print('base',B,'all-height valid',valid)
 if B==315:assert valid==[(33705,9,3745,107)]
 else:assert valid==[(449295,15,29953,389),(483945,105,4609,419),(507045,165,3073,439),(532455,231,2305,461)]
