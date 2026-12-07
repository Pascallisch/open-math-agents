#!/usr/bin/env python3
"""Small exact countercontrols for the general divisor-row gap lemma."""
from itertools import combinations
P=15; q=17; S=sum(d for d in range(1,P+1) if P%d==0)
assert S==24 and S<2*P
D=[d for d in range(1,P+1) if P%d==0]
C={0}
for d in D:C|={x+d for x in tuple(C)}
assert max(x for x in C if x<15)==9 and 15 in C
assert 9*q+S==177 and 15*q==255
# An exterior r row enters when the size hypothesis is removed.
r=19; N=P*q*r; witness=[19,57,95,1,3,5]
assert all(N%d==0 and d<N for d in witness) and len(witness)==len(set(witness))
assert sum(witness)==180 and 177<180<255
# A gap in the sorted divisor list alone is not a subset-sum gap.
r=257; N=P*q*r; witness=[3*q,5*q]
assert all(N%d==0 and d<N for d in witness) and len(set(witness))==2
assert sum(witness)==136 and 5*q+S<136<15*q
print('PASS: true subset-sum gap and two physical countercontrols')
