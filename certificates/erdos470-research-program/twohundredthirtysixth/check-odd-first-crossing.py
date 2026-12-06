"""Exact M=2 first crossings, separate from any asymptotic onset."""
from itertools import combinations
from math import isqrt, prod


x=29
ps=[q for q in range(x,1000,2) if all(q%d for d in range(2,isqrt(q)+1))]
core=ps[:8]
assert core==[29,31,37,41,43,47,53,59]
P0=prod(core)
proper=sorted(prod(t) for j in range(len(core)) for t in combinations(core,j))
s0=sum(proper); assert s0==prod(q+1 for q in core)-P0
seed=[d for d in proper if d<=1500]
bits=1
for d in seed:bits|=bits<<d
g,upper=3225,8095
assert (bits>>g)&((1<<(upper-g+1))-1)==(1<<(upper-g+1))-1
for d in proper[len(seed):]:
    assert d<=upper-g+1
    upper+=d
assert upper>=s0-g
for H,sH,count,last in [(1,1,158,991),(3,4,30,167),(5,6,54,307)]:
    P=B=1
    for i,q in enumerate(ps):
        Q1,B1=P,B
        P*=q;B*=q+1
        if sH*B>2*H*P:break
    selected=ps[:i+1]
    assert (len(selected),q)==(count,last) and sH*B1<2*H*Q1
    E=sH*B-2*H*P
    U=s0-g
    for r in selected[len(core):]:
        assert U-g>=r*g-1
        U*=r+1
    assert g<=E<=U
    links={r:next(p for p in selected if (p+1)%r==0) for r in selected if any((p+1)%r==0 for p in selected)}
    assert links and E%prod(links)==0
    print(f'H={H}: first crossing at {last}, {count} exterior primes, {len(str(E))}-digit excess, {len(links)} distinct finite suppliers, all exact folds and E membership verified')
print('For H=1 the entire 8-base P0 is never a coin; each fused coin retains a proper P0 part.')
