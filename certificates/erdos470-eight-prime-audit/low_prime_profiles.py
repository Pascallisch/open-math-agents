"""Check the all-excess interval constants for every low fifth prime and the sole exceptional prefix."""
from math import gcd, isqrt, prod
from itertools import product


def prime(n):
    return n>=2 and (n==2 or (n%2 and all(n%q for q in range(3,isqrt(n)+1,2))))


def proper(bases):
    return sorted(prod(s) for s in product(*[(1,p) for p in bases]))[:-1]


def full_profile(divisors):
    sums=1
    total=gap=0
    for d in divisors:
        gap=max(gap,d-total)
        sums|=sums<<d
        total+=d
    mask=(1<<(total//2+1))-1
    margin=max(1,((~sums)&mask).bit_length())
    return margin,gap,sums


def small_margin_replay(divisors,margin):
    total=gap=0
    sums=1
    established=False
    preceding=[]
    ahead=0
    for d in divisors:
        preceding.append(ahead)
        ahead+=d
    for i,d in enumerate(divisors):
        gap=max(gap,d-total)
        if established:
            assert d<=total-2*margin+1
        else:
            assert total<1_000_000
            sums |= sums<<d
        total+=d
        if not established and total>=2*margin:
            width=total-2*margin+1
            mask=(1<<width)-1
            tail_fits=all(x<=acc-2*margin+1 for x,acc in zip(divisors[i+1:],preceding[i+1:]))
            established=(sums>>margin)&mask==mask and tail_fits
    assert established
    return gap


def check():
    roots=[p for p in range(389,1152) if prime(p)]
    assert len(roots)==114
    unusual=[]
    for p in roots:
        bases=[3,5,7,11,p]
        m=prod(bases);s=prod(x+1 for x in bases)
        ds=proper(bases)
        L,g,hits=full_profile(ds)
        assert g==2 and small_margin_replay(ds,L)==g
        width=s-m-2*L+1
        assert (g+1)*width>=g*m and 3*width>=2*m
        assert 3*min(width,(m+width)//g)>=2*m
        assert p*width>=m and (2*m-s+2*L-1)*g<=width
        for E in range(6,L,6):
            if gcd(E//6,6)==1:
                assert (hits>>E)&1, (p,L,E)
        if L!=3:unusual.append((p,L))
    assert unusual==[(1151,4607)]
    m=815634435
    bases=(3,5,7,11,547,1291)
    ds=proper(bases)
    assert prod(bases)==m and prod(p+1 for p in bases)==2*m-6
    assert sum(ds)==m-6 and small_margin_replay(ds,3)==2
    width=sum(ds)-5
    assert width==m-11
    first=[]
    v=width+1
    while len(first)<5:
        if prime(v):first.append(v)
        v+=1
    floor=m*prod(first)
    high=(10*m-1)//6
    print('fifth primes:',len(roots),'non-3 margins:',unusual)
    print('exceptional core',m,'width',width,'next primes',first,
          'upper bound on first',high,'size floor',floor)
    assert first==[815634431,815634461,815634497,815634499,815634511]
    assert floor==294424154281887365795804617571477169226664076308018805 and high==1359390724

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    check()
