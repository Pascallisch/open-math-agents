"""Solve the last two primes of the four-prime excess-six equation by the cheapest exact method."""
from math import gcd, isqrt, prod
from collections import Counter
from argparse import ArgumentParser
from pathlib import Path
import sys
from flint import fmpz

sys.path.insert(0, str(Path(__file__).resolve().parent))
def primes(lo,hi,width=200202):
    small=bytearray([1])*(isqrt(hi)+1)
    small[:2]=bytes(2)
    for p in range(2,isqrt(len(small))+1):
        if small[p]:small[p*p::p]=bytes(len(small[p*p::p]))
    ps=[i for i,v in enumerate(small) if v]
    for a in range(lo,hi+1,width):
        b=min(hi,a+width-1); available=bytearray([1])*(b-a+1)
        for p in ps:
            first=max(p*p,((a+p-1)//p)*p)
            if first<=b:available[first-a::p]=bytes((b-first)//p+1)
        start=(1-a)%6
        for i in range(start,b-a+1,6):
            if available[i]:yield a+i

def crt(x,m,y,n):
    """Intersect two residue classes, including non-coprime moduli."""
    g=gcd(m,n)
    if (x-y)%g:return None
    q=n//g
    return x+m*(((y-x)//g)*pow(m//g,-1,q)%q),m*q

A = 21_685_120
B = 21_686_049

def roots(a, b, q, counts, cap=1200):
    """All pairs of increasing integers r,s above q, both 1 modulo 6."""
    d = a-b
    if d <= 0 or gcd(a, b) != 1:
        return
    C = a*b-d
    low = max(q+1, b//d+1)
    low += (1-low)%6
    high = (b+isqrt(C-1))//d
    high -= (high-1)%6
    if high < low:
        return
    # a is odd; T=rs satisfies aT+1=0 mod 4b, T=1 mod 6.
    product = crt(-pow(a,-1,4*b)%(4*b), 4*b, 1, 6)
    sums = crt(pow(b,-1,d)-1, d, 2, 6)
    if product is None or sums is None:
        return
    t0, mt = product
    w0, mw = sums
    def extrema(r):
        num = b*(r+1)-1
        den = d*r-b
        return r + num//den, r*num//den
    wmin, tmin = extrema(high)
    w0 = wmin+(w0-wmin)%mw
    t0 = tmin+(t0-tmin)%mt
    def sizes(r):
        w, t = extrema(r)
        return max(0,(w-w0)//mw+1),max(0,(t-t0)//mt+1)
    width = (high-low)//6+1
    direct = 0
    while direct < width and direct < cap:
        nw, nt = sizes(low+6*direct)
        if min(nw,nt) <= max(2,direct):
            break
        direct = min(width,cap,2*direct+1)
    cut = low+6*direct
    if direct >= cap and cut <= high and min(sizes(cut)) > cap:
        fact = fmpz(C).factor()
        assert all(k.is_prime() and e > 0 for k,e in fact)
        assert prod(int(k)**e for k,e in fact) == C
        ds = [1]
        for k,e in fact:
            ds = [x*int(k)**j for x in ds for j in range(e+1)]
        counts['factorizations'] += 1
        counts['divisors'] += len(ds)
        for u in ds:
            if u*u >= C:
                continue
            r, rem = divmod(b+u,d)
            if rem or r<low or r%6!=1:
                continue
            s,rem = divmod(b+C//u,d)
            if rem == 0 and s%6==1:
                assert r<s and a*r*s+1==b*(r+1)*(s+1)
                yield r,s
        return
    counts['direct']+=direct
    for r in range(low,cut,6):
        s, rem = divmod(b*(r+1)-1,d*r-b)
        if rem == 0 and s>r and s%6==1:
            yield r,s
    if cut>high:
        return
    nw,nt=sizes(cut)
    if nw<nt:
        counts['sums']+=nw
        trials=((w,(b*(w+1)-1)//d) for w in range(w0,w0+nw*mw,mw))
    else:
        counts['products']+=nt
        trials=(((d*t+1)//b-1,t) for t in range(t0,t0+nt*mt,mt))
    for w,t in trials:
        disc = w*w-4*t
        if disc<=0: continue
        sq=isqrt(disc)
        if sq*sq!=disc or (w-sq)%2: continue
        r,s=(w-sq)//2,(w+sq)//2
        if cut<=r<=high and r%6==s%6==1:
            assert r<s and a*r*s+1==b*(r+1)*(s+1)
            yield r,s

def controls():
    p,q,r,s=7,19,31,43
    P=p*q*r*s; S=(p+1)*(q+1)*(r+1)*(s+1)
    alpha=pow(S,-1,P);beta=(alpha*S-1)//P
    for cap in (0,1,12,1200,10**6):
        assert (r,s) in list(roots(beta*p*q,alpha*(p+1)*(q+1),q,Counter(),cap))

def check(p,qlo,qhi,cap,window):
    z=A*(p+1);g=B*p-z
    assert p%6==1 and gcd(z,B*p)==1 and g>0
    low=max(qlo,p+1,z//g+1)
    # z(q+1)^3 > Bp q^3 implies gq < 3z+3z/q+z/q^2.
    high=min(qhi,(3*z+4*z//p)//g)
    stats=Counter()
    for lo in range(low,high+1,window):
        hi=min(high,lo+window-1)
        for q in primes(lo,hi):
            if z*(q+1)**3<=B*p*q**3:continue
            stats['q']+=1
            a=B*p*q
            b=z*(q+1)
            if gcd(a,b)!=1:continue
            stats['coprime']+=1
            for r,s in roots(a,b,q,stats,cap):
                print('integer solution',p,q,r,s,'both prime',fmpz(r).is_prime() and fmpz(s).is_prime(),flush=True)
                if fmpz(r).is_prime() and fmpz(s).is_prime():
                    raise ValueError(('witness',p,q,r,s))
        if window<10**8: print('complete q interval',p,lo,hi,dict(stats),flush=True)
    print('complete p',p,'q interval',low,high,dict(stats),flush=True)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    ap=ArgumentParser(description=__doc__)
    ap.add_argument('p_low',type=int);ap.add_argument('p_high',type=int)
    ap.add_argument('--q-low',type=int,default=0);ap.add_argument('--q-high',type=int,default=10**20)
    ap.add_argument('--cap',type=int,default=1200);ap.add_argument('--window',type=int,default=10**8)
    ap.add_argument('--descending',action='store_true')
    flags=ap.parse_args();controls()
    ps=list(primes(flags.p_low,flags.p_high))
    for p in reversed(ps) if flags.descending else ps:
        if gcd(A*(p+1),B*p)==1:
            check(p,flags.q_low,flags.q_high,flags.cap,flags.window)
