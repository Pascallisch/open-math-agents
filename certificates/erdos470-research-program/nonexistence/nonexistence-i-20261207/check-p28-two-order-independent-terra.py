"""Independent bounded audit of the P28 two-order certificate.
Only intervals of width <=10^6 are inspected; composites are retained.
"""
from math import gcd,prod
from fractions import Fraction

F=[(3,2),(5,1),(7,1),(317,4),(967,1),(991,1),(997,1),(1033,1),(1051,1),(1087,1),(1951,1),(68311,1),(173592403,1)]
V=prod(p**a for p,a in F); S=prod(sum(p**j for j in range(a+1)) for p,a in F); x=88494327859513
limit=10**6

def iroot(n,a):
 lo=0;hi=1<<((n.bit_length()+a-1)//a)
 while lo+1<hi:
  m=(lo+hi)//2
  if m**a<=n:lo=m
  else:hi=m
 return lo

def floor_f(T, lower):
 assert lower>T
 return (T+T*T/(lower-T)).numerator//(T+T*T/(lower-T)).denominator

def gamma(p,a):return sum(p**j for j in range(a+1))

closed=[];left=[];checked=0
for b in range(1,14):
 if (b+1)%3==0 or (b+1)%4==0:continue
 h=V*x**b;s=S*sum(x**j for j in range(b+1));d=2*h-s
 assert d>6 and gcd(2*h,s)==6
 T=Fraction(2*h,d); fl=T.numerator//T.denominator; half=(2*T.numerator)//T.denominator
 assert fl%25==0 if b==1 else fl%2==0
 assert V%9==0 and S%9==6 and x%3==1
 m0=pow(h//3,-1,s//6);assert 0<m0<s//6 and (2*h*m0-6)%s==0
 cap=floor_f(T,fl+1)
 assert s>6*cap
 for a in range(2,12):
  if not any((b+1)*sum(pow(u,j,3) for j in range(a+1))%3==1 for u in (1,2)):continue
  rlow=max(fl+1,(m0+half**a-1)//half**a,(fl+1)**a//s)
  phi=min(half,floor_f(T,rlow),iroot(s*(cap+1)-1,a))
  plow=max(half+1,1+iroot((m0-1)//half,a))
  rhi=min(half,floor_f(T,plow))
  if plow**a>=s*(half+1):rhi=fl
  widths=[max(0,phi-fl),max(0,rhi-fl)]
  if max(widths)>limit:left.append((b,a));continue
  for p in range(fl+1,phi+1):
   if p%2==0 or p%3==0:continue
   z=gamma(p,a); num=s*z+6; den=2*h*p**a-s*z
   if den>0:
    r,rem=divmod(num,den)
    assert rem or 2*h*p**a*r-s*z*(r+1)!=6
   checked+=1
  for r in range(fl+1,rhi+1):
   if r%6!=1:continue
   den=d*r-s; assert den>d>6
   A=s*(r+1);p=A//den+1
   if p<=1 or (A+6)%p:continue
   checked+=1
   assert 2*h*p**a*r-s*gamma(p,a)*(r+1)!=6
  closed.append((b,a))
expected=[(1,7),(1,10),(4,10),(6,2),(6,3),(6,4),(6,10),(9,2),(9,3),(9,4),(10,4),(12,2),(12,3),(12,4),(12,6),(13,4),(13,7)]
assert closed==expected and len(left)==16 and len(closed)==17
print('PASS 17 closed / 16 open; bounded fixed-r candidates after divisor filter',checked)
print('closed',closed)
print('open',left)
