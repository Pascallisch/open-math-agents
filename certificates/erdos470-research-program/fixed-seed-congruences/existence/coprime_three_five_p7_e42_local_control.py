"""Explicit CRT seed testing 2,3,7,11,13,2539 powers for the E42 local control."""
import json,math
from sympy import isprime
from sympy.ntheory.modular import crt
f=lambda z:z*z+z+1
def G(x,y):return 4*f(x)*f(y)-7*x*x*y*y-21
def dx(x,y):return 4*(2*x+1)*f(y)-14*x*y*y
def dy(x,y):return 4*f(x)*(2*y+1)-14*x*x*y
spec=[(2,5,None),(3,3,(2,2)),(7,2,(1,2)),(11,1,(1,5)),(13,1,(1,10)),(2539,1,(1,1524))]
X=[];Y=[];mods=[];local=[]
for p,k,base in spec:
 m=p**k
 if p==2:
  root=next(s for s in range(1,m,2) if (s*s+47)%m==0);x=(root+2)*pow(3,-1,m)%m;y=m-1
 else:
  x,y=base;mod=p;assert G(x,y)%p==0 and (dx(x,y)%p or dy(x,y)%p)
  for j in range(1,k):
   if dx(x,y)%p: step=(-G(x,y)//mod)*pow(dx(x,y),-1,p)%p;x+=step*mod
   else:step=(-G(x,y)//mod)*pow(dy(x,y),-1,p)%p;y+=step*mod
   mod*=p;assert G(x,y)%mod==0
 assert x%p and y%p and G(x,y)%m==0
 X.append(x);Y.append(y);mods.append(m);local.append({'prime':p,'power':k,'x':x,'y':y})
M=math.prod(mods);x=int(crt(mods,X)[0]);y=int(crt(mods,Y)[0]);assert math.gcd(x,M)==math.gcd(y,M)==1
def find(r):
 n=r+M
 while not isprime(n):n+=M
 return int(n)
q=find(x);r=find(y)
if q==r:r=find(r)
B=7*q*q*r*r;S=8*f(q)*f(r);assert q>42 and r>42 and q%3==r%3==2 and 2*B>S and math.gcd(B,S)==7 and (S-2*B-42)%(2*M)==0 and f(r)%7==0
print(json.dumps({'modulus':M,'local':local,'q':q,'r':r,'seed':B,'sigma_seed':S,'seed_deficient':2*B>S,'seed_gcd':math.gcd(B,S),'target_difference_mod_2M':(S-2*B-42)%(2*M)},indent=2))
