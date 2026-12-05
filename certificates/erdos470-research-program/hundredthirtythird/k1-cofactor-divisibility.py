#!/usr/bin/env python3
from math import prod
from sympy import factorint, isprime
P=(71,509,2957); q=10711
H=prod(P); S=prod(p*p+p+1 for p in P); A=13*S-7
f=factorint(A)
assert H==106863023 and S==11609538818165881
assert f=={2:1,3:1,67:1,139:1,211:1,12800738087:1}
assert all(isprime(p) for p in f) and prod(p**e for p,e in f.items())==A
assert A%q==3540
print('H=',H,'S=',S,'A=',A,'factors=',f,'A mod q=',A%q)
