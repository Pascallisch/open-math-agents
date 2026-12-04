"""Exact proper-divisor subset sum and every endpoint lift in the native search."""
from pathlib import Path
from math import prod, isqrt, gcd
import re

stem=(5,7,11,17,23,31,37)
base=prod(stem)
sigma=prod(p+1 for p in stem)
S=sigma-base
divs=[1]
for p in stem:
    divs += [p*d for d in divs]
proper=sorted(d for d in divs if d<base)
assert len(proper)==127 and sum(proper)==S
bits=1
for d in proper:
    bits |= bits << d
g=28
center_size=S-2*g+1
assert ((bits>>g) & ((1<<center_size)-1)).bit_count()==center_size
assert ((bits>>(g-1))&1)==0 and (bits&1)==1 and ((bits>>S)&1)==1
# The actual maximal gap can be smaller than the convenient bound g.
missing=(((1<<(S+1))-1)^bits)
print('stem',base,'proper sum',S,'covered',g,S-g,'gaps',missing.bit_count())
root=Path(__file__).resolve().parent
whole_min=None
for k in (22,23,24,25):
    data=(root/f'endpoints-{k}.txt').read_text().splitlines()
    assert len(data)==2
    raw=data[0].split()
    assert tuple(map(int,raw[1:8]))==stem and raw[8]=='count'
    ceiling=list(map(lambda t:tuple(map(int,t.split(':'))),raw[10:]))
    assert len(ceiling)==k-len(stem)
    subtotal=S
    slack=[]
    for low,high in ceiling:
        # h has a divisor h/5. Thus h <= 5 s(h). Since p>=47,
        # the additional full prefix coin h also joins the enlarged interval.
        assert (low+1-5)*subtotal>=2*g-1
        lower_width=subtotal-2*g+1
        slack.append(lower_width-high*g)
        assert slack[-1]>=0
        # s(hp)=(p+1)s(h)+h is at least the new lower bound.
        subtotal*=low+1
    tail=data[1].split();v=int(tail[tail.index('prime_min')+1]);rawmin=int(tail[tail.index('formal_min')+1])
    assert rawmin>=g
    primes=list(map(int,tail[tail.index('at')+1:]))
    assert len(primes)==k and len(set(primes))==k and sorted(primes)==primes
    for p in primes:assert p>=3 and p%2 and all(p%q for q in range(3,isqrt(p)+1,2))
    n=prod(primes);sg=prod(p+1 for p in primes)
    assert sg-2*n==v and gcd(n,sg)==1
    # For an already abundant proper prefix with at least 22 prime factors,
    # its next prime is >=89, and the excess grows by more than that factor.
    if whole_min is not None: assert whole_min*89>v
    whole_min=v if whole_min is None else min(whole_min,v)
    print('rank',k,'prefixes ending in an odd interval',raw[9],'smallest lift slack',min(slack),'actual minimum',v)
