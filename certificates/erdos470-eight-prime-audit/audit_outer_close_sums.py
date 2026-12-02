"""Independent sum-class replay of the close-triple terminal equations."""
from collections import Counter
from math import gcd, isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from close_seed_profile import M,S,HIGH,small_prime_table,small_x_cases

PATTERNS=[(2,6,(5,29),-2),(4,6,(1,25),2),(4,10,(1,25),2),(6,10,(1,25),2)]

def equation(x,a,b,E,st):
    m=M*x*(x+a)*(x+b); sigma=S*(1+x)*(1+x+a)*(1+x+b);D=2*m-sigma
    # Since the two variables are odd, wt is odd as well.
    common=gcd(sigma,2*D)
    if (E+D-sigma)%common:return
    modulus=2*D//common
    residue=(E+D-sigma)//common*pow(sigma//common,-1,modulus)%modulus
    left=max(x+b+1,sigma//D+1)
    right=(sigma+isqrt(sigma*(sigma+D)-D*E))//D
    floor=2*left+1
    lower=floor+(residue-floor)%modulus
    j=left
    while j<=right:
        denom=D*j-sigma;num=sigma*(j+1)-E
        upper=j+num//denom
        if upper<lower:return
        if (upper-lower)//modulus<50:
            for u in range(lower,upper+1,modulus):
                h,rem=divmod(sigma*(u+1)-E,D)
                assert not rem
                disc=u*u-4*h
                if disc>=0 and isqrt(disc)**2==disc and (u-isqrt(disc))%2==0:
                    y=(u-isqrt(disc))//2
                    assert not j<=y<=right,(x,a,b,E,y,u-y)
                st['discriminants']+=1
            return
        t,rem=divmod(num,denom)
        assert rem or t<=j,(x,a,b,E,j,t)
        j+=1;st['divisions']+=1
        if j-left>200000:
            st['hard']+=1;print('isolated',x,a,b,E,flush=True);return

def main():
    st=Counter();mem=1<<19;start=M+2000
    bases=small_prime_table(isqrt(HIGH+24))
    for a in range(2,24,2):
        for b in range(a+2,25,2):
            for x,es in small_x_cases(a,b):
                for e in es:st['buffer']+=1;equation(x,a,b,e,st)
    for first in range(start,HIGH+1,2*mem):
        n=min(mem,(HIGH-first)//2+1);size=n+5
        flags=bytearray(b'\1')*size
        for p in bases:
            lo=(-first*pow(2,-1,p))%p
            flags[lo::p]=bytes((size-lo-1)//p+1) if lo<size else b''
        # Visit precisely the permitted start residues, independent of
        # the shifted full-array intersections in the main verifier.
        for a,b,rs,k in PATTERNS:
            for r in rs:
                lo=(r-first)%36//2
                lane=flags[lo:n:18];i=lane.find(b'\1')
                while i>=0:
                    j=lo+18*i
                    if flags[j+a//2] and flags[j+b//2]:
                        x=first+2*j;st['general']+=1
                        equation(x,a,b,M+x+k,st)
                    i=lane.find(b'\1',i+1)
    print(st,flush=True)
    assert st['general']==287563 and st['buffer']==1 and not st['hard']

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()
