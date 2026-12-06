"""Exact synthetic signed equations and independent high-spread polygon checks."""
from itertools import combinations,product
from math import gcd,isqrt
from pathlib import Path
import runpy


def P(u,a):return (u**(a+1)-1)//(u-1)


def arithmetic():
    primes=[p for p in range(5,100,2) if all(p%i for i in range(2,isqrt(p)+1))]
    count={-1:0,1:0}
    extra=floor_cases=0
    for (q,r),b,c,delta in product(combinations(primes,2),(2,4,6),(2,3,4,6),(-14,-6,-2,2,6,14)):
        Q=q**b
        V=Q*r**c
        Z=P(q,b)*P(r,c)-V
        g=gcd(4*Z,V)
        if delta%g:continue
        mod=V//g
        S=4*((delta//g)*pow(4*Z//g,-1,mod)%mod+mod)
        d=(S*Z-delta)//V
        A=(S+d)//2
        if S+d!=2*A or gcd(A,q*r)>1 or S>=2*A:continue
        B=A*Q
        d2=2*B-S*P(q,b)
        if d2<=0:continue
        assert S*P(q,b)*P(r,c)-2*B*r**c==delta
        j=2*B-r*d2
        if j<=0:continue
        assert j*P(r,c-1)==d2+delta
        assert j*r**c==S*P(q,b)+delta*(r-1)
        h=d*q-2*A
        K=2*A*(q-1)-h*r
        assert K>0 and Q*K==S*r+j*(q-1)
        assert K%q==2*A*(r-1)%q
        E=max(delta,0)
        if r**c>=4*A*q:
            assert Q*r**(c-1)<4*A*r**c+2*E*q
        m0=8 if E else 4
        assert Q*Q<=m0*B*r or Q*r**(2*c)<=16*B*B or Q*r**(2*c-2)<=16*E*E
        if not E and r%q==1:
            assert r**c<4*A or q*Q<4*A*r
            extra+=1
        if not E:
            assert (2*B)//d2==r
            floor_cases+=1
        count[1 if delta>0 else -1]+=1
    return count,extra,floor_cases


def envelope():
    here=Path(__file__).resolve().parent
    s=runpy.run_path(str(here.parent/'threehundredsixth'/'exact-three-polytope.py'))
    ac=(2,4,2)
    retained=[]
    # Register the closed high cell and the two R308 branches, then (1).
    for o in s['ORDERS']:
        for f in ((6,-4,0),(6,6,-4)):
            rows=s['chronological_rows'](ac,o)+[(3,1,-1),f,(3,-4,1),(-4,0,1)]
            v=list(s['actual_vertices'](rows))
            if any(z>4 for y,z in v):retained+=v
    assert max(y for y,z in retained)==Fraction(9,5)
    assert max(z for y,z in retained)==Fraction(9,2)
    return tuple(str(r) for r in (max(y for y,z in retained),max(z for y,z in retained)))


from fractions import Fraction
if __name__=='__main__':
    count,extra,floors=arithmetic()
    print('Formal signed cases by sign:',count,'negative conditional residue checks:',extra,'negative floor checks:',floors)
    print('Formal S not asserted to equal the actual divisor sum.')
    print('High profile exact maxima y,z:',envelope())
