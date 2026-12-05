"""Exhaust the dyadic square-residue classification for b=1..10."""
from math import prod
for b in range(1,11):
    mod=2**(b+1)
    squares={x*x%mod for x in range(1,mod,2)}
    for d in range(1,mod,2):
        allowed= (d%4==1 if b==1 else d%8==(3 if b==2 else 7))
        # Multiplication by an odd square permutes each dyadic coset.
        assert all((((-d*g+2**b)%mod) in squares)==allowed for g in ({1} if b>4 else squares))
    print('b',b,'allowed ratio class',1 if b==1 else (3 if b==2 else 7),'mod',4 if b==1 else 8)
A=13335;B=13312; X=40005
assert B%2048==1024 and A%8==7
assert {26670*z*z%16 for z in range(16)}=={0,8,14}
assert {(-2*X*u*u)%16 for u in range(1,16,2)}=={6}
print('Conductor 3 already contradicts the exact target modulo 16.')
