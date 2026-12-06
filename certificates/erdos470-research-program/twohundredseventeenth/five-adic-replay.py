"""Director replay: multiply in the quadratic quotient, for every unit F."""
from itertools import product

def survivors(t,F,i,k):
 q=5**k
 ss=(1,t,(-1-t)%q)
 V=sum(x*x for x in ss)%q
 U=sum(x*x*x for x in ss)%q
 s=ss[i]
 I=lambda i:pow(i,-1,q)
 A=V*I(6*F)%q
 B=(5*s*I(3*F)-U*I(6*V))%q
 G=(25*I(12)-F*I(36)-125*I(9*F)-5*s*s*I(2*V)+5*U*s*I(3*V*V)-F*U*U*I(6*V**3))%q
 c=((G-5*I(2))*I(A))%q
 b=B*I(A)%q
 def mul(X,Y):
  a,u=X;d,v=Y;w=u*v
  return ((a*d-c*w)%q,(a*v+u*d-b*w)%q)
 w=(1,0)
 for j,g in enumerate(ss):
  H=(F+25,3*g)
  w=mul(w,H if j==i else mul(H,H))
 return w==(4*3**5*5**4%q,0)
state=[(0,0,i) for i in range(3)]
counts=[]
for k in range(1,5):
    unit=5**(k-1)
    state=[(t+at*unit,F+aF*unit,i) for t,F,i in state
           for at,aF in product(range(5),repeat=2)
           if (F+aF*unit)%5 and survivors(t+at*unit,F+aF*unit,i,k)]
    counts.append(len(state))
    print('mod',5**k,'survivors',len(state))
assert counts==[36,900,1500,0]
