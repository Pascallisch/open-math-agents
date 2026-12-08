# Lower bound on number k of fresh prime powers in M from abundancy.
import sys; sys.path.insert(0,'../p27')
from fractions import Fraction as F
from mpmath import mp, mpf, log
mp.dps=60
from core1 import A_of
PSTAR=100088415977033524
x=88494327859513
A1,s1,D1=A_of(1); V=A1//x; sV=s1//(x+1)
IV=F(sV,V); Ilim=IV*F(x,x-1)
print("2 - I(V)*x/(x-1) =", mpf((2-Ilim).numerator)/ (2-Ilim).denominator)
for b in [1,2,6,10,100]:
    A,s,D=A_of(b); IA=F(s,A)
    # need I(M) = (2-6/P)/I(A) > ... ; I(M) >= (2 - 6/(A*M))/IA ; lower bound target ignoring 6/P via 2/IA - tiny
    tgt=mpf(2)/ (mpf(s)/A)
    k=log(tgt)/log(mpf(PSTAR)/(PSTAR-1))
    print(b, "2-I(A)=", mpf(2)-mpf(s)/A, " k_min>=", k, " log10 M_min>=", k*log(PSTAR,10), " log10 L_b=", log(mpf(s),10))
