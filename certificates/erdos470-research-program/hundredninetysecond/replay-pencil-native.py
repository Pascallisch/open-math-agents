import sys
l,a,t=map(int,sys.argv[1:]);
def trim(f):
 while f and not f[-1]:f.pop()
 return f
def add(f,g):return trim([((f[i] if i<len(f) else 0)+(g[i] if i<len(g) else 0))%l for i in range(max(len(f),len(g)))])
def neg(f):return [(-x)%l for x in f]
def mul(f,g):
 h=[0]*(len(f)+len(g)-1)
 for i,b in enumerate(f):
  if b:
   for j,c in enumerate(g):h[i+j]=(h[i+j]+b*c)%l
 return trim(h)
def div(f,g):
 f=f[:];z=[0]*max(0,len(f)-len(g)+1);inv=pow(g[-1],-1,l)
 while len(f)>=len(g):
  k=len(f)-len(g);v=f[-1]*inv%l;z[k]=v
  for i,b in enumerate(g):f[k+i]=(f[k+i]-v*b)%l
  trim(f)
 return trim(z),f
def ev(f,z):
 out=0
 for i in f[::-1]:out=(out*z+i)%l
 return out
f=[1]*313;g=[1];base=[t%l,a%l]
for i in range(312):g=add([1],mul(base,g))
F=mul(f,g);L=[1]
for i in range(312):L=mul(L,[0,t%l,a%l])
A,B=F,L;u,v=[],[1]
while B:
 q,r=div(A,B);A,B=B,r;u,v=v,add(u,neg(mul(q,v)))
assert len(A)==1
T=div([z*pow(A[0],-1,l)%l for z in u],F)[1]
S,rem=div(add(mul(L,T),[-1%l]),F); assert not rem
for x in range(1,l):
 if (a*x+t)%l==0: continue
 gamma=-ev(T,x)%l
 V=add(T,trim([gamma*c%l for c in F]))
 Y=trim([(i*V[i])%l for i in range(1,len(V))])
 w=V[:]
 while Y: w,Y=Y,div(w,Y)[1]
 print(a,t,x,gamma,len(V)-1,len(w)-1)
