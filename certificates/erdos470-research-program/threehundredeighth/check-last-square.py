"""Independent symbolic, exact integer and high-spread polytope controls."""
from itertools import combinations, product
from math import gcd, isqrt
from pathlib import Path
from fractions import Fraction
import runpy
from sympy import expand, symbols


def polynomial():
    S,Q,T,j,D,h=symbols('S Q T j D h')
    c=j+D
    V=S+Q*h-c*T
    F=S*S-c*T*S+j*j*T*T
    assert expand(V*V+c*T*V+j*j*T*T-F-Q*((2*S-c*T)*h+Q*h*h))==0
    assert expand((c*T)**2-4*j*j*T*T-(D-j)*(D+3*j)*T*T)==0


def geometric(p,b):return (p**(b+1)-1)//(p-1)


def arithmetic():
    P=[p for p in range(5,98,2) if all(p%d for d in range(2,isqrt(p)+1))]
    controls=nonzero=0
    for (q,r),b,c,D in product(combinations(P,2),(1,2,3,4,6,8),(2,4,6,8),(2,6,10,14,36)):
        Q=q**b
        V=Q*r**c
        prod_sigma=geometric(q,b)*geometric(r,c)
        k=prod_sigma-V
        g=gcd(4*k,V)
        if D%g:continue
        m=V//g
        S=4*((-D//g)*pow(4*k//g,-1,m)%m+m)
        d=(S*k+D)//V
        A=(S+d)//2
        if S+d!=2*A or gcd(A,q*r)>1:continue
        assert 2*A*V-S*prod_sigma==D
        T=q-1
        d2=2*A*Q-S*geometric(q,b)
        j=2*A*Q-d2*r
        h=(2*A-S)*q-2*A
        assert j*geometric(r,c-1)==d2-D
        assert j*geometric(r,c)+D*r==2*A*Q
        assert j*r**c==S*geometric(q,b)-D*(r-1)
        assert T*d2==S+Q*h
        F0=S**c-D*T*S**(c-1)+sum((-j*T)**i*S**(c-i) for i in range(1,c+1))
        assert F0%Q==0
        if r>D+1:assert j>0
        if j>0 and (j>=2*D or S>2*D*T):
            assert 0<F0<=(S+j*T)**c
            assert Q<=(4*A)**c or r**(c*c)<=(4*A)**c*q**(c*(b+1)-b)
            nonzero+=1
        if c==2 and (j>D or S>2*D*T):
            assert F0==S*S-(j+D)*T*S+j*j*T*T and 0<F0<=4*A*A+j*j*q*q
            assert Q<=8*A*A or r**4<=8*A*A*q**(b+2)
        controls+=1
    return controls,nonzero


def high_modes():
    here=Path(__file__).resolve().parent
    m=runpy.run_path(str(here.parent/'threehundredsixth'/'exact-three-polytope.py'))
    states={}
    for abc in product(range(2,19,2),repeat=3):
        if sum(abc)>18:continue
        v=set()
        for o in m['ORDERS']:v.update(m['actual_vertices'](m['chronological_rows'](abc,o)))
        if v:states[abc]=v
    high={a for a,v in states.items() if any(z>4 for y,z in v)}
    assert high=={(2,4,2),(2,6,2)}
    for b,expect in ((4,(Fraction(2),Fraction(1,2))),(6,(Fraction(6,5),Fraction(2)))):
        v=states[(2,b,2)]
        actual=(max(y for y,z in v),min(b*y-z for y,z in v))
        assert actual==expect
        print(f'(2,{b},2): maximum y {actual[0]}, minimum b*y-z {actual[1]}')


if __name__=='__main__':
    polynomial()
    count,nz=arithmetic()
    print('2 symbolic identities;',count,'formal exact controls,',nz,'nonzero certified controls')
    print('Formal S not asserted to equal the actual divisor sum.')
    high_modes()
