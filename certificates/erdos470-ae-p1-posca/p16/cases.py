from seed import *
from p15lib import geo
from gmpy2 import mpz, isqrt, gcd, is_prime
A=104*S0; B=105*H0
CASES={"square":(345874484812139,2),"singleton":(345874484812141,1)}
def case(name):
    t,a=CASES[name]; t=mpz(t)
    G=H0*t**a; SG=S0*geo(t,a); C=104*SG; D=105*G; d=D-C
    K=C*D-157*d
    rmin=C//d+1; rmax=(C+isqrt(K))//d
    w0=d*rmin-C
    return dict(t=t,a=a,G=G,SG=SG,C=C,D=D,d=d,K=K,rmin=rmin,rmax=rmax,w0=w0)
