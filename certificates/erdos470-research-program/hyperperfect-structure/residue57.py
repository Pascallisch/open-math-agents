from math import prod
from pathlib import Path
line=Path(__file__).with_name('compulsory-support.txt').read_text().splitlines()[0].split()
P=[int(x) for x in line[3:]]
assert len(P)==31
H=prod(P)
M=(2**27)*prod(p+1 for p in P)
r=(-pow(3*H,-1,M))%M
T=r+M*((1-r)*pow(M,-1,3)%3)
assert T%3==1 and (3*H*T+1)%M==0
print('remaining 26-prime product residue',T)
print('modulus',3*M)
print('minimum digits in 3h from this restriction',len(str(3*H*T)))
