from fractions import Fraction as F
from itertools import combinations
from math import prod
from check_three_free_hyperperfect_support import conflict, maximum, pool

S=10**15

def ln_bounds(x):
    t=(x-1)/(x+1)
    assert 0<=t<F(1,10)
    lo=sum((2*t**(2*j+1)/(2*j+1) for j in range(11)),F(0))
    hi=lo+2*t**23/(23*(1-t*t))
    return int(S*lo), -((-S*hi)//1)

q55,*_=maximum(55)
_,g,*_=maximum(57)
C=[p for p in g if maximum(57,(p,))[0]<F(3,2)]
assert len(C)==31
assert q55*F(2826,2825)**2<F(3,2)
Q=[p for p in pool if p not in C and p<=2824 and all(not conflict(p,c) for c in C)]
assert len(Q)==97
T=F(3,2)/prod(F(p+1,p) for p in C)
QMAX=1<<40
print(len(C),len(Q),*ln_bounds(T),ln_bounds(T/F(QMAX+1,QMAX))[0],pow(-3*prod(C),-1,1<<58))
print(*C)
for p in Q:
 print(p,*ln_bounds(F(p+1,p)),pow(p,-1,1<<58))
