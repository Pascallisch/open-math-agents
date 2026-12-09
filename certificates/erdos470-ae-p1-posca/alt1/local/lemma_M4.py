"""Lemma M4 (mod-4 obstruction), independent of all prior code except the pinned core list (re-typed here).
Claim: for every b>=0, 8 | s=sigma(H_b) and H_b = 1 mod 4. Hence sigma(P)=2P-6 with P=H_b q^a R^c (q,R odd primes not dividing H_b)
forces 2P = 6 mod 8, i.e. P = 3 mod 4; but if a,c are both even, q^a R^c is an odd square = 1 mod 4 (in fact 1 mod 8), so P = H_b = 1 mod 4. Contradiction.
=> every pair (es,eb) with es,eb both even is impossible for every b."""
V=[(3,2),(5,1),(7,1),(317,4),(967,1),(991,1),(997,1),(1033,1),(1051,1),(1087,1),(1951,1),(68311,1),(173592403,1)]
x=88494327859513
sig=lambda p,e:(p**(e+1)-1)//(p-1)
A0=1; s0=1
for p,e in V: A0*=p**e; s0*=sig(p,e)
print('A0 mod 4 =',A0%4,' x mod 4 =',x%4,' sigma(7)=',sig(7,1),' s0 mod 8 =',s0%8)
# A_b = A0 x^b = 1*1^b mod 4 ; s_b = s0 sigma(x^b), 8|s0 => 8|s_b for all b
assert A0%4==1 and x%4==1 and s0%8==0
for b in range(0,61):
    A=A0*x**b; s=s0*sig(x,b); assert A%4==1 and s%8==0
# must-fail: d=6 obstructed, planted: d with 2A*1 = d mod 8 i.e. d=2 mod 8 NOT obstructed by this test
from itertools import product
for a,c in [(2,2),(2,4),(4,2),(6,2),(4,4)]:
    vals={(2*A0*q**a*R**c - s0*sig(q,a)*sig(R,c))%8 for q,R in product(range(3,40,2),repeat=2)}
    assert vals=={2}, vals
print('Lemma M4 verified for b=0..60 (and symbolically for all b): even-even pairs (2,2),(2,4),(4,2),(6,2) CLOSED; residue of F mod 8 is always 2 != 6')
