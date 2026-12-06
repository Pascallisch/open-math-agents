"""Finite positive-excess target modulo 202, with an exact proper-divisor interval."""
from itertools import combinations
from math import gcd, isqrt, prod
import sys

sys.set_int_max_str_digits(20000)
m, target = 101,6
def prime(p):
    return all(p%d for d in range(3,isqrt(p)+1,2))

pool, active = [], set()
for p in range(31,27734,2):
    if not prime(p):
        continue
    n = p+1
    r = 2
    blocked = False
    while r*r <= n:
        if n%r == 0:
            if r in active:
                blocked = True
                break
            while n%r == 0:
                n //= r
        r += 1 if r==2 else 2
    if not blocked and n not in active:
        pool.append(p)
        active.add(p)

H = S = 1
for i,p in enumerate(pool):
    if S*(p+1)>2*H*p:
        break
    H,S = H*p,S*(p+1)
assert (i,p,pool[i-1]) == (1298,27539,27487)
D = 2*H-S
a = (S-target)//2 * pow(D//2,-1,m) % m
q = next(v for v in pool[i:] if v%m==a and D*v<S)
assert (S//D,a,q)==(40578,59,27733)
N,SN=H*q,S*(q+1)
E=SN-2*N
chosen=pool[:i]+[q]
assert q==max(chosen) and all(SN//(r+1)<2*(N//r) for r in chosen)
assert E>target and gcd(N,SN)==1 and E%(2*m)==target

initial=chosen[:10]
proper=sorted(prod(s) for j in range(len(initial)) for s in combinations(initial,j))
g,U=2511,17196
bits=1
small=[v for v in proper if v<=2000]
for v in small:
    bits|=bits<<v
assert (bits>>g)&((1<<(U-g+1))-1)==(1<<(U-g+1))-1
for v in proper[len(small):]:
    assert v<=U-g+1
    U+=v
assert U>=sum(proper)-g
U=sum(proper)-g
for r in chosen[10:]:
    assert U-g>=r*g-1
    U*=r+1
assert g<=E<=U
print(i, 'prefix primes, largest',pool[i-1], 'integer terminal cutoff',S//D,'selected',q)
print('Strict primitive and coprime; actual excess digits',len(str(E)),'residue',E%(2*m),'modulo',2*m,'; reliable proper center contains actual excess')
