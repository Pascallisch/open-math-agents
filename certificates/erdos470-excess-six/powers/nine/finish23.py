"""Exhaust the four-prime tail after 7,23,31,37,43 in the nine-prime cofactor branch."""
from collections import Counter
from math import gcd,isqrt,prod

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))
def next_primes(A,B,last,r):
    # Contributions of r larger primes are bounded by the smallest one repeated r times.
    assert B>A
    p=max(last+1,A//(B-A)+1)
    p+=(1-p)%6
    while A*(p+1)**r>B*p**r:
        if prime(p) and gcd(B*p,A*(p+1))==1:yield p
        p+=6

def run():
    core=(7,23,31,37,43)
    m=prod(core);s=prod(q+1 for q in core)
    upper=m
    for left in range(4,0,-1):upper=4*left*upper**2
    cap=2**9*upper+12
    assert 3**271<=cap<3**272
    c=Counter()
    for a in range(2,272):
        X=3**a;B=X*m//3;A=(3*X-1)//2*s//6
        assert 3*B==X*m and 6*A==(3*X-1)//2*s
        if gcd(A,B)!=1:continue
        c['exponents']+=1
        for p in next_primes(A,B,43,4):
            c['p']+=1;c['max_p']=max(c['max_p'],p)
            for q in next_primes(A*(p+1),B*p,p,3):
                c['pq']+=1;c['max_q']=max(c['max_q'],q)
                b=A*(p+1)*(q+1);h=B*p*q;d=h-b
                low=max(q+1,b//d+1);low+=(1-low)%6
                high=(b+isqrt(h*b-d-1))//d
                c['max_r_upper']=max(c['max_r_upper'],high)
                for r in range(low,high+1,6):
                    c['r tests']+=1
                    t,rem=divmod(b*(r+1)-1,d*r-b)
                    if not rem and t>r and t%6==1:
                        print('ordered integer roots',a,p,q,r,t,flush=True)
                        assert not (prime(r) and prime(t)),('witness',a,p,q,r,t)
                        c['integer pairs']+=1
    print('exponent cap 271',dict(c),'ordered integer root pairs',c['integer pairs'])
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    run()
