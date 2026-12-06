"""Targeted pilot for the first exceptional twin cofactor E=98, J=0."""
from math import prod,isqrt
from sympy import primerange,isprime,factorint
start,stop=32*98*4,1_000_000
twins=eligible=exact=0
for q in primerange(start,stop+1):
    r=q+2
    if not isprime(r):continue
    twins+=1
    P=2*(q+3)**2-1; N=7*P; K=2*r*r-7
    d=N;e=0
    while d%7==0:e+=1; d//=7
    if e%2:continue # v2(sigma(N))=1 forces even v7(N)
    eligible+=1
    f=factorint(N)
    assert prod(p**v for p,v in f.items())==N and all(isprime(p) for p in f)
    S=prod((p**(a+1)-1)//(p-1) for p,a in f.items())
    if S!=14*K:continue
    exact+=1
    C=N*q*r*r
    assert S*(q+1)*(r*r+r+1)==2*C+98
    bs=1
    for d in range(1,99):
        if C%d==0:bs|=bs<<d
    print('EXACT',q,C,dict(f),'weird',not (bs>>98&1),flush=True)
print('q range',start,stop,'twin pairs',twins,'parity-eligible',eligible,'exact',exact)
