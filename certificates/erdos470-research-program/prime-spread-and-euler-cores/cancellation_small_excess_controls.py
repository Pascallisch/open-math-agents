"""Exact small-divisor equivalences, abundance envelopes and positive controls for both cancellation equations."""
from fractions import Fraction
from itertools import combinations, product
from math import gcd, isqrt, prod


def divisors(n):
    result=[]
    for d in range(1,isqrt(n)+1):
        if n%d==0:
            result.append(d)
            if d*d!=n:
                result.append(n//d)
    return result


def subset(n,E):
    reachable=1
    for d in range(1,E+1):
        if n%d==0:
            reachable|=reachable<<d
    return bool(reachable>>E&1)


def classification(n,E):
    if E==18:
        return n%17!=0 and n%(7*11)!=0
    return all(n%d for d in (27,7,17,29,11*19))


def primitive_primes():
    return [p for p in range(7,160,2) if len(divisors(p))==2]


def main():
    P=[7,11,13,17,19,23,29]
    patterns=0
    for exp in (2,3):
        for k in range(len(P)+1):
            for chosen in combinations(P,k):
                n=3**exp*prod(chosen)*1009
                for E in (18,30):
                    assert classification(n,E)!=subset(n,E)
                    patterns+=1
    assert sum(divisors(945))-2*945==30 and subset(945,30)
    # Actual divisor-sum controls outside the two requested positive deficits.
    for s,q,j,D in [(3,13,1,52),(231,13,5,-16235856)]:
        M=s*s;sig=sum(divisors(M));delta=2*M-sig
        Q=q**j;A=M*Q
        actual=sum(divisors(A))
        assert 2*A-actual==D
        if j==1:
            assert (sig+D)//delta==q and (sig+D)%delta==0
        else:
            assert 2*M//delta==q
            assert (sig-D*(q-1))==(2*M-delta*q)*Q
        print("actual control",s,q,j,A,actual,D)
    # An algebraically planted positive D=8 higher-exponent input exercises the exact power decoder.
    q,j,D,b=13,5,8,1
    delta=D+b*((q**j-1)//(q-1))
    M=(q*delta+b)//2
    sig=2*M-delta
    assert 2*M==q*delta+b and (sig-D*(q-1))//b==q**j
    assert 2*M*q**j-sig*((q**(j+1)-1)//(q-1))==D
    print("algebraic D=8 control, free coefficients",M,sig,q,j)
    for avoid,count,extra in [(19,10,31),(11,13,19)]:
        P=[p for p in primitive_primes() if p not in (7,13,17,29,avoid)]
        previous=Fraction(13,9)*prod(Fraction(p,p-1) for p in P[:count])
        assert previous<Fraction(2*4000-8,4000)
        assert previous*Fraction(P[count],P[count]-1)>2
        lower=3*prod(P[:count])
        assert min(p for p in P if p%3==1)==extra
        print("E30 omitted",avoid,"prior abundance envelope",previous,"minimum rank",count+2,
              "s lower",lower,"s lower at j=1",lower*extra)
    e18_no7=Fraction(3,2)*prod(Fraction(p,p-1) for p in [11,13,19,23])
    e18_outside=Fraction(3,2)*Fraction(7,6)*Fraction(13,12)*Fraction(23,22)
    assert max(e18_no7,e18_outside)<Fraction(2*4000-24,4000)
    for E,D,slope,intercept,d in [(18,24,6,15,2),(30,8,2,7,4)]:
        small=[]
        for A in range(1,4001,2):
            if A%9 or A%5==0 or (A-intercept)%slope:
                continue
            u=(A-intercept)//slope
            if u<=5 or len(divisors(u))!=2 or len(divisors(u+d))!=2 or gcd(A,u*(u+d))>1:
                continue
            if 2*A-sum(divisors(A))==D:
                N=A*u*(u+d)
                assert sum(divisors(N))-2*N==E
                small.append([A,u,N,subset(N,E)])
        assert not small
    print("small divisor tests",patterns,"proper excess-30 control",945,"exact target curves through A=4000",0)


if __name__=="__main__":
    main()
