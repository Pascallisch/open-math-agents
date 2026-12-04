"""Independently certify conductors and test the full finite-height fringe formulas."""
from math import isqrt


def divisors(n):
    little=[d for d in range(1,isqrt(n)+1) if n%d==0]
    return sorted(set(little+[n//d for d in little]))


def grid(ds,p,lim):
    ray=[]
    for d in ds:
        v=d
        while v<=lim:
            ray.append(v)
            v*=p
    assert len(set(ray))==len(ray)
    return sorted(ray)


def conductor(ds,p):
    rep=[None]*p
    rep[0]=0
    for d in ds:
        old=rep[:]
        for r,x in enumerate(old):
            if x is None:
                continue
            slot=(r+d)%p
            if rep[slot] is None or rep[slot]>x+d:
                rep[slot]=x+d
    assert None not in rep
    b=max(rep)
    end=128
    while end<=1000000:
        bits=1
        mask=(1<<(end+1))-1
        for x in grid(ds,p,end):
            bits=(bits | bits<<x)&mask
        holes=mask^bits
        t=holes.bit_length()
        if p*t+b<=end+1:
            return t,b,[j for j in range(t) if holes>>j&1]
        end*=2
    raise ValueError('induction not established within configured range')


def prefix_threshold(h,p,ds,f):
    s=sum(ds)
    mu=min(p*sum(x for x in ds if x<d)+(sum(x>=d for x in ds)-p+1)*d for d in ds)
    assert mu>0
    power=1
    while power<max(1,f):
        power*=p
    cut=max(h*power,2*f+1)
    early=grid(ds,p,p*(cut+1))
    wi=next(t for t in early if t>cut)
    c=max(f,sum(t for t in early if t<wi)-(wi-1))
    a=0
    while True:
        x=p**(a+1)
        small=grid(ds,p,x-1)
        if x>wi and sum(small)>=2*c-1 and x*mu>=h*(s+(p-1)*(2*f-1)):
            return a,mu
        a+=1


def merge_translate(runs,x):
    shifted=[(a+x,b+x) for a,b in runs]
    # Deliberately sort both lists together, independently of the carry-interval implementation.
    result=[]
    for a,b in sorted(runs+shifted):
        if result and a<=result[-1][1]+1:
            result[-1]=(result[-1][0],max(result[-1][1],b))
        else:
            result.append((a,b))
    return result


def exact_missing(n,ds,p,a,holes):
    seq=sorted(d*p**j for d in ds for j in range(a+1))
    assert seq[-1]==n and len(seq)==len(set(seq))
    runs=[(0,0)]
    total=0
    out=[]
    def check():
        excluded=sorted(set(holes)|{total-z for z in holes})
        target=[]
        at=0
        for z in excluded:
            if z<0 or z>total:
                continue
            if z>at:
                target.append((at,z-1))
            at=z+1
        if at<=total:
            target.append((at,total))
        return runs==target
    for x in seq:
        if x==n:
            out.append(check())
        runs=merge_translate(runs,x)
        total+=x
    out.append(check())
    return tuple(out)


def main():
    for ds,theta in ((divisors(35),3),(divisors(55),23),(divisors(77),27),
                     (divisors(143),69),(divisors(221),47),([11,13,17,19],106)):
        f,b,g=conductor(ds,3)
        assert f==theta
        print('coefficient grid',ds,'conductor',f,'residue budget',b)
    for p,h,expected in ((2,35,0),(3,35,3),(3,175,3),(3,245,3),
                         (3,275,23),(3,325,12),(3,385,None),(3,21505,None)):
        ds=divisors(h)
        f,b,g=conductor(ds,p)
        assert expected in (None,f)
        a0,mu=prefix_threshold(h,p,ds,f)
        facts=[exact_missing(h*p**a,ds,p,a,g) for a in range(a0+3)]
        assert all(all(v) for v in facts[a0:])
        last_bad=max((a for a,x in enumerate(facts) if not all(x)),default=-1)
        print('p h conductor margin_mu sufficient_a last_observed_failure',
              p,h,f,mu,a0,last_bad, 'proper/full at a−1,a',
              facts[max(0,a0-1):a0+1])
    # These are missing from the finite and infinite p=7,h=15 grid at every depth.
    for a in range(1,7):
        target=(5*7**a-1)//2
        bits=1
        mask=(1<<(target+1))-1
        for d in grid(divisors(15),7,target):
            bits=(bits|bits<<d)&mask
        assert (bits>>target)&1==0
    print('negative 7-adic fringe move',7,15,'six missing targets')


if __name__=='__main__':
    main()
