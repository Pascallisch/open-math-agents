"""Independent integer-only union of Posca's two 1365Q prefix baskets."""
from itertools import combinations
from bisect import bisect_right
from math import isqrt,prod
from fractions import Fraction

def primes(u):
    sieve=bytearray([1])*(u+1)
    sieve[:2]=b'\x00\x00'
    for t in range(2,isqrt(u)+1):
        if sieve[t]:sieve[t*t::t]=bytes(1+(u-t*t)//t)
    return [x for x in range(2731,u+1) if sieve[x]]

ps=primes(30000)
base=ps[:46]
assert len(base)==46 and base[0]==2731
assert prod(Fraction(p,p-1) for p in base[:-1])<Fraction(65,64)
assert prod(Fraction(p+1,p) for p in base[:-1])<Fraction(65,64)
assert prod(Fraction(p+1,p) for p in base)>Fraction(65,64)
assert prod(base)**1000>10**159383 and prod(base)**5<10**797
print('At least 46 distinct primes; product of the first 46 has 159.383 < log10(product) < 159.4.')
rows=[]; counts=[0,0]; flat=[0,0]; hits=[]; integral=0
for prefix in combinations(base,44):
    h=prod(prefix);s=64*prod(p+1 for p in prefix);delta=65*h-s
    assert delta>0
    def square_gap(p):return s*(p+1)**2-65*h*p*p-65
    assert square_gap(30000)<0 and delta*30000>s
    seen=0
    for p in ps[bisect_right(ps,prefix[-1]):]:
        den=delta*p-s
        if den<=0:continue
        if square_gap(p)<0:break
        seen+=1
        q,rem=divmod(s*(p+1)-65,den)
        if rem==0:
            integral+=1
            if q>p:
                hits.append((prefix,p,q))
    flat[1]+=1;counts[1]+=seen
    if base[-1] not in prefix:flat[0]+=1;counts[0]+=seen
assert flat==[45,1035] and counts==[11036,220252] and not hits
print('First basket / union prefix counts',flat,'pair counts',counts,'integral final quotients',integral)
print('Total visits',sum(counts),'distinct pairs',counts[1],'overlap',counts[0],'solutions',len(hits))
