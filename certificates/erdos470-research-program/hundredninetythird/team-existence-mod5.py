l=5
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

def inv_pair(a,t):
 f=[1]*313;g=[1];base=[t,a]
 for i in range(312):g=add([1],mul(base,g))
 F=mul(f,g);L=[1]
 for i in range(312):L=mul(L,[0,t,a])
 A,B=F,L;u,v=[],[1]
 while B:
  q,r=div(A,B);A,B=B,r;u,v=v,add(u,neg(mul(q,v)))
 assert len(A)==1
 T=div([z*pow(A[0],-1,l)%l for z in u],F)[1]
 return F,T

def gcd(f,g):
 while g: f,g=g,div(f,g)[1]
 return f

results=[]
for a in range(1,5):
 for t in range(5):
  F,T=inv_pair(a,t)
  for x in range(1,5):
   if (a*x+t)%5==0:continue
   fx=ev(F,x);assert fx
   lam=(3-4*ev(T,x))*pow(fx,-1,5)%5
   H=add([4*v%5 for v in T],[lam*v%5 for v in F])
   deriv=trim([i*H[i]%5 for i in range(1,len(H))])
   g=gcd(H,deriv); deg=len(H)-1;gd=len(g)-1
   results.append((a,t,x,lam,deg,gd,deg-2*gd))
   print(*results[-1],flush=True)
print('SUMMARY',len(results),min(v[-1] for v in results),'exceptions',[v for v in results if v[-1]<=0])
