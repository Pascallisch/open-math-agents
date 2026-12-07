from math import prod,isqrt
marks=[(317,4),(631,1),(1423,1),(1447,1),(1453,1),(1471,1),(1531,1),(1543,1),(1319,2),(163417,1),(17751121,1)]
H=prod(p**e for p,e in marks);S=prod(sum(p**j for j in range(e+1)) for p,e in marks)
A=104*S;B=105*H
y=345874484812139;rlo=691748969624274;c=743630142346097;u=4957534282307065
rmax=4198426323395916923607387599435

def pair(r):
 P=A*(r+1)*(r+7)
 T=B*r*(r+6)-P
 return P,T

def prefix(t):return B*t**3-A*sum(t**i for i in range(4))
assert prefix(y-1)<=0<prefix(y)
assert pair(rlo-1)[1]<=0<pair(rlo)[1]
for r in (rlo,c):
 P,T=pair(r)
 assert T>0 and 3*T*y*y-P*(2*y+1)<0
 print('negative derivative at y, r=',r)
P,T=pair(c)
g=lambda t:T*t**3-P*(t*t+t+1)
assert g(u)<0<=g(u+1) and P//T+1==u
print('new_cut=',c,'correct_u=',u,'division_candidate=',P//T+1)
St=A*sum(y**i for i in range(4));D=B*y**3-St
f=lambda r:D*r*(r+6)-St*(2*r+7)+157
assert D>0 and f(rmax)<=0<f(rmax+1)
print('r_max=',rmax,'endpoint_signs=verified')
oldcut=864686212030345;tmax=346343068070999
P,T=pair(oldcut)
assert T>0 and P//T==1729372424060672 and tmax<P//T
print('old_cut=',oldcut,'old_floor=',P//T,'old_t_upper=',tmax,'recut_gap=',P//T-tmax)
St=A*sum(tmax**i for i in range(4));D=B*tmax**3-St
assert D>0
f=lambda r:D*r*(r+6)-St*(2*r+7)+157
r=511291122643746906
assert f(r)<0<f(r+1) and f(oldcut)<0
print('physical_root_at_old_t_upper_between=',r,'and',r+1)
# Planted exact original equations at heights 2,3,4; each uses the given shift 157.
for a,t,r,A0,B0 in ((2,5,11,967,1385),(3,5,11,342,493),(4,11,17,1118745,1359653)):
 P=A0*(r+1)*(r+7); T=B0*r*(r+6)-P
 assert T>0 and P>157
 assert A0*sum(t**i for i in range(a+1))*(r+1)*(r+7)==B0*t**a*r*(r+6)+157
 n,v=divmod(P,T)
 assert 0<v<T and t==n+1 and v*t**a==P+157*n
 Sa=A0*sum(t**i for i in range(a+1));D=B0*t**a-Sa;x=r+3
 assert D>0 and (D*x-Sa)**2==Sa**2+D*(Sa+9*D-157)
 print('toy a,t,r,A,B,n,remainder=',a,t,r,A0,B0,n,v,'checks=True')
P,T=200,50;n,v=divmod(P,T)
assert v==0 and all(T*t**3-P*(t*t+t+1)+157!=0 for t in range(1,10))
print('toy zero remainder rejects=True')
