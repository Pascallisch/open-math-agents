"""Rebuild all reported wide q windows using independent integer formulas."""
from math import isqrt
from pathlib import Path
import sys

TOP=2**128-1
def sigma_square(m):
    s=1
    for p in range(3,isqrt(m)+1,2):
        if p*p>m:
            break
        a=0
        while m%p==0:
            m//=p
            a+=1
        if a:s*=(p**(2*a+1)-1)//(p-1)
    return s if m==1 else s*(m*m+m+1)

for mode in sys.argv[1:] or ['first','middle','last']:
    names={'first':'two-powered','middle':'middle-singleton','last':'singleton-last'}
    rows=[]
    for line in Path(names[mode]+'-1e8.out').read_text().splitlines():
        assert not line.startswith(('OPEN','HIT')),line
        if not line.startswith('WIDE_DONE '):
            assert line.startswith('SUMMARY ') and all(x in line.split() for x in ('p_open=0','q_open=0','hits_or_controls=0'))
            continue
        w=line.split()[1:]
        case='fixed'
        if mode!='first':
            case=w.pop(0)
        m,p,lo,hi,n=map(int,w)
        s=sigma_square(m)
        B2=2*m*m
        if mode=='first':
            B2*=p
            s*=p+1
            d=B2-s
            intervals=[(max(p+2,B2//d+1),(2*s+d-1)//d)]
        elif case=='positive':
            d=B2-s
            A=d*p-B2
            X=p**3
            assert A>0
            sp=s*p
            if sp*X<=TOP and A*X+s<=TOP:
                l=(sp*X-s)//(A*X+s)+1
            else:
                k=(s+X-1)//X
                l=(sp-k)//(A+k)+1
            h=(2*sp-1)//A if mode=='middle' else (4*sp+A-1)//(2*A)
            intervals=[(max(p+2,l),h)]
        else:
            A=B2-(B2-s)*p
            assert A>0
            intervals=[]
            X=p**3
            while A*X<s:
                D=(s-A*X)//(p-1)
                T=B2*X-D
                h=(2*T-1)//D if mode=='middle' else (4*T+D-1)//(2*D)
                intervals.append((max(p+2,T//D+1),h))
                X*=p*p
        assert (lo,hi) in [(l|1,h) for l,h in intervals],(mode,line,intervals)
        assert 0<=n<=(hi-lo)//2+1
        rows.append((m,p,lo,hi))
    assert len(rows)==len(set(rows))
    print(mode,'all wide intervals reconstructed:',len(rows))
