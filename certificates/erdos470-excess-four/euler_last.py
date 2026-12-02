"""Independent bounded check: choose only the square blocks and solve for the Euler prime last."""
from collections import Counter
from functools import lru_cache
from math import gcd,isqrt
from sys import argv

@lru_cache(maxsize=100000)
def prime(x):
    if x<2 or x%2==0:return x==2
    return all(x%p for p in range(3,isqrt(x)+1,2))
@lru_cache(maxsize=100000)
def min_squares(last,left):
    v=1;p=last
    for _ in range(left):
        p+=2
        while not prime(p):p+=2
        v*=p*p
    return v
def min_euler(m,s):
    p=13
    while not(prime(p) and m%p and s%p and gcd(m,p+1)==1): p+=12
    return p
def go(K,LIMIT):
    stat=Counter()
    def rec(m,s,prev,r):
        P=min_euler(m,s)
        if s>=2*m or m*P*min_squares(prev,r)>LIMIT:return
        stat[r]+=1
        if r==0:
            D=2*m-s
            small,rem=divmod(s-4,D)
            large=s//D+1
            if rem==0 and small>=P and small%12==1 and gcd(m*s,small)==1:
                if m*small<=LIMIT:
                    raise RuntimeError(('simple final Euler candidate',m,small))
            if large>=P and large%12==1 and gcd(m*s,large)==1 and D*large<2*m:
                v=1;sv=1;a=0
                while m*v*large<=LIMIT:
                    v*=large;sv+=v;a+=1
                    if a%4==1 and s*sv==2*m*v+4: raise RuntimeError(('Euler power candidate',m,large,a))
            return
        p=prev+2
        while m*P*p**(2*r)<=LIMIT and s*P*p**r>2*m*(P-1)*(p-1)**r:
            if prime(p) and s%p:
                pp=p*p;v=pp
                # The remaining square blocks have larger base than p.
                l=P*min_squares(p,r-1)
                while m*v*l<=LIMIT:
                    sig=(v*p-1)//(p-1)
                    if gcd(m,sig)==1:rec(m*v,s*sig,p,r-1)
                    v*=pp
            p+=2
    rec(1,1,3,K-1)
    print('k',K,'square-prefix visits by square blocks remaining',dict(sorted(stat.items())),flush=True)
if __name__=='__main__':
    X=10**int(argv[1]);k=10
    # A universal lower bound using the k-1 smallest possible square blocks and P>=13.
    while 13*min_squares(3,k-1)<=X:
        go(k,X);k+=1
    print('next k',k,'minimum',13*min_squares(3,k-1),flush=True)
