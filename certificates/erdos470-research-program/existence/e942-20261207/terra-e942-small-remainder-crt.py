from math import gcd,isqrt,prod

def trial(n):return n>=2 and all(n%i for i in range(2,isqrt(n)+1))
def pock(n,qs):
 F=prod(qs)
 assert all(trial(q) and (n-1)%q==0 for q in qs)
 assert F>isqrt(n) and (n-1)%F==0 and pow(2,n-1,n)==1
 assert all(gcd(pow(2,(n-1)//q,n)-1,n)==1 for q in qs)
marks=[(317,4),(631,1),(1423,1),(1447,1),(1453,1),(1471,1),(1531,1),(1543,1),(1319,2),(163417,1),(17751121,1)]
H=prod(p**e for p,e in marks);S=prod(sum(p**j for j in range(e+1)) for p,e in marks)
A=104*S;B=105*H
assert gcd(A,B)==1

def roots(u,a,ell):
 return [t for t in range(1,ell) if (u*sum(pow(t,j,ell) for j in range(a+1))-157*t)%ell==0]
allow=[u for u in range(0,210,2) if all(roots(u,3,e) for e in (3,5,7))]
assert allow==[88,118,208]
obstructions={88:1319,118:317,208:1423,298:1447,328:317,418:1319,508:317}
assert [u for u in range(2,538,2) if u%210 in allow]==list(obstructions)
assert all(B%ell==0 and not roots(u,3,ell) for u,ell in obstructions.items())
print('cubic u_mod210=',allow,'u_below_538_eliminated=',obstructions)

def crt_initial(A,B,t,a):
 V=sum(t**j for j in range(a+1))
 assert gcd(A,B)==gcd(t,A)==gcd(V,B)==1
 uA=157*(t-1)*pow(pow(t,a,A),-1,A)%A
 uB=157*t*pow(V,-1,B)%B
 return uA+A*((uB-uA)*pow(A,-1,B)%B)

def xy(A,B,t,a,u):
 V=sum(t**j for j in range(a+1))
 X,ar=divmod(u*t**a-157*(t-1),A)
 Y,br=divmod(u*V-157*t,B)
 assert ar==br==0
 w=X-Y-1
 return X,Y,w*w-4*Y

t=1000000000000000079;a=2
pock(t,(20658596041813,));assert H%t and t>942
V=sum(t**j for j in range(a+1));Q=H*t**a;SQ=S*V
assert gcd(Q,SQ)==gcd(SQ,105*157)==1 and 105*Q>104*SQ
u=crt_initial(A,B,t,a)
print('certified deficient prefix t=',t,'a=',a,'gcds=1,1')
print('CRT_u0=',u,'CRT_modulus=',A*B)
for k in (0,2):
 U=u+k*A*B; X,Y,D=xy(A,B,t,a,U)
 assert U>0 and U*(sum(t**j for j in range(a)))-157>U
 assert X>0 and Y>0 and D>0 and isqrt(D)**2!=D
 if k==0:assert X%4==2
 if k==2:assert X%4==0 and Y%2==1
 print('k=',k,'Xmod4=',X%4,'Ymod2=',Y%2,'discriminant_mod16=',D%16,'nonsquare=True')
# Exact planted height-three control, not an E942 prefix.
A0,B0,t0,a0,r,s=342,493,5,3,11,17
U=crt_initial(A0,B0,t0,a0)
assert U==596
X,Y,D=xy(A0,B0,t0,a0,U)
assert X==(r+1)*(s+1) and Y==r*s and D==(r-s)**2
assert A0*sum(t0**j for j in range(a0+1))*(r+1)*(s+1)==B0*t0**a0*r*s+157
print('planted u=',U,'X=',X,'Y=',Y,'discriminant=',D,'equation=True')
