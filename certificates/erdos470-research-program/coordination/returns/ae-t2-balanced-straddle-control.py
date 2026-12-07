"""Exact symbolic and literal controls for the balanced straddling theorem."""
from sympy import symbols,expand
S,a,b,c,X,w,theta=symbols('S a b c X w theta')
p,u,P=[3*S+y for y in (a,b,c)]
Y=a*b+a*c+b*c
Z=a*b*c
e=S*((p+1)*(u+1)*(P+1)-p*u*P)-p*u*P
assert expand(e-((9-3*(a+b+c))*S*S + S*(1+(a+b+c)-2*Y)-Z))==0
offsets=((X-(1+theta)*w)/3,(X+(2*theta-1)*w)/3,(X+(2-theta)*w)/3)
assert expand(sum(y*y for y in offsets)-X*X/3-2*(1-theta+theta*theta)*w*w/3)==0
p,u,P,S=65951,65957,66071,22021
e=S*((p+1)*(u+1)*(P+1)-p*u*P)-p*u*P
F=p*((p-S-1+P-p-1)//(P-p))
U=S*(1+p+u+P)-F
W0,W1=p*u,u*P
delta=W1-W0
k0=max(0,(W0-(U-F+1)+delta-1)//delta)
assert (F,U,k0)==(24204017,4335513563,5)
assert F+k0*W0<=e<=U+S*W1
assert (e-70*W1)>S*(1+p+u+P) and F<=e-71*W0<=U
print('Both symbolic identities, finite joining threshold and real excess verified.')
