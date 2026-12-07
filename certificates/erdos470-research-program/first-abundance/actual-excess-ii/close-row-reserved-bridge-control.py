#!/usr/bin/env python3
N=1575; P=9; q=5; r=7; d=1; K=[63]
sigma=lambda n:sum(x for x in range(1,n+1) if n%x==0)
E=sigma(N)-2*N
assert E==74 and all(sigma(N//p)<2*(N//p) for p in (3,5,7))
assert 9*175==N and (r-q)*d==2 and q>2 and r>2
assert 63+q+3==71 and 63+r+4==74
witness=[63,7,3,1]
assert sum(witness)==E and len(witness)==len(set(witness))
assert all(N%x==0 and x<N for x in witness)
assert not (set(K)&({1,3,9}|{q*d,r*d}))
print('PASS: odd primitive 1575; reserved close-row bridge reaches actual E')
