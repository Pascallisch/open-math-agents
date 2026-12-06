"""Direct H-divisor bitset replay; no use of the lower-hole recurrence."""
from math import gcd, isqrt
H,q,r=906465,786941,619304586743
C=H*q
assert all(all(p%d for d in range(2,isqrt(p)+1)) for p in (q,r))
ds=sorted({h for d in range(1,isqrt(H)+1) if H%d==0 for h in (d,H//d)})
proper=1
for d in ds[:-1]:
    proper |= proper<<d
allh=proper|(proper<<H)
S=sum(ds)
assert S==1693440
s=S*(q+1)-C
assert s-r==172
W=43445283949410
assert W%210==0 and gcd(W//210,42)==1
# All divisor sums of C are A+qB with both A and B all-H sums.
def is_all_c(x):
    lo=max(0,(x-S+q-1)//q)
    hi=min(S,x//q)
    return any((allh>>b)&1 and (allh>>(x-q*b))&1 for b in range(lo,hi+1))
total=S*(q+1)
for b in range(max(0,(W-total+r-1)//r),W//r+1):
    a=W-r*b
    assert 0<=b<q and 0<=a<=total
    b_ok=bool((proper>>b)&1)
    a_ok=is_all_c(a)
    assert not (b_ok and a_ok)
    print(f'b={b}, a={a}, b is proper-C sum={b_ok}, a is all-C sum={a_ok}')
assert C-s==94029886650
print('Exact eligible omission confirmed. Not the D=210 lane or an actual-excess equality.')
