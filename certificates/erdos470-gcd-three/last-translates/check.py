"""Check the initial spacing bounds, the terminal translates and a positive example."""
from itertools import product
from math import gcd,isqrt,prod

seed=(3,5,7,11,577,665303)
m=prod(seed)
s=prod(p+1 for p in seed)
T=s-m
L=3326515
W=T-2*L+1
g=26


def trial(n):
    return n>=2 and all(n%i for i in range(2,isqrt(n)+1))


def initial():
    den=m
    sigma=s
    current=seed[-1]+2
    minima=[]
    while sigma<2*den:
        d=2*den-sigma
        minima.append(d*W//(2*m*g)+1)
        while not (trial(current) and gcd(current+1,m//3)==1):
            current+=2
        den*=current;sigma*=current+1
        current+=2
    assert len(minima)==584 and sigma>2*den
    assert minima[0]==14764300
    assert min(minima[1:])==minima[1]==9805842154844
    assert min(minima[2:])==minima[2]==6513010909296417062
    print('first possible crossing',len(minima),'first gap remaining-rank floors',minima[:3])
    print('number of digits in remaining-rank floor at prefix 583',len(str(minima[583])))


def rank_band():
    ps=[p for p in range(665305,710000,2) if gcd(p+1,m//3)==1 and trial(p)]
    def abundant(seq):
        return s*prod(p+1 for p in seq)>2*m*prod(seq)
    u=m*prod(ps[:583]);v=s*prod(p+1 for p in ps[:583])
    qcap=v//(2*u-v)
    assert qcap==1201303
    assert abundant(ps[20:20+584]) and not abundant(ps[21:21+584])
    assert ps[20]==665813 and ps[583]==679751
    for size,needed in ((584,473),(585,384)):
        for j,outcome in ((needed-1,False),(needed,True)):
            assert abundant(ps[:j]+ps[584:584+size-j])==outcome
    print('rank 584 smallest prime <=',ps[20],'largest <=',qcap,'at least 473 primes <=',ps[583])
    print('rank 585 requires at least 384 primes <=',ps[583])


def terminal():
    ds=sorted(prod(v) for v in product(*[(1,p) for p in seed]))[:-1]
    running=gap=0
    for d in ds:
        gap=max(gap,d-running)
        running+=d
    assert (gap,running)==(g,T)
    assert s%36==0 and m%2 and m%9 in (3,6)
    permitted=[d for d in range(1,79) if d%12==6 and d%9 and gcd(d,m)==3]
    assert permitted==[6,78]
    assert 78*W>2*m*g
    # Omitted proper multiples of m fit in the old interval width.
    assert 3*W>=m
    # Failure of the last spacing inequality implies q>W/26.
    assert W>g*(6+2*L-1)
    assert 2*m>=3*(6+2*L-1)
    assert 6*(seed[-1]+1)>=L
    assert (s//6,m//3,665286//6)==(147665553408,147793734935,110881)
    print('seed',m,'proper sum',T,'margin',L,'width',W,'gap',g)
    print('upper-spacing comparison',78*W,2*m*g,'lower translate threshold',6+2*L-1)


def toy():
    h=315
    ds=[d for d in range(1,h) if h%d==0]
    A=sum(ds)
    bits=1
    for d in ds:bits|=bits<<d
    margin=5
    assert A==309 and all(bits>>x&1 for x in range(margin,A-margin+1))
    for q in (97,53,43):
        E=624-6*q
        assert 624*(q+1)-2*h*q==E
        assert any(margin<=E-d<=A-margin and bits>>(E-d)&1 for d in (0,q,h))
    assert 306>A-margin and 306<h+margin and margin<=306-53<=A-margin
    print('integer controls 315 times 97, 53 and 43; middle translate gives 306=53+253')


if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions required.')
    initial();rank_band();terminal();toy()
