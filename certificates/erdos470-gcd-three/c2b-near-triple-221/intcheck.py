# Exact integer replay of the three inequalities for profile (2,2,1) at sample sizes,
# plus a direct digit-bound check: the largest Y(C)-digit allowed on each degree-3 row.
import random
from itertools import product
random.seed(470)
def rows(C,prof):
    p,q,r=C-4,C-2,C+2
    out={}
    for i,j,k in product(range(prof[0]+1),range(prof[1]+1),range(prof[2]+1)):
        out.setdefault(i+j+k,[]).append(p**i*q**j*r**k)
    return out
def sig(x,e): return sum(x**i for i in range(e+1))
tests=[113,114,115,200,1001,10**6+3,10**42+1]+[random.randrange(10**50,10**51)|1 for _ in range(200)]
ok=0
for C in tests:
    p,q,r=C-4,C-2,C+2
    E=(2*C-6)*sig(p,2)*sig(q,2)*sig(r,1)-2*C*p**2*q**2*r
    R=rows(C,(2,2,1))
    assert E>0
    assert all(w>E for d in R if d>=4 for w in R[d])
    assert all(45*w>E for w in R[3])
    U=4*sum(R[3])+(2*C-6)*(sum(R[2])+sum(R[1])+sum(R[0]))
    assert U<E
    ok+=1
print('sizes checked',ok,'failures 0')
