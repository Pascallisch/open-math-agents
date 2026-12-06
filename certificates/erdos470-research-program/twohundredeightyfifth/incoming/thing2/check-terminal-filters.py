"""Independent exact replay of the two mathematical rejection rules."""
from fractions import Fraction
from itertools import product
from math import gcd
from random import Random

moduli=(3,5,7,11,13,17,19,9,128)
heights=((1,2),(2,1),(1,4),(3,2),(2,3),(5,1))
rng=Random(470_285)
ptests=0
for m,(a,b) in product(moduli,heights):
    ell=3 if m==9 else 2 if m==128 else m
    U=[x for x in range(1,m) if gcd(x,m)==1]
    direct={(pow(p,a,m)*pow(q,b,m)%m,
              sum(p**j for j in range(a+1))*sum(q**j for j in range(b+1))%m)
             for p,q in product(U,U)}
    for _ in range(300):
        p,q=rng.choice(U)+m*rng.randint(100,1000), rng.choice(U)+m*rng.randint(100,1000)
        r=p**a*q**b
        k=sum(p**j for j in range(a+1))*sum(q**j for j in range(b+1))
        if gcd(r,k)!=1:continue
        t=pow(r,-1,k)+rng.randrange(1,1000000)*k
        s=(t*r-1)//k
        j=rng.randrange(4,32)
        # Select an arbitrary compatible subprogression through the true product.
        stride=s*rng.randrange(1,10)
        if r-j*stride<=0:stride=s;j=min(j,(r-1)//s)
        start=r-j*stride
        assert start>0 and (t*start-1)%s==0
        x,y=start%m,((t*start-1)//s)%m
        dx,dy=stride%m,(t*stride//s)%m
        reconstructed=((x+j*dx)%m,(y+j*dy)%m)
        assert reconstructed==(r%m,k%m) and reconstructed in direct
        if m not in (3,9,128) and t%m==0:assert reconstructed[1]!=0
        ptests+=1
print('Paired progression tests with exact planted solutions:',ptests)

def fail_float(T,S,q):
    fq=float(q)
    Q=fq*fq
    G=Q+fq+1
    if not (G.is_integer() and abs(G)<=2**53-1):return False
    x=2*float(T)*Q;y=float(S)*G;den=x-y;err=(x+y)*2**-45
    if not den>2*err:return False
    r=(y+6)/den; rad=r*(4*err/den+2**-43)
    return 1<=r<2**46 and rad<.49 and abs(r-round(r))>rad

exact=near=reject=0
for _ in range(25000):
    q=rng.choice((rng.randrange(7,10000),rng.randrange(10**6,10**8),rng.randrange(10**8,10**9)))|1
    r=rng.choice((rng.randrange(1,q),rng.randrange(10**8,2**45)))|1
    Q=q*q
    G=Q+q+1
    A=2*Q*r;B=G*(r+1);g=gcd(A,B)
    if 6%g:continue
    k=B//g
    T=(pow(A//g,-1,k)*(6//g))%k+k*10**rng.randrange(0,140)
    S=(A*T-6)//B
    assert S>0 and (S*G+6)==(2*T*Q-S*G)*r
    assert not fail_float(T,S,q)
    exact+=1
    for U in (S+1,S-1,S-S//17):
        D=2*T*Q-U*G
        if U<=0 or D<=0:continue
        z=Fraction(U*G+6,D)
        failed=fail_float(T,U,q)
        if failed:assert z.denominator!=1
        near+=1;reject+=failed
assert exact>10000 and reject>1000
print('Floating certified rejections:',reject,'among',near,'near controls; planted integer quotients retained:',exact)
