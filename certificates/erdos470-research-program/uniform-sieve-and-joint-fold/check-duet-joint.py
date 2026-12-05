"""Independent exact coverage checks over the prime pairs in Duet's small range."""
from itertools import combinations
from math import isqrt, prod

def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))

def full_divisors(ps):
    return sorted(prod(choice) for k in range(len(ps)+1) for choice in combinations(ps,k))

def subset_sums(coins):
    bits=1
    for d in coins:
        bits |= bits<<d
    return bits

def covers(bits,lo,hi):
    mask=(1<<(hi-lo+1))-1
    return bits>>lo & mask == mask

X=105
g=18
DX=full_divisors([3,5,7])
s=sum(DX[:-1]); L=s-2*g+1
assert covers(subset_sums(DX[:-1]),g,s-g)
counts=[0,0,0]
for q,r in combinations((p for p in range(L+1,400) if prime(p)),2):
    delta=r-q
    k=max(0,(q-L+delta-1)//delta)
    if delta>L or k>s-2*g:
        continue
    F=q*(2*g+k)+(delta+1)*g
    additive=subset_sums([factor*d for factor in (1,q,r) for d in DX[:-1]])
    assert covers(additive,F,(1+q+r)*s-F)
    counts[0]+=1
    if (q-1)*X>(1+q+r)*s-2*F+1:
        continue
    D=full_divisors([3,5,7,q,r])
    sums=subset_sums(D[:-1])
    assert covers(sums,F,(1+q+r)*(X+s)-F)
    if r*s>=F:
        counts[1]+=1
        assert covers(sums,F,(1+q)*(X+s))
    if q*r*g<=(1+q+r)*(X+s)-2*F+1:
        counts[2]+=1
        assert covers(sums,F,sum(D[:-1])-F)
print("Additive cases:",counts[0],"Theorem J cases:",counts[1],
      "Full four-row sufficient cases:",counts[2])
