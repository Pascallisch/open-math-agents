"""Exact local control; does not claim a rigid four-block survivor."""
from math import gcd,isqrt
T=547*1291;sigT=548*1292
assert 385*T-384*sigT==1
P=1155*T;K=385*T-1;S=2*P-6
nu=(K&-K).bit_length()-1;k=K>>nu
assert (P,K,nu,k)==(815634435,271878144,11,132753)
b=8*k-1; Delta=6*(b-1)
assert (b,Delta)==(1062023,6372132) and b%24==23 and gcd(b,K)==1
z=40221557
assert all(z%d for d in range(2,isqrt(z)+1)) and gcd(z,P)==1
R=z*z
assert (R+K+b)%(2*K)==0
E=S*(R+z+1)-2*P*R;E0=2*P+Delta
assert E==55905533341944618 and E0==1637641002
assert E-E0==12*K*17135597 and E>0
assert 8*Delta<P
print('PASS: exact accepted core, square-unit congruence and distinct true excess')
