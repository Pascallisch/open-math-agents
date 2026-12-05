"""Exact formal high-seam controls, actual low repairs and folded hole spacing."""
from math import isqrt


def prime(x):
    return x>1 and all(x%d for d in range(2,isqrt(x)+1))


def sums(M):
    ds=[d for d in range(1,M) if M%d==0]
    A=1
    for d in ds:A |= A<<d
    return sum(ds),A


def high(m,p,q):
    assert m>=9 and m%2 and m<p<q and prime(p) and prime(q)
    r=p-m+1;S=2*m-2;L=p*(m-2)+S
    e=2*((m-1)*(p+1)-r*q)
    assert L<e<m*p and e>=q and (e-q)%p==m-1
    return e,r,L


for m,p,q in ((57,79,97),(343,397,1237),(357,521,563),(2053,2927,3433)):
    e,r,L=high(m,p,q)
    t=e-2*q
    assert 0<=t<=L and t%p!=m-1
    print('formal high seam',m,p,q,e,'repaired by q-row packet 2q; residual',t)

# A formal control for the old small-divisor argument, not a real M.
e,r,L=high(2053,2927,3433)
assert prime(2053) and 2053>2*r-1
print('the last formal control has no small divisor of m')

for M in (45,315,495,2205,6435,3375):
    s,A=sums(M)
    holes=[x for x in range(s+1) if not (A>>x&1)]
    assert all(y-x>=3 for x,y in zip(holes,holes[1:]))
    assert s%3==0 and all(A>>x&1 for x in range(0,s+1,3))
print('actual folded controls: all six preserve 3-lattice completeness and spacing')

for M,F in ((1485,39),(19305,39),(10125,120)):
    s,A=sums(M)
    assert (A>>F)&((1<<(s-2*F+1))-1)==(1<<(s-2*F+1))-1
print('three actual controls preserve the required fixed ordinary center')

M=315;m=105;s,A=sums(M)
for p,q in ((107,3691),(127,571)):
    e=2*((m-1)*(p+1)-(p-m+1)*q)
    assert 0<e<q and (e-m+1)%p==0
    k=(e-m+1)//p; c=3*k+1; d=3*(m-1)-p
    assert p*c+d==3*e and A>>c&1 and A>>d&1 and A>>(p-3)&1
    print('actual low repair',p,q,3*e,'=',p,'*',c,'+',d)
