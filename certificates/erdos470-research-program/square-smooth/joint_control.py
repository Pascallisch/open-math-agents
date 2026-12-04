"""Confirm the 6^11 example by direct divisors and test the blockwise identities on it."""
from math import gcd, isqrt, prod

n = 171747345
factors = [3, 5, 7, 11, 17, 8747]
assert prod(factors) == n
assert all(all(p % t for t in range(2,isqrt(p)+1)) for p in factors)
ds = {k for i in range(1,isqrt(n)+1) if n%i == 0 for k in (i,n//i)}
sigma = sum(ds)
excess = sigma-2*n
assert (sigma,excess) == (6**11,19302366)
core=19635
assert n%core == 0
proper=[i for i in range(1,core) if core%i == 0]
seen=1
for d in proper:
    seen=(seen | (seen<<d)) & ((1<<(core+1))-1)
assert seen & (1<<core)
for b in (3,5,6,9,10,12,15,18):
    blocks=[]
    for p in factors:
        f=p+1
        a=0
        while f % b == 0:
            a += 1
            f //= b
        blocks.append((p,a,f))
    j=sum(a for p,a,f in blocks)
    residual=prod(f for p,a,f in blocks)
    assert b**j*residual == sigma
    if b==6:assert j==5 and residual==6**6
    count=0
    for p,a,d in blocks:
        if a==0:continue
        assert gcd(p,b)==1
        diff,m,k=min((abs(m*j-k*a),m,k) for m in (1,2) for k in {m*j//a,(m*j+a-1)//a})
        t=m*j-k*a
        assert 2*diff <= a
        z=b**max(t,0)*residual**m-b**max(-t,0)*excess**m*d**k
        assert z%p==0
        if z==0:assert sigma%excess==0 and (sigma//excess)**m==(p+1)**k
        count+=1
    print('base',b,'paired exponent',j,'residual',residual,'congruences',count)
print('N',n,'sigma',sigma,'excess',excess,'semiperfect divisor',core)
