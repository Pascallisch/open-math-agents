"""Test square exterior blocks by necessary local conditions on the smooth squarefree kernel."""
from collections import Counter
from itertools import product
from math import prod, gcd, isqrt
from pathlib import Path
import runpy
here=Path(__file__).resolve().parent
source=here/'unrestricted_boxes_frontier.py'
if not source.is_file():
    source=here.parent/'ninetyninth/unrestricted_boxes_frontier.py'
cover=runpy.run_path(str(source))['cover']

def vp2(x):
    return (x&-x).bit_length()-1

def factors(n):
    fs=set()
    for r in range(2,isqrt(n)+1):
        if n%r==0:
            fs.add(r)
            while n%r==0:n//=r
        if r*r>n:break
    if n>1:fs.add(n)
    return fs

def exponent(p,x):
    e=0
    while x>1:
        assert x%p==0
        e+=1;x//=p
    return e

def scan(E):
    visited,boxes=cover(E)
    valid=set();all_cases=set();dead=Counter()
    for _,_,_,_,fixed,left in boxes:
        base=[(r,exponent(r,x)) for r,x in fixed if x>1]
        sup=tuple(sorted([r for r,e in base]+[r for r,x in left]))
        for signs in product(range(2),repeat=len(left)):
            odd_fixed=[r for r,e in base if e%2]
            odd_free=[r for (r,x),s in zip(left,signs) if s]
            d=prod(odd_fixed+odd_free)
            all_cases.add((sup,d))
            sig_fixed=prod((r**(e+1)-1)//(r-1) for r,e in base)
            forced=sig_fixed*prod(r+1 for r in odd_free)
            floor=prod(x for r,x in fixed)*prod(x*(r if exponent(r,x)%2!=sign else 1) for (r,x),sign in zip(left,signs))
            common=gcd(2*floor,forced)
            if E%common:
                dead['gcd']+=1;continue
            reduced=forced//common
            # On dividing 2*floor*z^2 = -E (mod forced) by common,
            # the new coefficient is invertible modulo the reduced modulus.
            # The completion z is always odd.
            if (2*floor//common + E//common)%gcd(8,reduced):
                dead['two-reduced']+=1;continue
            # x^2 = 1 mod 8 for odd x. Thus 2*d*x^2+E is fixed modulo 16.
            if (2*d+E)%gcd(16,forced):
                dead['two']+=1;continue
            # If no odd free exponent occurs, the 2-valuation is exact.
            if not odd_free and (2*d+E)%16 and vp2(forced)!=vp2(2*d+E):
                dead['two-exact']+=1;continue
            # N=d*x^2. A forced odd prime dividing sigma(N) must allow the square.
            bad=False
            for r in sorted(factors(forced)):
                if r==2:continue
                if d%r==0:
                    if E%r:bad=True;break
                elif E%r and pow(-2*d*E%r,(r-1)//2,r)!=1:
                    bad=True;break
            for r in sorted(factors(reduced)):
                if r==2:continue
                val=-2*floor//common*(E//common)
                v=0
                while val%r==0:val//=r;v+=1
                if reduced%r**(v+1)==0 and (v%2 or pow(val%r,(r-1)//2,r)!=1):
                    bad=True;break
            if bad:
                dead['odd']+=1;continue
            valid.add((sup,d))
    print('E',E,'all support/kernel pairs',len(all_cases),'survivors',len(valid),'low-level rejections',dict(dead))
    print('possible kernels by surviving support')
    for sup in sorted(set(s for s,d in valid)):
        print(sup,sorted(d for s,d in valid if s==sup))
    print('removed supports',sorted(set(s for s,d in all_cases)-set(s for s,d in valid)))
if __name__=='__main__':
    for e in (6,10,18):scan(e)
