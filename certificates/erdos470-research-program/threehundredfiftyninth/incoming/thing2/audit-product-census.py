"""Independently count every empty product class at the weaker exact height."""
from hashlib import sha256
from json import loads
from pathlib import Path
from math import gcd,isqrt
here=Path(__file__).resolve().parent
F=3*10**32
for source in loads((here.parents[1]/'existence/two-q-window-census.json').read_text()):
    q=source['q']
    limit=source['rmax_integer']
    t0=597415*q
    s0=597312*(q+1)
    # odd-only sieve and exact upper bound for the third base.
    assert t0*limit**3<=s0*(limit+1)**3+1
    assert t0*(limit+1)**3>s0*(limit+2)**3+1
    P=bytearray(b'\1')*(limit//2+1)
    P[0]=0
    for i in range(3,isqrt(limit)+1,2):
        if P[i//2]: P[i*i//2::i]=bytes((len(P)-1-i*i//2)//i+1)
    suffix=2000 if q==5801 else 128
    omit=set(loads((here/f'q{q}-decoded'/f'split-{q}-actual-{suffix}.json').read_text()))
    active=sha256()
    empty=wide=full=covered=0
    widthmax=0
    for i in range(max(q//2+1,(s0//(t0-s0)+1)//2),len(P)):
        r=2*i+1
        if r>limit:break
        if not P[i] or 0 in ((r+1)%5,(r+1)%7,(r+1)%13): continue
        t,s=t0*r,s0*(r+1)
        if gcd(t,s)!=1: continue
        d=t-s
        if d<=0: continue
        K=t*s+d
        u=max(r+1,s//d+1)|1
        upper=(s-d+isqrt(K+d*d))//d
        upper-=(upper+1)%2
        if upper<u:continue
        def n(x):return x*(s*(x+1)+1)
        def den(x):return d*x-s
        def height(x):return 3*t*n(x)>F*den(x)
        if not height(u):continue
        if not height(upper):
            a,b=0,(upper-u)//2
            while b-a>1:
                m=(a+b)//2
                if height(u+2*m):a=m
                else:b=m
            upper=u+2*a
        active.update(f'{r}\n'.encode())
        full+=1
        widthmax=max(widthmax,(upper-u)//2+1)
        left=max(F//(3*t)+1,(n(upper)+den(upper)-1)//den(upper))
        right=n(u)//den(u)
        residue=pow(t,-1,4*s)
        first=left+(residue-left)%(4*s)
        if first>right:
            assert r not in omit
            empty+=1
        elif r in omit:covered+=1
        else:wide+=1
    assert active.hexdigest()==source['active_low_sha256']
    assert (full,empty,covered,wide)==((1185523,576148,1998,607377) if q==5801 else (158807,3133,128,155546))
    print(q,'active',full,'empty',empty,'factor',covered,'split',wide,'max raw odd u width',widthmax,'active-prime-hash',active.hexdigest(),flush=True)
