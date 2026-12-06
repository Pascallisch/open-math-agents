import sympy as s
X,Y=s.symbols('X Y'); M=8
F1=lambda t:t**4+2*t**3+4*t**2+3*t+1
F2=lambda t:t**4-3*t**3+4*t**2-2*t+1
# general reverse step when middle index j: derive previous polynomial F_(j-1)
polys={}
for parity,Fj,Fprev in ((1,F1,F2),(0,F2,F1)):
 Q,rem=s.div(Fprev(Y)-Y**4*Fj(X),1+X*Y,X,Y)
 assert rem==0
 T=s.cancel((Q-1)/Y);assert s.denom(T)==1
 polys[parity]=s.Poly(T,X,Y)
def T(parity,b,c):return sum(int(co)*pow(b,i,8)*pow(c,j,8) for (i,j),co in polys[parity].terms())%8
def prev(parity,a,b,c):return (c**3*(1+b*a)+T(parity,b,c))%8

def state(m,t):
 # x_m=0; x_(m-1)=t; x_(m-2)= (F_(m-1)(t)-1)/t
 F=F1 if (m-1)%2 else F2
 tt=s.symbols('t'); poly=s.Poly(s.cancel((F(tt)-1)/tt),tt)
 v=[0]* (m+1);v[m]=0;v[m-1]=t;v[m-2]=int(poly.eval(t))%8
 for j in range(m-1,1,-1):v[j-2]=prev(j%2,v[j+1],v[j],v[j-1])
 return tuple(v[:3]),5*(v[0]-1-v[1])%8
for m in (5,21,37,53,69,85,101,117,133,149):
 out=[]
 for t in range(8):
  (a,b,c),h=state(m,t)
  if a%2==0 and b%2==0 and c%2==1:out.append((t,a,b,c,h))
 print(m,out)
print('parity exclusion')
for m in (6,10,14,18,22):
 print(m,[(t,state(m,t)[0]) for t in range(8) if all((z%2)==v for z,v in zip(state(m,t)[0],(0,0,1)))])
def start(t):return (0,t,(t**3-3*t**2+4*t-2)%8)
def step16(t):
 a,b,c=start(t)
 for k in range(16):
  # a,b,c = x_(j+1), x_j,x_(j-1), initial j=m-1 even
  d=prev(k%2,a,b,c);a,b,c=b,c,d
 return a,b,c
print('cycle fixed', [(t,start(t),step16(t),start(t)==step16(t)) for t in range(8)])
assert all(start(t)==step16(t) for t in range(8))
v=[0,0,1]
for n in range(2,25):v.append(prev((n-1)%2,v[n-2],v[n-1],v[n])%2)
print('parities',v)
assert all(a == (i%4==2) for i,a in enumerate(v))
assert v[:3] == v[4:7]  # Same triple and update parity; the four-cycle repeats.
