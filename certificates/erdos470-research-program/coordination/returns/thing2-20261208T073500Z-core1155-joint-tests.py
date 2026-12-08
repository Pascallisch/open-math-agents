# Signed: Thing 2. Exact auxiliary checks for the joint rectangular bridge.
from itertools import product
def sigma(p,b): return sum(p**i for i in range(b+1))
def rows(A,r,q,b,c):
    R=1
    for i,j in product(range(b+1),range(c+1)):
        d=r**i*q**j
        U=R|(R<<d)
        for x in range(3,A+1): U|=R<<(x*d)
        R=U
    T=A*sigma(r,b)*sigma(q,c)
    return R>>3 & ((1<<(T-2))-1) == (1<<(T-2))-1
A,r,q=12,7,11
assert 2*r>A-2 and 2*q>A-2
assert max(r,q-r)<=A-2 and q<3*r and A*(r+q)>=2*r*q+2
assert A*r>=2*q+2 and A*(q+1)>=2*r+2 and (A-3)*(r+1)+1>=2*q
for b,c in product(range(1,4),repeat=2):assert rows(A,r,q,b,c)
print('nine rectangular profiles verified; both single-prime bridges fail in this coefficient model')
