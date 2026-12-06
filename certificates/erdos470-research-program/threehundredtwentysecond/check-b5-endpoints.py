"""Exact independent reconstruction of all three skipped b=5 intervals."""
from math import gcd,isqrt,prod
from itertools import combinations

H0=3*10**32
rows=[
    (107,3761,828557,21314937681,21571496809),
    (107,3797,268297,122559250389,131555872075),
    (107,3803,241393,266131361165,312543257576),
]

def isprime64(n):
    assert 1 < n < 2**64
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n % p == 0:
            return n == p
    z=n-1
    while z % 2 == 0:
        z//=2
    for a in (2,325,9375,28178,450775,9780504,1795265022):
        if a % n == 0:
            continue
        t=z
        v=pow(a,t,n)
        if v == 1:
            continue
        while t<n-1 and v!=n-1:
            v=v*v%n
            t*=2
        if t == n-1:
            return False
    return True

for i,(p,q,r,lo0,hi0) in enumerate(rows):
    P,Q=prod((p,q,r)),prod(t+1 for t in (p,q,r))
    x=13**10
    M,S=105*P*x,(208*x-16)*Q
    d=2*M-S
    assert gcd(S,d)==6 and d>0
    U,A=104*Q,105*P-104*Q
    assert A>0
    lo=S//d+1
    # Already larger than the next eligible prime; scan a smaller certified successor.
    z=r+2
    while not (isprime64(z) and all((z+1)%t for t in (5,7,13))):
        z+=2
    assert z<lo
    hi=min((U-1)//A,(S+isqrt(S*S+d*(S+6)))//d)
    def high(u):
        return M*u*(S*(u+1)+6)>H0*(d*u-S)
    assert high(lo) and lo<=hi
    if not high(hi):
        a,b=lo,hi
        while b-a>1:
            t=(a+b)//2
            if high(t):
                a=t
            else:
                b=t
        hi=a
    assert (lo,hi)==(lo0,hi0)
    print('verified branch window',p,q,r,lo,hi)
    if i!=2:
        w=510510
        wheel=[j for j in range(w) if gcd(j,w)==1 and gcd(j+1,455)==1]
        count=sum((hi-j)//w-(lo-1-j)//w for j in wheel)
        assert count==[26534878,930484464][i]
        print('literal residue-class count',count)
        continue
    D,s=d//6,S//6
    R=M//3*s+D
    factors=[41,7875047,24734113,29981931635881,938166074136354677]
    assert len(set(factors))==len(factors) and prod(factors)==R
    assert all(isprime64(f) for f in factors)
    divisors=[prod(g) for j in range(len(factors)+1) for g in combinations(factors,j)]
    assert len(set(divisors))==32
    sol=[]
    for a in divisors:
        if a*a>=R or (a+s)%D or (R//a+s)%D:
            continue
        u,v=(a+s)//D,(R//a+s)//D
        if lo<=u<=hi and u<v and u%2 and v%2:
            sol.append((u,v))
    print('certified factors',factors,'all divisors',len(divisors),'candidate pairs',sol)
    assert not sol
