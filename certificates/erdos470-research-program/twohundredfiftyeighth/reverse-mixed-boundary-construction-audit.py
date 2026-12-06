from sympy import symbols,Rational,expand,cancel,resultant,primerange,divisor_sigma
from fractions import Fraction as F
from math import gcd
n,t=symbols('n t');e=Rational(3,5)
x2=(5*t**3+18*t**2+20*t+15)/5
x1=(25*t**5+180*t**4+524*t**3+795*t**2+645*t+210)/25
p=(125*t**7+1350*t**6+6360*t**5+17007*t**4+27890*t**3+28110*t**2+16180*t+4075)/125
H=5*(p-x1)
q=(625*t**9+9000*t**8+57975*t**7+219765*t**6+540351*t**5+893175*t**4+992130*t**3+714015*t**2+302175*t+56125)/625
F1=lambda x:x**4+(3+e)*x**3+4*x**2+3*x+1
F2=lambda x:x**4-3*x**3+4*x**2-(3+e)*x+1
assert cancel((1+x2*t)-F1(t))==0
assert cancel((1+x1*x2)*(1+x2*t)-F2(x2))==0
assert cancel((1+(p+1)*x1)*(1+x1*x2)-F1(x1))==0
assert cancel((2*H-10)*(p*p+p+1)*(q+1)-2*H*p*p*q-6)==0
assert all(c>0 for c in __import__('sympy').Poly(q-p,t).all_coeffs())
sub={t:60+150*n};p1=expand(p.subs(sub));h1=expand(H.subs(sub));q1=expand(q.subs(sub))
for X in [p1,h1,q1]:assert all(x.q==1 for x in __import__('sympy').Poly(X,n).all_coeffs())
assert abs(resultant(p1,h1,n))==2**49*3**51*5**104
assert abs(resultant(q1,h1,n))==2**66*3**63*5**131*26267
assert abs(resultant(p1,q1,n))==2**63*3**63*5**125*23
for u in range(60):
 pp=int(p1.subs(n,u));hh=int(h1.subs(n,u));qq=int(q1.subs(n,u))
 assert hh%30==13 and pp%3==2 and qq%3==1
controls=[(103860,409*487),(258960,23),(388410,11**2)]
for v,a in controls:
 h=int(H.subs(t,v));assert h%a==0
 R=h//a;assert gcd(a,R)==1 and all(R%z for z in primerange(2,1001))
 ub=F(int(divisor_sigma(a)),a)*F(1001,1000)**R.bit_length()
 assert ub<F(19,10) and h>100
 print('t',v,'H',h,'a',a,'residual bit length',R.bit_length(),'sigma/H upper',float(ub),'deficiency 10 impossible')
print('polynomial identities, integrality, resultants and three deficiency exclusions verified')
