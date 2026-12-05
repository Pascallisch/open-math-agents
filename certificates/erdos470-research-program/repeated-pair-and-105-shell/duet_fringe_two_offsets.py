"""Check seed holes and examples supporting the two-offset fringe argument."""
from sympy import divisors, isprime
X=906465; proper=[int(d) for d in divisors(X) if d<X];s=sum(proper)
assert s==786975
bits=1
for d in proper:bits|=bits<<d
holes=[j for j in range(s+1) if not (bits>>j)&1]
assert [h for h in holes if h<92]==[2,14,17,70,73,85,88,91]
assert all(0<=h-2 and (bits>>(h-2))&1 and (bits>>(h-1))&1 and (bits>>(h+1))&1 for h in holes)
L=s-2*92+1
assert L==786792
# Pair not covered by either original fringe condition.
q,r=700001,786803;delta=r-q
assert isprime(q) and isprime(r) and q<=L<r and delta<2*q-L
assert 0<delta<q and all(0<g<=L for g in (delta,q,q-delta))
print('unresolved-geometry example',q,r,'offset gaps',(delta,q,q-delta))
# A real gap in the purported universally restored interval, divisible by 210.
q,r=787091,787099;h=787080
assert isprime(q) and isprime(r) and 0<r-q<=L and h%210==0
assert 92<=s<h<min(q,X) and h<r and h<X*q*r
# Every divisor below h comes from proper divisors of X; their total is s<h.
print('countercontrol q,r, unattainable sum:',q,r,h,'seed proper total',s)
for q,r,h in ((786959,786971,786961),(786971,786979,786973)):
 assert isprime(q) and isprime(r) and L<q<=s+1 and q<h<min(r,X)
 assert not ((bits>>h)&1) and not ((bits>>(h-q))&1)
 print('transition-gap countercontrol q,r,h:',q,r,h)
print('Seed holes:',holes)
