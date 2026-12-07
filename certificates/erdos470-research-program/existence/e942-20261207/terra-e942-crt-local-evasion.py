from math import gcd,isqrt,prod
from hashlib import sha256

def trial(n):return n>=2 and all(n%i for i in range(2,isqrt(n)+1))
def pock(n,qs):
 F=prod(qs)
 assert all(trial(q) and (n-1)%q==0 for q in qs)
 assert F>isqrt(n) and (n-1)%F==0 and pow(2,n-1,n)==1
 assert all(gcd(pow(2,(n-1)//q,n)-1,n)==1 for q in qs)
marks=[(317,4),(631,1),(1423,1),(1447,1),(1453,1),(1471,1),(1531,1),(1543,1),(1319,2),(163417,1),(17751121,1)]
H=prod(p**e for p,e in marks); S=prod(sum(p**j for j in range(e+1)) for p,e in marks)
A=104*S;B=105*H;t=1000000000000000079;a=2;V=sum(t**j for j in range(a+1))
pock(t,(20658596041813,))
assert all(trial(p) for p,e in marks) and H%t
Q=H*t**a; sigma=S*V
assert gcd(Q,sigma)==gcd(sigma,105*157)==1 and 105*Q>104*sigma
assert gcd(A,B)==gcd(t,A)==gcd(V,B)==1
ua=157*(t-1)*pow(pow(t,a,A),-1,A)%A;ub=157*t*pow(V,-1,B)%B
u=ua+A*((ub-ua)*pow(A,-1,B)%B)
X=(u*t**a-157*(t-1))//A;Y=(u*V-157*t)//B;C=A*V;D=B*t**a
assert C*X-D*Y==157 and gcd(C,D)==gcd(157,C*D)==1
assert gcd(X,D)==gcd(Y,C)==1
# The repeated-prime discriminant family has exactly this many locally square,
# nonzero-product classes. The root-count formula is proved in the note.
x=X%t; chi=pow(x,(t-1)//2,t)
assert x==208859090148017752 and chi==1
N=2 if chi==1 else 0
allowed=(t-3+N)//2
assert allowed==500000000000000039
print('input_prime=',t,'X_mod_t=',x,'legendre_X=1','square_classes_nonzero_Y=',allowed)
print('gcd(X,D)=gcd(Y,C)=1 for all CRT translations: True')
primes=[2,3,5,7,157]+[p for p,e in marks]+[t]
assert len(set(primes))==len(primes)
cong=[]
for q in primes:
 mod=q**5
 if q==2:r=1
 elif q==157:r=121
 else:
  assert D%q==0 and C%q!=0
  xq=X%q
  assert xq!=0
  z=next(z for z in (2,3,4) if z%q not in (0,1,xq))
  r=z-1
 coeff=(r*D-(r+1)*C)%mod
 assert gcd(coeff,q)==1
 k=((r+1)*(Y+r)-r*X)*pow(coeff,-1,mod)%mod
 s=(Y+k*C)*pow(r,-1,mod)%mod
 assert (X+k*D-(r+1)*(s+1))%mod==0
 assert (Y+k*C-r*s)%mod==0
 assert gcd(r*s,q)==1
 if q!=2:assert gcd((r+1)*(s+1),q)==1
 cong.append((k,mod,q,r))
k=0;m=1
for v,mod,q,r in cong:
 assert gcd(m,mod)==1
 k+=m*((v-k)*pow(m,-1,mod)%mod);m*=mod
XX=X+k*D;YY=Y+k*C;delta=(XX-YY-1)**2-4*YY
assert XX%4==0 and YY%2==1 and gcd(XX,D)==gcd(YY,C)==1
assert delta>0 and isqrt(delta)**2!=delta
assert all(k%mod==v for v,mod,q,r in cong)
print('local_prime_count=',len(primes),'precision_exponent=5','k_digits=',len(str(k)))
print('k_sha256=',sha256(str(k).encode()).hexdigest(),'delta_digits=',len(str(delta)),'global_delta_nonsquare=True')
print('all_local_equations_and_units=True','bulk_gcds=1,1','actual_candidate=False')
