"""Rational and polynomial certificates for the uniform mean test at all positive integer slopes."""
from fractions import Fraction as F
from itertools import product
from math import prod
from sympy import Poly,Rational,symbols


def grid(k,b):
    mean=k*b+F(k-1,2)
    return [mean+(2-F(2,k))*(i-F(k-1,2)) for i in range(k)]


def lower_q(b,pattern):
    return prod(max(b+1+i,3+2*i)**(1+e) for i,e in enumerate(pattern))


def direct_grid_test(k,b):
    factors=grid(k,b)
    iq=prod(1+1/(v+1)+1/(v+1)**2 for v in factors)
    return iq>(1+F(1,b))*(1+F(1,lower_q(b,[0]*k)))


def pattern_test(b,pattern):
    k=len(pattern)
    center=k*b+F(k-1,2)+F(sum(pattern),k)
    v=[center+2*(i-F(k-1,2)) for i in range(k)]
    iq=prod(1+1/p+e/p**2 for p,e in zip(v,pattern))
    return iq>(1+F(1,b))*(1+F(1,lower_q(b,pattern)))


def three():
    t=symbols('t')
    b=t+3
    low=[]
    for pat in product(range(2),repeat=3):
        if not any(pat):
            continue
        for small in (1,2):
            assert pattern_test(small,pat)
        v=[3*b+1+Rational(sum(pat),3)+2*(i-1) for i in range(3)]
        q=prod((b+i+1)**(1+e) for i,e in enumerate(pat))
        index_num=prod(p+1 if e==0 else p*p+p+1 for p,e in zip(v,pat))
        index_den=prod(p**(1+e) for p,e in zip(v,pat))
        coefficients=Poly(b*q*index_num-(b+1)*(q+1)*index_den,t).all_coeffs()
        assert min(coefficients)>0
        low.append(str(min(coefficients)))
    v=(3*b-1,3*b+1,3*b+3)
    assert Poly(b*prod(p+1 for p in v)-(b+1)*(prod(v)+1)-(5*b+2),t).is_zero
    return low


def main():
    assert F((2-F(2,4))**2-1)*F(4**2-1,12)==F(25,16)
    assert F(102**3,99**3-1)<F(6,5) and 4*(F(25,16)-F(6,5))>1
    assert (4*102)**3<101**4 and F(5,4)**3<101
    assert ((2-F(2,24))**2-1)*F(24**2-1,12)>126
    assert 8*24**3<3**21 and F(25,24)**3<3
    deferred=[(k,b) for k in range(4,24) for b in range(1,100) if not direct_grid_test(k,b)]
    assert deferred==[(4,b) for b in range(4,18)]
    for k,b in deferred:
        assert all(pattern_test(b,pat) for pat in product(range(2),repeat=k))
    print('Small (k,B) pairs checked:',20*99,'requiring sharper profiles:',len(deferred),'sharper profiles verified:',16*len(deferred))
    print('Minimum polynomial coefficients for the seven repeated-base profiles at k=3:',', '.join(three()))
    print('Squarefree k=3 lower-grid surplus: 5B+2.')
    # Actual countercontrol outside the hypothesis k>=3
    assert 2*24==3*(15+1) and 3+5<=4*2+1


if __name__=='__main__':
    main()
