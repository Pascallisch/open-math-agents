from math import gcd,prod
from fractions import Fraction
from sympy import isprime,divisor_sigma
ps=(313,521,937,1249,2081,2393,3121,3329,3433,4057,4889,4993,6449)
assert all(isprime(p) and p>42 and p%104==1 for p in ps)
B=prod(ps);sb=prod(p+1 for p in ps)
assert gcd(B,624)==gcd(B,sb)==1
assert Fraction(sb,B)>Fraction(105,104)
E=624*sb-630*B
assert E==291054589604557329505932500813629220895930
Z=315;p=97;N=Z*p
assert int(divisor_sigma(N))-2*N==42 and 42<p and gcd(p,int(divisor_sigma(N)))==1
assert 1+5+15+21==42
assert [2*(N//q)-int(divisor_sigma(N//q)) for q in (3,5,7,97)]==[1554,2030,1086,6]
print('clean abundant tail:',len(ps),'bases; E=',E)
print('genuine low-excess control:',N,'E=42, primitive, 1+5+15+21')
