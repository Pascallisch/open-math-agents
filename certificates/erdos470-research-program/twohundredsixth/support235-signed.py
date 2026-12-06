"""Exact all-height inputs and signed divisibility filters with output {3,5}."""
from fractions import Fraction as F
from math import prod
A,B,C=24,17,12
err=F(15,4)*(F(1,2**A)+F(1,3**(B+1))+F(1,5**(C+1)))
def screen(p):
 return p in (3,5,7) or p>7 and all(pow(b,p-1,p)==1 for b in (2,3,5,7)) and all(p%q or p==q for q in (11,13,17,19,23,29,31,37,41,43,47))
T=[(p,b,c) for a in range(1,A+1) for b in range(B+1) for c in range(C+1)
   if (p:=2**a*3**b*5**c-1)>1 and screen(p)]
def cap(use,cube7=False,cube3=False):
 return prod((F(p+1,p) for p,b,c in T if use(p,b,c)),start=F(1))/(1-err)*(F(50,49) if cube7 else 1)*(F(10,9) if cube3 else 1)
# For a true cube each correction is I(p^3)/I(p). I(3³)/I(3)=10/9.
r=[
 ('omit 3,5',cap(lambda p,b,c:p not in (3,5),cube7=True),F(19,10)),
 ('omit 3,7',cap(lambda p,b,c:p not in (3,7)),F(197,100)),
 ('omit 3, v5 <= 1',cap(lambda p,b,c:p!=3 and c==0)*F(20,19),F(199,100)),
 ('omit 5, 3 singleton, v3 <= 1',cap(lambda p,b,c:p!=5 and b==0,cube7=True)*F(12,11),F(199,100)),
]
for label,value,bound in r:
 print(label,'approximate cap for display',float(value))
 assert value<bound,(label,float(value),bound)
 print('  exact strict bound',bound)
