import sys
from collections import Counter
l=int(sys.argv[1]);path=sys.argv[2]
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


def quo(f,g):
 q,r=div(f,g);assert not r;return q

def monic(f):
 if not f:return []
 c=pow(f[-1],-1,l);return [(c*x)%l for x in f]

def kernel(f):
 f=monic(f)
 if len(f)<=1:return (0,[])
 derivative=trim([i*f[i]%l for i in range(1,len(f))])
 c=monic(gcd(f,derivative));w=quo(f,c);j=1; res=[]
 while len(w)>1:
  y=monic(gcd(w,c));z=quo(w,y)
  if len(z)>1:res.append((j,len(z)-1))
  w=y;c=quo(c,y);j+=1
 if len(c)>1:
  assert all(c[i]==0 for i in range(len(c)) if i%l)
  d,rest=kernel(c[::l]);res.extend([(l*m,n) for m,n in rest])
 return sum(n for m,n in res if m%2),res

rows=[list(map(int,z.split())) for z in open(path) if len(z.split())==8 and int(z.split()[-1])<3]
cache={}
for lp,a,t,x,lam,n,g,bound in rows:
 assert lp==l
 if (a,t) not in cache:cache[a,t]=inv_pair(a,t)
 F,T=cache[a,t]; assert len(T)<=624 and ev(F,x)!=0
 H=add([4*v%l for v in T],[lam*v%l for v in F]);assert len(H)-1==n
 derivative=trim([i*H[i]%l for i in range(1,len(H))]);assert len(gcd(H,derivative))-1==g
 d,pieces=kernel(H)
 print('row',a,t,x,lam,'degree',n,'odd_kernel',d,'multiplicities',pieces,flush=True)
