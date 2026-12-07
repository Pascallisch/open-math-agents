"""Independent exact control of the radical certificate for a gapped core."""
from fractions import Fraction
from itertools import combinations
from math import prod, gcd
from sympy import divisors, factorint, divisor_sigma, isprime

def sigma(n):
    return int(divisor_sigma(n))

def summask(coins):
    b=1
    for c in coins:
        b|=b<<c
    return b

def center_fringe(mask,total):
    misses=((1<<(total//2+1))-1) & ~mask
    f=misses.bit_length()
    if 2*f>total:
        return None
    # Check exact coverage and symmetry, including the two endpoints.
    width=total-2*f
    assert ((mask>>f)&((1<<(width+1))-1)).bit_count()==width+1
    return f

def verify(k,p):
    assert gcd(k,prod(p))==1 and len(set(p))==len(p) and all(isprime(t) for t in p)
    s=sigma(k); deficit=2*k-s
    assert deficit>0
    q=prod(p)
    core=divisors(k)
    b=summask(core)
    hit=[j for j in range(s+1) if (b>>j)&1]
    gap=max(y-x for x,y in zip(hit,hit[1:]))
    M=s*(sigma(q)-q)
    mask=summask([v*d for v in divisors(q) if v!=q for d in core])
    f=center_fringe(mask,M)
    if f is None or f<1 or deficit*q<f:return
    ceiling=Fraction(M-2*f+1,q)
    for pi in p:
        new=sorted([Fraction(1)]+[Fraction(pi,v) for v in divisors(q//pi) if v>1])
        width=ceiling
        for x in new:
            if width<gap*x:return
            width+=s*x
    e0=sigma(q)*s-2*k*q
    first=[]
    for pi in p:
        t=pi*q
        e=s*sigma(t)-2*k*t
        if e>0 and all(sigma(k*t//v)<2*(k*t//v) for v in factorint(k*t)):
            literal=summask(d for d in divisors(k*t) if d<k*t)
            assert (literal>>e)&1
            first.append((pi,e))
    holes=[i for i in range(f) if not (mask>>i)&1]
    if k==15 and p in [(11,13,17),(7,19,29)]:
        assert all(i%gcd(s,2*k*q) for i in holes)
        assert first and e0<0
    return k,p,s,deficit,gap,f,e0,first
if __name__=='__main__':
    candidates=[(15,(7,19,29)),(15,(11,13,17)),(105,(29,31,41))]
    for k,ps in candidates:
        print(verify(k,ps))
    for k in (9,15,21,45,63,105):
        found=0
        for p in combinations([n for n in (5,7,11,13,17,19,23,29,31,37,41,43,47,53) if k%n],3):
            q=prod(p)
            if not (sigma(k)*sigma(q)<2*k*q):continue
            if max(sigma(k)*sigma(q*pi)-2*k*q*pi for pi in p)<=0:continue
            ans=verify(k,p)
            if ans and ans[-1]:
                print('strict',ans)
                found+=1
            if found==2:break
