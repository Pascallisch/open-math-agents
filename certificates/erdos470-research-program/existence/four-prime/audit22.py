"""Independent support-first proof checker for the four-prime E=22 case."""
from fractions import Fraction
from itertools import combinations
from math import gcd, isqrt, lcm, prod
import json


def sieve(n):
    tags = bytearray(b'\1') * (n + 1)
    tags[:2] = b'\0\0'
    for p in range(2, isqrt(n)+1):
        if tags[p]:
            tags[p*p::p] = bytes((n-p*p)//p+1)
    return [i for i in range(2,n+1) if tags[i]]


def axis(base, cap):
    n = base * base
    e = 1
    while n <= cap:
        if (base == 3 and e % 4 != 3) or (base == 5 and not e % 2):
            yield n
        e += 1
        n *= base


def terminal_bound(P,S):
    k = 15*S-16*P
    assert k != 0
    if k < 0:
        return (15*S-1) // (-k)
    best = Fraction(0)
    for f,u in ((3,5),(5,3)):
        for x in axis(f, (30*S-1)//k):
            m = P*x//f
            t = S*(x-1)//(f-1)
            if 22 % gcd(m,t):
                continue
            d = u*t - 2*(u-1)*m
            assert d != 0
            if d < 0:
                best = max(best,Fraction(u*t,(u-1)*m))
            else:
                z = max(axis(u,(u*t-1)//d),default=0)
                if z:
                    best=max(best,Fraction(u*t*(z-1),(u-1)*m*z))
    return best.numerator//(2*best.denominator-best.numerator)


def ispower(n,base):
    if n < base*base:
        return False
    while n%base==0:
        n//=base
    return n==1


def solve(P,S,E):
    c=15*S
    k=c-16*P
    if k<=0:
        return 0,[]
    D=c*c-k*(c-120*E)
    assert D>0
    upper=(c+isqrt(D))//k
    divisions=0
    roots=set()
    for f,u in ((3,5),(5,3)):
        for x in axis(f,upper):
            d = k*x-c
            if d<=0:
                continue
            y,rem=divmod(c*(x-1)+120*E,d)
            divisions+=1
            if not rem and ispower(y,u):
                X,Y=(x,y) if f==3 else (y,x)
                roots.add((X,Y))
    return divisions,sorted(roots)


def main():
    ds=range(1,23,2)
    reps=[v for k in (2,4) for v in combinations(ds,k) if sum(v)==22]
    obstructions={lcm(*v) for v in reps}
    antichain=sorted(n for n in obstructions if all(n==m or n%m for m in obstructions))
    assert antichain==[21,57,85,117,195]
    # First two distinct permitted primes are at least 31 and 37.
    l=15*32*38
    d=16*31*37
    pcap=1
    while l*(pcap+1)**2>d*pcap**2:
        pcap+=1
    primes=[p for p in sieve(pcap) if p>22 and p%3==1 and (p+1)%5]
    caps={}
    for tr in combinations(primes,3):
        P=prod(tr); S=prod(v+1 for v in tr)
        if 22 % gcd(15*P,S) or 15*S*(tr[-1]+1)<=16*P*tr[-1]:
            continue
        caps[tr]=terminal_bound(P,S)
    qs=sieve(max(caps.values()))
    supports=divisions=0
    hits=[]
    for tr,cap in caps.items():
        P=prod(tr);S=prod(v+1 for v in tr)
        for q in qs:
            if q>cap:
                break
            if q<=tr[-1] or q%3!=1 or 22%gcd(15*P*q,S*(q+1)):
                continue
            supports+=1
            n,roots=solve(P*q,S*(q+1),22)
            divisions+=n
            if roots:
                hits.append([tr,q,roots])
    # Plant actual finite-exponent excess for a support satisfying independent seed conditions.
    tr=(31,37,43,97); P=prod(tr);S=prod(q+1 for q in tr)
    X,Y=3**11,5**9
    E=S*((X-1)//2)*((Y-1)//4)-2*(X//3)*(Y//5)*P
    assert E>0 and (X,Y) in solve(P,S,E)[1]
    print(json.dumps(dict(antichain=antichain,third_prime_cap=pcap-1,triples=len(caps),max_q=max(caps.values()),sum_bounds=sum(caps.values()),supports=supports,divisions=divisions,hits=hits,control=[X,Y,E])))

if __name__=='__main__':
    main()
