from fractions import Fraction
from math import gcd, prod

def sigma(n):
    return sum(d for d in range(1,n+1) if n % d == 0)

def verify(N,K,blocks):
    E=sigma(N)-2*N
    assert E>0 and all(sigma(N//p)<2*(N//p) for p,a in blocks)
    s=sigma(K); P=prod(p for p,a in blocks)
    B=K*prod(p-1 for p,a in blocks); C=s*P; J=C-2*B
    assert J>0 and J%gcd(B,C)==0
    fs=[sigma(p**a) for p,a in blocks]; M=max(fs)
    eta=Fraction(E,sigma(N)); R=prod((1-Fraction(1,p**(a+1)) for p,a in blocks),start=Fraction(1))
    assert eta<Fraction(1,M)
    assert Fraction(J,C)==1-(1-eta)*R
    print('N',N,'E',E,'B C J',B,C,J,'eta',eta,'M',M,'identity passed')

verify(945,27,[(5,1),(7,1)])
verify(70,5,[(2,1),(7,1)])
