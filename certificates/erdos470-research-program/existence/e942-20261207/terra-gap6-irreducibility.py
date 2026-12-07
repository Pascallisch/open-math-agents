# Exact finite-field irreducibility certificates; no symbolic algebra package.
def trim(a):
 while len(a)>1 and a[-1]==0:a.pop()
 return a
def rem(a,b,p):
 a=trim([x%p for x in a]);b=trim([x%p for x in b]); inv=pow(b[-1],-1,p)
 while len(a)>=len(b) and any(a):
  k=len(a)-len(b);c=a[-1]*inv%p
  for i,v in enumerate(b):a[i+k]=(a[i+k]-c*v)%p
  trim(a)
 return a
def mul(a,b,p):
 c=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]=(c[i+j]+x*y)%p
 return trim(c)
def powmod(a,n,f,p):
 out=[1]
 while n:
  if n&1:out=rem(mul(out,a,p),f,p)
  a=rem(mul(a,a,p),f,p);n//=2
 return out
def gcdpoly(a,b,p):
 while any(b):a,b=b,rem(a,b,p)
 return trim(a)
def minusx(a,p):
 a=a+[0]*max(0,2-len(a));a[1]=(a[1]-1)%p
 return trim(a)
def conv(a,b):
 c=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]+=x*y
 return c
H=334327308492315994556868331522501109405319923070673
S=337541994150894980134074313910589794092818781700096
cases=[('trap',H,S,31)]
for p in (10000000000000079,100000000000000019,1000000000000000079):H*=p*p;S*=p*p+p+1
cases.append(('rank14',H,S,29))
for name,H,S,ell in cases:
 A=104*S;B=105*H;P=[7*A,8*A,A];T=[-7*A,6*B-8*A,B-A]
 Q=P.copy();Q[0]-=157;u=conv(P,P);v=conv(T,Q);D=[u[i]+4*v[i] for i in range(5)]
 assert all(z%4==0 for z in D)
 f=[(z//4)%ell for z in D];assert f[-1]!=0
 xp=powmod([0,1],ell,f,ell);xp2=powmod(xp,ell,f,ell)
 g1=gcdpoly(f,minusx(xp,ell),ell);g2=gcdpoly(f,minusx(xp2,ell),ell)
 assert len(g1)==len(g2)==1 and g1[0] and g2[0]
 print(f'{name} ell={ell} coeff_ascending={f} gcd_Xp_minus_X_degree=0 gcd_Xp2_minus_X_degree=0 irreducible=True')
