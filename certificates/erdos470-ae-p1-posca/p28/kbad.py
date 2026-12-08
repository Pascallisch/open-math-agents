import sys; sys.path.insert(0,'../p27')
from gmpy2 import mpz, gcd
from p28r_K import Kba
from core1 import A_of
def strip(n,m):
    """split n = (m-smooth part) * (coprime part) using gcds"""
    good=n; bad=mpz(1)
    while True:
        g=gcd(good,m)
        if g==1: return bad,good
        good//=g; bad*=g
for b in (1,4,6,9,10,40):
    A,s,D=A_of(b); g1=gcd(D,s*(s+6))
    for a in (2,3):
        K,N0=Kba(A,s,D,a)
        bad,_=strip(K,6*g1); bad6D,K1=strip(K,6*D)
        print(b,a,'g1=',g1,'gcd(s,D)=',gcd(s,D),'gcd(s+6,D)=',gcd(s+6,D),'Kbad digits',len(str(bad)),'K digits',len(str(K)),'K1 digits',len(str(K1)))
