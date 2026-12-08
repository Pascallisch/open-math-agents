#!/usr/bin/env python3
"""Independent SymPy polynomial-division check, with fixed common cutoff 7000."""
from itertools import product
from math import ceil, floor, lcm
from sympy import Poly, QQ, symbols

L = symbols('L')
def ratio(shifts, states, high, upper):
    A=B=1
    for d,h in zip(shifts,states):
        p=3*L+d
        if upper and h==4:
            A*=p; B*=p-1
        else:
            A*=sum(p**i for i in range(h+1)); B*=p**h
    D=L*B-(L-1)*A
    if high:
        N=L*B
        if not upper:
            N=12*L**2*N-D
            D=12*L**2*D
    else:
        N=(L-1)*A-(0 if upper and 4 in states else L)
    return Poly(N,L,domain=QQ),Poly(D,L,domain=QQ)

def audit():
    count=0
    for d,high in product((-2,2),(False,True)):
        for cell in product(range(1,5),repeat=3):
            lines=[ratio((d,4,8),cell,high,x) for x in (False,True)]
            divs=[N.div(D) for N,D in lines]
            assert divs[0][0]==divs[1][0] and divs[0][1].LC()*divs[1][1].LC()>0
            Q=divs[0][0]
            K=lcm(*(int(x.q) for x in Q.all_coeffs()))
            B=7000
            for ((N,D),(_,R)) in zip(lines,divs):
                assert N==D*Q+R
                rr=R.all_coeffs(); dd=D.all_coeffs()
                assert abs(rr[0])*B**(len(rr)-1) > sum(abs(x)*B**(len(rr)-i-1) for i,x in enumerate(rr) if i)
                bottom=dd[0]*B**(len(dd)-1)+sum(min(0,x)*B**(len(dd)-i-1) for i,x in enumerate(dd) if i)
                top=sum(abs(x)*B**(len(rr)-i-1) for i,x in enumerate(rr))
                assert bottom>K*top
            at=[(N.eval(385)/D.eval(385)) for N,D in lines]
            assert at[0]<=at[1] and ceil(at[0])>floor(at[1])
            count+=1
    return count
if __name__=='__main__':
    assert audit()==256
    print('256 exact symbolic intervals verified at cutoff 7000')
