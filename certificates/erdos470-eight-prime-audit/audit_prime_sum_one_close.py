"""Independent monotone product projection for exactly one additional small prime."""
from collections import Counter
from itertools import combinations
from math import gcd, isqrt
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from prime_sum_three_close import M, S, odd_block, odd_factors


def check_equation(a,z,t,q,counts):
    e = M+a
    u = M*z*t
    s = S*(z+1)*(t+1)
    d = 2*u-s
    counts['patterns'] += 1
    g = gcd(2*u,8*s)
    if e%g:
        return
    counts['gcd'] += 1
    lower = max(M-4,e//3+1,q-(S-23))
    upper = (q-1)//2
    if lower>upper:
        return
    lo,hi = lower*(q-lower),upper*(q-upper)
    c = s*(q+1)
    assert 0 < d*hi <= 2*c and c>e
    if d*hi<=c:
        return
    if d*lo<=c:
        for x in range(lower,upper+1):
            p = x*(q-x)
            if d*p>c:
                w,rem = divmod(s*(p+q+1)-e,d*p-c)
                assert rem or w<=e
        return
    # H(p)=p(s*p+c-e)/(d*p-c) is strictly decreasing here.
    high = lo*(s*lo+c-e)//(d*lo-c)
    low = max((hi*(s*hi+c-e)+d*hi-c-1)//(d*hi-c),lo*(e+1))
    if low>high:
        return
    step = 8*s//g
    h = low+((-e//g)*pow(2*u//g,-1,step)-low)%step
    while h<=high:
        counts['products'] += 1
        b,rem = divmod(d*h+e,s)
        assert not rem
        b -= q+1
        disc = b*b-4*(q+1)*h
        if disc>=0 and isqrt(disc)**2==disc:
            r = isqrt(disc)
            for num in (b-r,b+r):
                w,rem = divmod(num,2*(q+1))
                if rem or w<=e or h%w:
                    continue
                p = h//w
                if not lo<=p<=hi:
                    continue
                xy = q*q-4*p
                assert xy<0 or isqrt(xy)**2!=xy, (a,z,t,q,w,p)
        h += step


def check(gap=None):
    start,stop = 2*M+17,3*991200103-1-M
    if gap is not None:
        stop = min(stop,start+gap)
    block = 1<<18
    factors = odd_factors(isqrt(stop+8))
    counts = Counter()
    for a0 in range(start,stop+1,2*block):
        count = min(block,(stop-a0)//2+1)
        primes = odd_block(a0-2,count+5,factors)
        # Filter all primes and both possible E classes before individual enumeration.
        choices = {j:primes>>(4*(j+2)) for j in (-2,2,4,8)}
        pattern = bytes(int((M+a0+2*i)%36 in (6,30)) for i in range(18))
        mask = int.from_bytes((pattern*((count+17)//18))[:count],'little')
        for i,j in combinations(choices,2):
            data = (mask & choices[i] & choices[j]).to_bytes(count,'little')
            k = data.find(b'\1')
            while k>=0:
                a = a0+2*k
                for q in (a+1,a+3,a+5):
                    check_equation(a,a+i,a+j,q,counts)
                k = data.find(b'\1',k+1)
    print('upper a',stop,dict(counts),flush=True)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    check(int(sys.argv[1]) if len(sys.argv)>1 else None)
