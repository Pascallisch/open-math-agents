"""Exact rank bootstrap for the 3,5,7,11-free g=6 precursor subfamily."""
from math import isqrt,prod
import sys
sys.set_int_max_str_digits(0)
limit=209371;s=bytearray(b'\x01')*(limit+1);s[0]=s[1]=0
for p in range(2,isqrt(limit)+1):
 if s[p]:s[p*p:limit+1:p]=b'\0'*((limit-p*p)//p+1)
P=[p for p in range(13,limit+1,2) if s[p] and pow(21,(p-1)//2,p)==1]
assert len(P)==9354 and P[-1]==209371 and P[4387]==91397
n1=prod(P[:4387]);d1=prod(p-1 for p in P[:4387]);p1=P[4387]
assert 697*n1<1346*d1 and 697*n1*p1>1346*d1*(p1-1)
P4388=n1*p1;e1=(len(str(P4388))-1)//2
assert e1==9821 and P4388>=10**(2*e1)
n2=prod(P[:-1]);d2=prod(p-1 for p in P[:-1])
assert 2*d2>n2 and (2*d2-n2)*10**e1>2*d2
assert n2*P[-1]>2*d2*(P[-1]-1)
P9354=n2*P[-1];e2=(len(str(P9354))-1)//2
assert e2==22642 and P9354>=10**(2*e2)
print('first exact crossing: 4388 at 91397; p>10^9821')
print('second exact crossing: 9354 at 209371; p>10^22642')
