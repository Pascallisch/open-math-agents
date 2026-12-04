"""Construct a usable prime and semiprime seed in an actual dyadic shell."""
from collections import Counter, defaultdict
from itertools import combinations
from math import isqrt, prod


def primes_to(limit):
    mark=bytearray([1])*(limit+1)
    mark[:2]=bytes(2)
    for p in range(2,isqrt(limit)+1):
        if mark[p]:
            mark[p*p::p]=bytes((limit-p*p)//p+1)
    return [i for i,n in enumerate(mark) if n]


def seed(y):
    qs=[p for p in primes_to(2*y) if p>=y]
    r=len(qs)
    z=qs[-1]
    cut=r//4
    a,b=qs[:cut],qs[cut:2*cut]
    first=list(zip(a[::2],a[1::2]))
    d,t=Counter(v-u for u,v in first).most_common(1)[0]
    pairs=[(u,v) for u,v in first if v-u==d]
    used=set(x for pair in pairs for x in pair)
    lower=sum(u for u,v in pairs)
    w=d*t
    bins=defaultdict(list)
    for q in b:
        bins[q%d,(q-y)//w].append(q)
    initial=w
    for group in bins.values():
        k=len(group)//2
        if not k:
            continue
        for u,v in zip(group[:k],group[-k:]):
            assert 0<v-u<=initial and (v-u)%d==0
            used.update((u,v))
            lower+=u
            w+=v-u
    reserve=[q for q in qs[:-1] if q not in used]
    assert w-2*y*(d-1)>=2*y and len(reserve)>d
    for v in reserve[:d-1]:
        assert v%d!=0
    low=lower+2*y*(d-1)
    hi=lower+w+sum(reserve[d-1:])
    assert hi-low>=z
    width=(hi-low)*(1+z)
    total=sum(qs[:-1])*(1+z)
    assert width>4*y*y and total<=8*width
    # At high j we exclude a possibly incrementable chosen prime from removals.
    assert (r//2-1)*(r//2-2)//2 >= r*r//32
    assert r*r>=1280*y
    hole=max(low*(1+z),total-hi*(1+z))
    print('actual shell',y,2*y,'prime count',r,'spare',z)
    print('common gap',d,'number of pairs',t,'first span',initial,'widened span',w)
    print('prime interval',low,hi,'scaled seed total',total,'width',width)
    print('whole proper-divisor cutoff by construction',hole,'theoretical 5Y³',5*y**3)


def support(coins):
    bits=1
    for n in coins:
        bits|=bits<<n
    return [i for i in range(bits.bit_length()) if (bits>>i)&1]


def check_gaps():
    good=0
    for n in range(1,9):
        for coins in combinations(range(1,14),n):
            sums=support(coins)
            gap=max(v-u for u,v in zip(sums,sums[1:]))
            prefix=0
            bound=0
            for c in coins:
                bound=max(bound,c-prefix)
                prefix+=c
            assert gap==bound
            good+=1
    print('exact maximum-gap identities',good)


if __name__=='__main__':
    seed(500000)
    check_gaps()
