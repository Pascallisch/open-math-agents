from itertools import combinations
from math import isqrt


def prime(p):return p>1 and all(p%d for d in range(2,isqrt(p)+1))


def odd_factors(n):
    return tuple(p for p in range(3,n+1,2) if n%p==0 and prime(p))


def gate(r):
    fs=odd_factors(r+1)
    assert all((pow(-2,(p-1)//2,p)==1)==(p%8 in (1,3)) for p in fs)
    return all(p%8 in (1,3) for p in fs)


small=[r for r in range(63,193) if prime(r) and r%12==1 and r%5!=4]
assert small==[73,97,157,181]
assert not any(gate(r) for r in small)
assert gate(193) and not gate(13)
print('odd bases below 193 and their forbidden factors',[(r,[p for p in odd_factors(r+1) if p%8 not in (1,3)]) for r in small])
supports=[(q,r) for q in (17,19,23) for r in range(37,16*(q-1)//(q-16)+1) if prime(r) and r%12==1 and r%5!=4]
passed=[(q,r) for q,r in supports if gate(r)]
assert len(supports)==12 and passed==[(17,37),(17,193),(17,241),(19,37),(23,37)]
print('remaining supports',passed)
a=225*17**2*19**2*37;b=225*11**2*67**2*193
assert a==868538925 and b==23587113825 and b>a
print('core size floors, excluding/including 11',a,b)
