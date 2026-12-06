"""Reconstruct all emitted above-table intervals using independent integer formulas."""
from math import isqrt
from pathlib import Path

def sigma_square(m):
    s=1
    for p in range(3,isqrt(m)+1,2):
        if p*p>m:
            break
        a=0
        while m%p==0:
            m//=p
            a+=1
        if a:
            s*=(p**(2*a+1)-1)//(p-1)
    return s if m==1 else s*(1+m+m*m)

for case,expected in (('middle',6),('smallest',21)):
    rows=[]
    for word in Path(case+'-1e8.out').read_text().splitlines():
        assert not word.startswith(('OPEN','HIT')),word
        if not word.startswith('WIDE_DONE'):
            assert word.startswith('SUMMARY ') and all(k in word.split() for k in ('p_open=0','q_open=0','hits_or_controls=0'))
            continue
        cols=word.split()[1:]
        if case=='smallest':
            assert cols.pop(0)=='positive'
        m,p,lo,hi,visited=map(int,cols)
        s=sigma_square(m)
        T=2*m*m
        if case=='middle':
            S=s*(p+1)
            B2=T*p
            d=B2-S
            l=(max(p+2,B2//d+1))|1
            h=(4*S+d-1)//(2*d)
        else:
            d=T-s
            A=d*p-T
            X=p**3
            assert A>0
            l=(max(p+2,(s*p*X-s)//(A*X+s)+1))|1
            h=(2*s*p-1)//A
        assert (lo,hi)==(l,h)
        assert 0<=visited<=(hi-lo)//2+1
        rows.append((m,p))
    assert len(rows)==len(set(rows))==expected
    print(case,'all emitted wide interval endpoints verified:',len(rows))
