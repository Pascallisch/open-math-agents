"""Exact rank bootstrap for the unrestricted director E12 precursor."""
from math import isqrt,prod
import sys
sys.set_int_max_str_digits(0)
limit=2411;s=bytearray(b'\x01')*(limit+1);s[0]=s[1]=0
for p in range(2,isqrt(limit)+1):
 if s[p]:s[p*p:limit+1:p]=b'\0'*((limit-p*p)//p+1)
P=[p for p in range(5,limit+1,2) if s[p] and p!=7 and pow(21,(p-1)//2,p)==1]
assert len(P)==176 and P[-1]==2411 and P[80]==1009
n80=prod(P[:80]);d80=prod(p-1 for p in P[:80]);n81=n80*P[80];d81=d80*(P[80]-1)
assert 205*n80<386*d80 and 205*n81>386*d81
p_exp=(len(str(n81))-1)//2
assert n81>=10**(2*p_exp)
n175=prod(P[:175]);d175=prod(p-1 for p in P[:175]);n176=n175*P[175];d176=d175*(P[175]-1)
assert 2*d175>n175 and (2*d175-n175)*10**p_exp>2*d175
assert n176>2*d176
new_exp=(len(str(n176))-1)//2
assert n176>=10**(2*new_exp)
print('split-prime crossing 386/205:',len(P[:81]),P[80])
print('first bootstrap p>10^',p_exp,sep='')
print('previous split product < 2-2/10^',p_exp,sep='')
print('split-prime crossing 2:',len(P),P[-1])
print('unrestricted precursor: omega(H)>=176, p>10^',new_exp,sep='')
