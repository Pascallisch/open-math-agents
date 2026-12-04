"""Independent prime-prefix reconstruction and logarithmic zero-rectangle replay."""
from collections import Counter
from itertools import combinations
from math import gcd,isqrt,prod
from pathlib import Path
import hashlib,json

ROOT=Path(__file__).resolve().parent
def initial():
    states={}
    A=json.loads((ROOT/'second-local-closure.json').read_text());B=json.loads((ROOT/'second-branch-29-967-4.json').read_text())
    sets=[set(c['result']['forced']) for r in A for c in r['rows'] if c['result']['status']=='viable']
    sets.extend(set(z['forced']) for r in B for c in r['cases'] for z in c['unresolved'])
    for f in sets:
        h=prod(f);s=prod(p+1 for p in f)
        if s<2*h:states[h]=s
    primes=[]
    for n in range(3,100001,2):
        if n%3==0 and n!=3:continue
        if all(n%j for j in range(3,isqrt(n)+1,2)):primes.append(n)
    for first in (3,5,7,11,13,17):
        candidates=tuple(p for p in primes if p>first and (p+1)%first)
        for skipped in [()]+list(combinations(range(15),1))+list(combinations(range(13),2)):
            h=first;s=first+1;rank=1
            for i,p in enumerate(candidates):
                if i in skipped or not s%p or gcd(p+1,h)!=1:continue
                if s+s*p>=2*h*p:continue
                h*=p;s*=p+1;rank+=1
                assert h not in states or states[h]==s
                states[h]=s
                if rank==128:break
    return states
def rectangle(h,s,W):
    d=2*h-s
    lo=max(3,1+s//d)
    hi=1+(s+isqrt(s*s+d*(s+2*W)))//d
    # The final-prime bound is largest at the left endpoint. Allow the other
    # prime to be as large as hi independently, for a looser product bound.
    qu=(s*(lo+1)+2*W)//(d*lo-s)
    return lo*(lo+1),hi*qu
def floor_recursive(n,a,b,m):
    if n<=0:return 0
    aa,a=divmod(a,m);bb,b=divmod(b,m)
    base=aa*n*(n-1)//2+bb*n
    if not a:return base
    y=(a*(n-1)+b)//m
    if not y:return base
    return base+n*y-floor_recursive(y,m,m+a-1-b,a)
def close(h,s,st):
    D=2*h-s;lo=1+s//D;hi=(4*h-1)//D
    if hi<lo:return []
    qhi=(s*(lo+1)-2)//(D*lo-s)
    lower=lo*(lo+1);upper=hi*qhi;m=s//2
    r=pow(-h,-1,m)
    found=[]
    for T in range(lower+(r-lower)%m,upper+1,m):
        st['two_prime_products']+=1
        k,rem=divmod(D*T+2,s)
        if rem:continue
        y=k-1
        if y<2 or y*y<4*T:continue
        z=isqrt(y*y-4*T)
        if z*z==y*y-4*T and (y-z)%2==0:
            p,q=(y-z)//2,(y+z)//2
            if 1<p<q and p%2 and q%2 and gcd(T,h)==1 and s*(p+1)*(q+1)==2*h*T+2:found.append((p,q))
    return found
def main():
    d=initial();st=Counter();d0=hashlib.sha256();d1=hashlib.sha256();d2=hashlib.sha256();W=2**40
    assert close(557,1032,Counter())==[(23,29)]
    for h,s in sorted(d.items()):
        assert s<2*h and gcd(h,s)==1
        key=f'{h} {s}\n'.encode();d0.update(key)
        actual=close(h,s,st)
        if actual:raise RuntimeError((h,s,actual))
        if h.bit_length()<140:continue
        st['triple_prefixes']+=1;d1.update(key)
        L,U=rectangle(h,s,W);d2.update(f'{h} {s} {L} {U} {W}\n'.encode())
        n=max(0,U-L+1);m=s//2;a=h%m;b=(a*L)%m
        hits=floor_recursive(n,a,b+m-1,m)-floor_recursive(n,a,b+m-W-1,m)
        if hits:raise RuntimeError(('conservative rectangle has extra residues',h,s,L,U,hits))
    print(json.dumps(dict(prefixes=len(d),counts=st,ordered_prefix_sha256=d0.hexdigest(),triple_prefix_sha256=d1.hexdigest(),triple_rectangle_sha256=d2.hexdigest())))
if __name__=='__main__':main()
