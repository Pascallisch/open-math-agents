"""Independent divisor list and exact bit masks for Duet's small gap-band controls."""
from math import isqrt,gcd
def divs(n):
    a={1,n}
    for d in range(3,isqrt(n)+1,2):
        if n%d==0:a.update((d,n//d))
    return sorted(a-{n})
def prop(n):
    ds=divs(n); A=1
    for d in ds:A|=A<<d
    return sum(ds),A
def check(n,F):
    s,a=prop(n)
    w=s-2*F+1
    missing=((1<<(s+1))-1)^a
    return w>0 and not(missing & (((1<<w)-1)<<F)) and not (missing & ((missing<<1)|(missing<<2)))
for m,F,p,e in ((105,18,37,1),(105,18,37,2),(765,193,227,1),(765,193,239,2)):
    assert not check(m*p**e,F)
    print('actual failed fold',m,p,e)
s,A=prop(105*37)
assert not (A>>107)&1
m,F=735,123
ps=[p for p in range(195,347,2) if gcd(p,m)==1 and all(p%d for d in range(2,isqrt(p)+1))]
assert all(check(m*p,F) for p in ps)
boxes=[(p,e) for p in ps for e in (1,2) if prop(m*p**e)[0]+m*p**e<=60000000]
assert len(boxes)==26 and all(check(m*p**e,F) for p,e in boxes)
print('Independent 735 outside-window first-power supports and 26 total capped cases:',len(ps))
