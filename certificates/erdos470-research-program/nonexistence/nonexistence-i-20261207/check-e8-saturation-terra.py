from math import prod
from hashlib import sha256

limit=24851
prime=bytearray(b'\x01')*(limit+1)
prime[:2]=b'\x00\x00'
for n in range(2,int(limit**0.5)+1):
    if prime[n]:
        prime[n*n:limit+1:n]=b'\x00'*(((limit-n*n)//n)+1)
P=[p for p in range(2,limit+1) if prime[p] and p%5 in (1,4)]
assert len(P)==1370 and P[:4]==[11,19,29,31]
assert P[632]==10399 and P[1368]==24841 and P[1369]==24851
prefix=prod(P[:4]); assert prefix==187891
n4=prod(P[:4]); d4=prod(p-1 for p in P[:4])
assert n4*461<d4*882
n=prod(P[:1369]); d=prod(p-1 for p in P[:1369])
assert n*prefix < d*(2*prefix-2)
assert n*P[1369] > 2*d*(P[1369]-1)
assert 29 in P[:1369] and 41 in P[:1369]

def digest(x):
    return sha256(x.to_bytes((x.bit_length()+7)//8,'big')).hexdigest()
print('first 4',P[:4], 'product',prefix)
print('1369th,1370th',P[1368],P[1369])
print('1369-product numerator SHA256',digest(n))
print('1369-product denominator SHA256',digest(d))
print('exact strict 1369 bound and 1370 saturation crossing passed')

from math import gcd
full=prod(P)
seed19=sum(19**j for j in range(3))
seed41=sum(41**j for j in range(5))
assert seed19==3*127
assert seed41==5*579281 and 579281>limit
assert gcd(full,30*42*seed19*seed41)==1
print('both Euler seeds and 19²,41⁴ have no palette-input outputs')
