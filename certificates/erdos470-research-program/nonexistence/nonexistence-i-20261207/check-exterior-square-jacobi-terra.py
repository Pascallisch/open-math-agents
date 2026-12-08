"""Finite controls for the conditional square-exterior Jacobi argument."""
from math import gcd
T=547*1291
assert 385*T-384*(548*1292)==1
assert T%23==8 and (17*T-1)%23==20 and pow(20,11,23)==22
assert T%47==2 and (9*T-1)%47==17 and pow(17,23,47)==1
T=19201;K=385*T-1;b=23;z=271699
assert T%384==1 and K==7392384 and z*z%K==(-b)%K
assert gcd(z,K)==23 and gcd(z,6)==1
print('PASS: first-offset residue tests and nonunit modular control')
