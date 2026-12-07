"""Exact split-prime saturation bound for the director's g=6 row."""
from math import isqrt,prod
import sys
sys.set_int_max_str_digits(0)
limit=91397
s=bytearray(b'\x01')*(limit+1);s[0]=s[1]=0
for p in range(2,isqrt(limit)+1):
 if s[p]:s[p*p:limit+1:p]=b'\0'*((limit-p*p)//p+1)
P=[p for p in range(13,limit+1,2) if s[p] and pow(21,(p-1)//2,p)==1]
assert len(P)==4388 and P[-1]==91397
numer=prod(P[:-1]);denom=prod(p-1 for p in P[:-1])
assert 697*numer<1346*denom
assert 697*numer*P[-1]>1346*denom*(P[-1]-1)
minimum=prod(P)
digits=len(str(minimum));power=(digits-1)//2
assert minimum>=10**(2*power)
print('eligible count and crossing prime:',len(P),P[-1])
print('exact rational comparison at previous/current index: below/above 1346/697')
print('product-of-bases digits:',digits)
print('M >= product implies p > 10^',power,sep='')
# Two explicit algebraic controls for the precursor identity.
for p in (29,281):
 H=p*p-5*p+1;required=2*(p*p-6*p+6)
 assert H>0 and required>0
 assert (p*p+p+1)*required-2*p*p*H==12
 print('identity control p,H,required sigma:',p,H,required)
