"""Exact fixed-support inversion and numerical checks for XB-K sigma(B)=1."""
from fractions import Fraction
from itertools import combinations, product
from math import gcd, prod


def geom(p,P):
    return (p*P-1)//(p-1)


def exact_support(X,K,support,step=1):
    """Return every solution with exactly this prime support and exponents in step*Z_{>0}."""
    support=tuple(sorted(support))
    assert X>K>1 and gcd(X,K)==1 and step>=1
    assert len(set(support))==len(support) and all(X%p and K%p for p in support)
    hits=set()
    def visit(C, sig, tail, last):
        if not tail:
            if X*C-K*sig==1:
                hits.add(C)
            return
        R=prod(tail)
        F=prod(p-1 for p in tail)
        J=K*sig*R-X*C*F
        if J<=0 or K*sig>=X*C:
            return
        if len(tail)==1:
            p=tail[0]
            num=K*sig-(p-1)
            if num<=0 or num%J:
                return
            P=num//J
            power=1
            e=0
            while power<P:
                power*=p
                e+=1
            if power==P and e>0 and e%step==0 and p*P>last:
                assert X*C*P-K*sig*geom(p,P)==1
                hits.add(C*P)
            return
        cap=len(tail)*K*sig*R
        for p in tail:
            P=p**step
            rest=tuple(r for r in tail if r!=p)
            while p*P*J<cap:
                if p*P>last:
                    visit(C*P,sig*geom(p,P),rest,p*P)
                P*=p**step
    visit(1,1,support,0)
    return hits


def run():
    primes=(3,5,7,11,13,17,19,23)
    checks=found=0
    for K in range(2,40):
        for rank in (1,2,3):
            X=K+1
            for T in combinations([p for p in primes if (K*X)%p],rank):
                values=exact_support(X,K,T)
                small={prod(p**e for p,e in zip(T,exps))
                       for exps in product(range(1,5),repeat=rank)
                       if X*prod(p**e for p,e in zip(T,exps))-
                       K*prod(geom(p,p**e) for p,e in zip(T,exps))==1}
                assert small<=values
                # Independently check every output, including those above the direct exponent range.
                for B in values:
                    n=B; powers=[]
                    for p in T:
                        P=1
                        while n%p==0:
                            P*=p
                            n//=p
                        assert P>1
                        powers.append(P)
                    assert n==1 and X*B-K*prod(geom(p,P) for p,P in zip(T,powers))==1
                    if all(P<=p**4 for p,P in zip(T,powers)):
                        assert B in small
                checks+=1;found+=len(values)
    assert 77 in exact_support(5,4,(7,11))
    print('Direct searches at exponents 1 to 4 compared with exhaustive inversions:',checks,'returned solutions:',found)
    # Plant true square solutions at rational targets and audit the truncated reciprocal sum.
    planted=0
    for T in combinations(primes,3):
        for powers in product((2,4),repeat=3):
            B=prod(p**e for p,e in zip(T,powers))
            sigma=prod(geom(p,p**e) for p,e in zip(T,powers))
            if gcd(B,sigma)!=1:
                continue
            K=(-pow(sigma,-1,B))%B
            X=(K*sigma+1)//B
            if K<2 or gcd(B,K*X)!=1:
                continue
            assert B in exact_support(X,K,T,2)
            R=prod(T);F=prod(p-1 for p in T);m=min(T)
            D=1-Fraction(X*F,K*R)
            cubic=sum(Fraction(1,p**3) for p,e in zip(T,powers) if e==2)
            assert D>0 and -Fraction(3,m**6)-Fraction(1,K*B)<=D-cubic<=Fraction(3,m**5)
            planted+=1
    V=3003**2;Y=18034354;K=22021
    assert Y//K==818 and 2*(V-832)==Y
    lo=Fraction(818*817,2*V**6)+Fraction(1,K*V**6)
    hi=Fraction(818,V**5)
    assert lo<Fraction(63,10**38) and hi<Fraction(14,10**33)
    assert Fraction((Y+1)**2,2*Y+1)<V
    print('Planted even-exponent exact inversions and cubic tests:',planted)
    print('Uniform one-sided errors below 6.3e-37 and 1.4e-32; at most 818 cofactor primes.')
    print('True support control for X=5,K=4:',sorted(exact_support(5,4,(7,11))))


if __name__=='__main__':
    run()
