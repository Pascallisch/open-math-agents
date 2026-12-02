"""Check the excess-ten arithmetic and its terminal projections on positive controls."""
from math import gcd,isqrt,prod
from itertools import combinations

def solve(X,primes):
    a=(5*X-1)*prod(p+1 for p in primes);b=8*X*prod(primes);g=gcd(a,b)
    if 40%g:return
    modulus=b//g;s=(40//g*pow(a//g,-1,modulus))%modulus+modulus
    m=(a*s-40)//b
    assert (5*X-1)*s*prod(p+1 for p in primes)-8*X*m*prod(primes)==40
    return m,s

def main():
    # 40=5*8 has sigma 90 and actual excess ten. It checks the base identity
    # at a=1 before the restricted search imposes oddness and a>=2.
    m,s,X=8,15,5
    assert X*(5*s-8*m)==s+40 and (5*X-1)*s//4==2*40+10
    N=0;last=0
    for X in (25,125,625,3125):
        for p,q in combinations([7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67],2):
            pair=solve(X,(p,q))
            if pair is None:continue
            m,s=pair;A=(5*X-1)*s;B=8*X*m;D=B-A;g=gcd(A,B)
            assert D>0 and (D*p-A)*(D*q-A)==A*B-40*D
            T=p+q+1;assert A*T-40==D*p*q and (A*T-40)%D==0
            assert ((T-1)**2-4*p*q)==(q-p)**2
            m*=p;s*=p+1;d=8*m-5*s
            assert (d*X+s)*(5*s-d*q)==8*m*s+40*d
            if d:
                u,r=divmod(8*m*s+40*d,d*X+s);assert not r
                qq,r=divmod(5*s-u,d);assert not r and qq==q
                last+=1
            N+=1
    print('actual E=10 base identity at n=40; exact positive two-tail and last-prime controls',N,last)

if __name__=='__main__':main()
