#!/usr/bin/env python3
from math import gcd

def block(p,e): return sum(p**i for i in range(e+1))
for p,a,q,b in ((11,2,13,4),(7,2,409,2),(3,2,7,3)):
    n=p**a*q**b
    s=block(p,a)*block(q,b)
    assert gcd(s,n)==1
    A=(157*pow(s,-1,n))%n+n
    B=(A*s-157)//n
    assert A*s==B*n+157 and gcd(A,p*q)==1
    assert (A*(1+p)*block(q,b)-157)%(p*p)==0
    assert (A*(1+q)*block(p,a)-157)%(q*q)==0
    x=(1+157*(p-1)*pow(A,-1,q*q)*(1-q))%(q*q)
    assert pow(p,a+1,q*q)==x
    if (q-1)%p:
        y=(1+157*(q-1)*pow(A,-1,p*p)*(1-p))%(p*p)
        assert pow(q,b+1,p*p)==y
        branch='unit'
    else:
        assert (A*((b+1)+(q-1)*b*(b+1)//2)-157*(1-p))%(p*p)==0
        branch='nonunit'
    print(f'planted {p}^{a} {q}^{b}: {branch} p-side, both divisibilities pass')
