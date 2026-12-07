#!/usr/bin/env python3
N=70; P=5; q=2; r=7
divisors=[x for x in range(1,N) if N%x==0]
E=sum(divisors)-N
assert E==4
C={0}
for d in (1,5): C|={d+x for x in tuple(C)}
assert C=={0,1,5,6} and 0<=E<=8 and r>2
assert not any(x+r*y==E for x in C for y in C)
assert sum(d for d in divisors if d<=E)==3<E
print('PASS: exact 70 excess and failure of the relaxed row overlap')
