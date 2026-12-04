"""Independent exact replay of the exceptional seven-base box in the v=3 construction."""
import json
from math import gcd, isqrt, prod
from pathlib import Path
from sympy import isprime

CORE = {7:6, 11:4, 13:4, 19:1, 41:2}
FIRST, LAST = 3844831, 7689661


def geom(p, e):
    return (p**(e+1)-1)//(p-1)


def solve_last(a, b, k, p, minimum):
    """Solve a*p^e-b*sigma(p^e)=k at a fixed fresh p, by one exact division."""
    den = a*(p-1)-b*p
    num = k*(p-1)-b
    if not den:
        assert num # In this application p exceeds every prime dividing a.
        return None
    x, rem = divmod(num,den)
    if rem or x < p**minimum:
        return None
    e = 0
    while x%p == 0:
        x //= p
        e += 1
    return e if x == 1 else None


def primes(lo,hi):
    flags = bytearray(b'\x01')*(hi-lo+1)
    for d in range(2,isqrt(hi)+1):
        if all(d%t for t in range(2,isqrt(d)+1)):
            start = (-lo)%d
            if lo+start == d:
                start += d
            flags[start::d] = b'\x00'*len(range(start,len(flags),d))
    return (i+lo for i, ok in enumerate(flags) if ok)


def check(a,b,k,lo,hi):
    counts = dict(first=0,integer_slots=0,second=0,singular=[],hits=[])
    def consider(p,e,r,f):
        if f is not None and e is not None:
            assert a*p**e*r**f - b*geom(p,e)*geom(r,f) == k
            counts['hits'].append((p,e,r,f))
    for p in primes(lo,hi):
        assert gcd(p,a*b*k) == 1
        counts['first'] += 1
        # e=1. At f>=2 the limiting equation forces r just above C1/D1.
        ah, c1 = a*p,b*(p+1)
        d1 = ah-c1
        if d1<=0:continue
        linear,rem = divmod(k+c1,d1)
        seconds={c1//d1+1}
        if rem==0:seconds.add(linear)
        for r in seconds:
            if r>p and gcd(r,a*b*k)==1 and isprime(r):
                consider(p,1,r,solve_last(ah,c1,k,r,1))
        # e>=2. Multiplying the two limiting indices gives a narrow interval for r.
        v = (a-b)*p-a
        denom = a*p*p-b*(p*p+p+1)
        if denom<=0:continue
        if v<=0:
            counts['singular'].append(p)
            continue
        left = max(p+1, b*(p*p+p+1)//denom+1)
        right = a*(p-1)//v
        counts['integer_slots'] += max(0,right-left+1)
        for r in range(left | 1,right+1,2):
            if gcd(r,a*b*k)!=1 or not isprime(r):
                continue
            counts['second'] += 1
            w=b*p*r-a*(p-1)*(r-1)
            assert w>0
            cap=(2*b*p*r-1)//w
            for base, other, mine, minother in ((p,r,2,1),(r,p,1,2)):
                power, exponent = base**mine,mine
                while power*base <= cap:
                    opposite=solve_last(a*power,b*geom(base,exponent),k,other,minother)
                    if base == p: consider(p,exponent,r,opposite)
                    else: consider(p,opposite,r,exponent)
                    power *= base
                    exponent += 1
    counts['hits']=sorted(set(counts['hits']))
    return counts


if __name__=='__main__':
    # Planted target 1 on both the single and repeated first-prime paths.
    for e in (1,4):
        n = 7**e * 17**2
        sig = geom(7,e)*geom(17,2)
        a = pow(n,-1,sig)
        b = (a*n-1)//sig
        while gcd(a*b,n)>1:
            a += sig
            b += n
        assert (7,e,17,2) in check(a,b,1,7,7)['hits']
    h = prod(p**e for p,e in CORE.items())
    s = prod(geom(p,e) for p,e in CORE.items())
    result=check(3*h,2*s,9,FIRST,LAST)
    expected=json.loads((Path(__file__).with_name('reference.json')).read_text())
    assert [result['first'],result['integer_slots'],result['second']] == [expected['counts'][k] for k in ('first_prime','second_integer_slots','second_primes')]
    assert result['singular']==[] and result['hits']==[]
    print(json.dumps(result,sort_keys=True))
