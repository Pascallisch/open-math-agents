"""Check genuine boundary prime pairs and reject their cores, using only standard Python."""
from fractions import Fraction as Q
from functools import cache
from math import gcd, isqrt, prod
from pathlib import Path
import json

C = json.loads(Path(__file__).with_name('prime-controls.json').read_text())

@cache
def prime(n):
    assert n>=2
    if n<1000:
        assert all(n%a for a in range(2,isqrt(n)+1))
        return
    row = C[str(n)]
    assert len({r for r,a,w in row})==len(row)
    F=prod(r**a for r,a,w in row)
    assert (n-1)%F==0 and F*F>n
    for r,a,w in row:
        assert 2<=r<n and a>=1 and 1<w<n
        prime(r)
        assert pow(w,n-1,n)==1
        assert gcd(pow(w,(n-1)//r,n)-1,n)==1

forms=(
    (125,(125,1350,6360,17007,27890,28110,16180,4075)),
    (625,(625,9000,57975,219765,540351,893175,992130,714015,302175,56125)),
    (25,(125,1350,6235,16107,25270,24135,12955,3025)),
)

def value(t,form):
    d,C=form
    a=0
    for c in C:
        a=a*t+c
    y=a/d
    assert y.denominator==1
    return y.numerator

for t,r,a in ((Q(103860),409,1),(Q(84882,5),0,0),(Q(334482,5),7,1)):
    p,q,H=(value(t,f) for f in forms)
    prime(p)
    prime(q)
    assert 5<p<q and gcd(p*q,H)==1 and gcd(p*q*H,30)==1
    assert (2*H-10)*(p*p+p+1)*(q+1)-2*H*p*p*q==6
    if r:
        prime(r)
        assert H%r**a==0 and H%r**(a+1)
        block=(r**(a+1)-1)//(r-1)
        rem=(2*H-10)%block
        assert rem
        reason=f'exact prime-power factor {r}^{a} forces {block} | sigma(H), rejected by remainder {rem}'
    else:
        assert all(H%d for d in range(2,1001))
        assert Q(1001,1000)**H.bit_length() < Q(2*H-10,H)
        reason='all prime factors above 1000; rational saturation bound excludes the target index'
    print(f't={t}: p={p}, q={q} rigorously prime; H={H}; {reason}.')
