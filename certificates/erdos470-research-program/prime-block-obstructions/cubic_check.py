"""Independent rational optimization with a finite tail represented by intervals."""
from fractions import Fraction as F
from math import isqrt

def prime(k):
    return k>1 and all(k%d for d in range(2,isqrt(k)+1))
def back(s,e):
    return max(1/F(e),s-1/F(e))
exps=[e for e in range(2,101) if prime(e+1)]
small=[]
for c in exps:
    for b in exps:
        for a in exps:
            beta = back(back(back(F(1),c),b),a)
            if beta<F(1,6): small.append((a,b,c,beta))
assert small==[(10,4,2,F(3,20))]
# These inequalities cover all omitted exponents >= 101.
assert (1-F(1,101))/4>F(1,6)
assert (F(1,2)-F(1,101))/2>F(1,6)
assert F(1,4)-F(1,101)>F(1,6)
print(small)
