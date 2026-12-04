"""Test actual ternary-height subset sums, extremal holes and constructive certificates."""
from pathlib import Path
import runpy
from math import gcd
module=runpy.run_path(str(Path(__file__).with_name('divisor_certificate.py')))
represent=module['represent'];cantor=module['cantor']

def attained(rays,t):
    cap=3**t;mask=(1<<(cap+1))-1;s=1
    for i in range(t):
        for r in rays:s|=(s<<(r*3**i))&mask
    return s

def holes(a,end):
    out=set()
    k=0
    while 2*3**k<=end:
        C=cantor(k)
        if a==5:out.update((5*3**k-1)//2+4*x for x in C)
        else:
            for d in (2,5):out.update(d*3**k+8*x for x in C)
        k+=1
    return {x for x in out if x<=end}

for a in (5,7):
    t=10;cap=3**t
    s=attained((1,a),t)
    assert holes(a,cap-1)=={n for n in range(cap) if not s>>n&1}
    bands=0;largest=0
    for b in range(5,302,2):
        if b%3==0 or b==a:continue
        low=(5*b-9)//2 if a==5 else 3*b
        for t in (6,7,8):
            if low>3**t:continue
            A=attained((1,a),t)
            Aplus=A|(A<<b)
            if a==7:Aplus|=A<<(3*b)
            width=3**t-low+1
            assert (Aplus>>low)&((1<<width)-1)==(1<<width)-1
            bands+=1
    for j in range(2,10):
        if a==7 and j%2:continue
        M=3**j;b=M+2;n=(5*M-1)//2 if a==5 else 3*M-1
        if n>100000:continue
        t=1
        while 3**t<n:t+=1
        assert not attained((1,a,b),t)>>n&1
        largest=n
    print('a',a,'holes checked below',cap,'certified finite bands',bands,'largest adversarial target',largest)

tested=0;outside=0;max_target=0
for k in range(1,7):
    B=3**k;C=cantor(k)
    for plus in (False,True):
        a=B+2 if plus else B-2
        if a<3:continue
        M=B+1 if plus else B-1
        for b in (5,7,11,13,17,19,25,35,37,55,65,73,91,145):
            if b==a:continue
            g=gcd(b,M);classes={x%g for x in C}
            start=b*((B*B-1)//2)
            t=1
            while 3**t<start:t+=1
            for n in (*range(start,start+23),3**t,3**t+1,3**(t+1)-1,3**(t+1)):
                q=represent(k,plus,b,n)
                assert (q is not None)==(n%g in classes)
                if q is None:outside+=1;continue
                tested+=1;max_target=max(max_target,n)
print('integer decompositions verified',tested,'outside residue class',outside,'largest tested target',max_target)
