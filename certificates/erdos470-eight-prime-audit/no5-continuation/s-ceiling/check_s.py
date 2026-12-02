"""Two independent large-s checks, using different q bounds and terminal algorithms."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from math import gcd,isqrt,prod
A=16588800
B=16588957

def primes_through(limit):
    flags = bytearray([1]) * (limit + 1)
    flags[:2] = bytes(2)
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            flags[p*p::p] = bytes((limit-p*p)//p + 1)
    return [p for p, flag in enumerate(flags) if flag]


def prime_interval(lower, upper, base_primes):
    first = lower | 1
    if first > upper:
        return []
    flags = bytearray([1]) * ((upper-first)//2 + 1)
    for p in base_primes:
        if p == 2:
            continue
        if p*p > upper:
            break
        v = max(p*p, -(-first//p)*p)
        if v % 2 == 0:
            v += p
        if v <= upper:
            j = (v-first)//2
            flags[j::p] = bytes((len(flags)-1-j)//p + 1)
    return [first+2*j for j, flag in enumerate(flags) if flag]


def q_bounds(p):
    h, c = A*(p+1), B*p
    lower = max(p, h//(c-h)) + 1
    lo, hi = 1, lower
    while h*(hi+1)**3 > c*hi**3:
        hi *= 2
    while lo < hi:
        mid = (lo+hi+1)//2
        if h*(mid+1)**3 > c*mid**3:
            lo = mid
        else:
            hi = mid-1
    assert h*(lo+1)**3 > c*lo**3 and h*(lo+2)**3 <= c*(lo+1)**3
    return lower, lo



def opposite_sieve(lo,hi,small):
    keep=bytearray([1])*(hi-lo+1)
    for t in small:
        if t*t>hi:break
        j=max(t*t,(lo+t-1)//t*t)
        if j<=hi:keep[j-lo::t]=bytes((hi-j)//t+1)
    for j,ok in enumerate(keep):
        if ok:yield lo+j

def direct(q,b,d,S,count):
    K=b*(b+d)-d
    if gcd(b,d)>1:return
    assert d*S>b
    upper=min(isqrt(K-1),K//(d*S-b))
    j=max(1,d*(q+1)-b)
    first=j+(d-b-j)%(2*d)
    if first>upper:return
    count['terminal pairs']+=1
    for x in range(first,upper+1,2*d):
        count['x divisions']+=1
        if K%x:continue
        y=K//x
        if (y+b)%d:continue
        r,s=(x+b)//d,(y+b)//d
        if q<r<s and s>=S and r%2 and s%2:yield r,s

def factor(q,b,d,S,count):
    from flint import fmpz
    K=b*(b+d)-d
    if gcd(b,d)>1:return
    r=max(q+1,b//d+1)|1
    x=d*r-b
    if x*x>=K or b*(r+1)-1<S*x:return
    f=fmpz(K).factor()
    assert prod(int(t)**e for t,e in f)==K and all(t.is_prime() and e>0 for t,e in f)
    ds=[1]
    for t,e in f:ds=[v*int(t)**i for v in ds for i in range(e+1)]
    count['terminal pairs']+=1;count['divisors']+=len(ds)
    for w in ds:
        if w*w>=K or (b+w)%d or (b+K//w)%d:continue
        r,s=(w+b)//d,(K//w+b)//d
        if q<r<s and s>=S and r%2 and s%2:yield r,s

def run(e,method):
    S=10**e;ps=primes_through(500000);small=primes_through(80000);ct=Counter()
    fun=direct if method=='direct' else factor
    assert A//(B-A)==105661 and not any(105661<p<105667 for p in ps) and A*500001**4<B*500000**4
    assert list(fun(3,62,23,7,Counter()))==[(5,7)] and list(fun(3,62,23,8,Counter()))==[]
    for p in ps:
        if p<105667 or gcd(B,p+1)>1:continue
        h=A*(p+1);g=B*p-h
        if method=='direct':
            lo=max(p,h//g)+1;hi=(3*h+4*h//p)//g
            if lo>hi:continue
            big=h*(hi+1);assert big<S
            cap=big*(big+1)//(S+1-big);hi=min(hi,(cap+h)//g)
            intervals=[(lo,hi)] if lo<=hi else []
        else:
            lo,hi=q_bounds(p);w=1;intervals=[]
            while lo<=hi:
                u=min(hi,lo+w-1);z=Fraction(h*(lo+1),g*lo-h)
                if z+h*(u+1)*(z+1)>=S:intervals.append((lo,u))
                lo=u+1;w*=2
        if intervals:ct['first primes']+=1
        for lo,hi in intervals:
            assert isqrt(hi)<80000
            ct['q windows']+=1;ct['q integers']+=hi-lo+1
            for l in range(lo,hi+1,70000):
                u=min(hi,l+69999)
                iterq=opposite_sieve(l,u,small) if method=='direct' else prime_interval(l,u,small)
                for q in iterq:
                    if gcd(B,q+1)>1:continue
                    ct['admissible pairs']+=1;b=h*(q+1);d=g*q-h
                    for r,s in fun(q,b,d,S,ct):
                        raise RuntimeError(('ordered odd roots',p,q,r,s))
    print(method,'s less than',S,dict(ct),'ordered odd completions 0',flush=True)
if __name__=='__main__':
    assert __debug__
    a=ArgumentParser(description=__doc__);a.add_argument('e',type=int);a.add_argument('method',choices=['direct','factors']);x=a.parse_args();assert x.e>=30;run(x.e,x.method)
