from itertools import product

def f(t,F,single,k):
 mod=5**k; z=[1,t,(-1-t)%mod];v=sum(x*x for x in z)%mod;u=sum(x*x*x for x in z)%mod
 inv=lambda x:pow(x,-1,mod)
 if F%5==0 or v%5==0:return False
 A=v*inv(6*F)%mod
 B=(5*z[single]*inv(3*F)-u*inv(6*v))%mod
 G=(25*inv(12)-F*inv(36)-125*inv(9*F)-5*z[single]**2*inv(2*v)+5*u*z[single]*inv(3*v*v)-F*u*u*inv(6*v**3))%mod
 P=[1]
 for i,g in enumerate(z):
  for _ in range(1 if i==single else 2):
   out=[0]*(len(P)+1)
   for j,c in enumerate(P):out[j]=(out[j]+c*(F+25))%mod;out[j+1]=(out[j+1]+c*3*g)%mod
   P=out
 P[0]=(P[0]-4*3**5*5**4)%mod
 c=(G-5*inv(2))%mod
 for j in range(len(P)-1,1,-1):
  h=P[j]*inv(A)%mod
  P[j]=(P[j]-h*A)%mod;P[j-1]=(P[j-1]-h*B)%mod;P[j-2]=(P[j-2]-h*c)%mod
 return P[0]%mod==P[1]%mod==0
state=[(0,0,i) for i in range(3)]
for k in range(1,5):
 z=5**(k-1)
 state=[(t+z*dt,F+z*dF,i) for t,F,i in state for dt,dF in product(range(5),repeat=2) if (F+z*dF)%5 in (2,3) and f(t+z*dt,F+z*dF,i,k)]
 print('mod',5**k,'survivors',len(state))
