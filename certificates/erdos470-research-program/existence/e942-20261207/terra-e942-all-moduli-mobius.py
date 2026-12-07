from math import gcd,isqrt,prod
from hashlib import sha256

def trial(n):return n>=2 and all(n%i for i in range(2,isqrt(n)+1))
def pock(n,qs):
 F=prod(qs)
 assert all(trial(q) and (n-1)%q==0 for q in qs)
 assert F>isqrt(n) and (n-1)%F==0 and pow(2,n-1,n)==1
 assert all(gcd(pow(2,(n-1)//q,n)-1,n)==1 for q in qs)
marks=[(317,4),(631,1),(1423,1),(1447,1),(1453,1),(1471,1),(1531,1),(1543,1),(1319,2),(163417,1),(17751121,1)]
H=prod(p**e for p,e in marks);S=prod(sum(p**j for j in range(e+1)) for p,e in marks)
t=1000000000000000079;pock(t,(20658596041813,))
Q=H*t*t;sigma=S*(1+t+t*t);C=104*sigma;D=105*Q
assert gcd(C,D)==gcd(157,C*D)==1 and gcd(Q,sigma)==gcd(sigma,105*157)==1 and D>C
A=104*S;B=105*H;V=1+t+t*t
ua=157*(t-1)*pow(t*t,-1,A)%A;ub=157*t*pow(V,-1,B)%B
u=ua+A*((ub-ua)*pow(A,-1,B)%B)
X=(u*t*t-157*(t-1))//A;Y=(u*V-157*t)//B
assert C*X-D*Y==157
small=[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,157]
primes=small+[p for p,e in marks]+[t]
assert len(primes)==len(set(primes))
cong=[]
for ell in primes:
 if ell==2:
  r=1
 else:
  candidates=range(1,ell) if ell<7 else range(1,7)
  r=next(r for r in candidates if r%ell and (r+1)%ell and (C*(r+1)-157)%ell and (D*r-157)%ell and ((D-C)*r-C)%ell)
 mod=ell**3
 denominator=((D-C)*r-C)%mod
 assert gcd(denominator,ell)==1
 s=((C*(r+1)-157)*pow(denominator,-1,mod))%mod
 assert (C*(r+1)*(s+1)-D*r*s-157)%mod==0
 assert gcd(r*s,ell)==1
 if ell!=2:assert gcd((r+1)*(s+1),ell)==1
 if gcd(D,ell)==1: k=((r+1)*(s+1)-X)*pow(D,-1,mod)%mod
 else: k=(r*s-Y)*pow(C,-1,mod)%mod
 assert (X+k*D-(r+1)*(s+1))%mod==0 and (Y+k*C-r*s)%mod==0
 cong.append((k,mod))
k=0;m=1
for a,mod in cong:
 assert gcd(m,mod)==1
 k+=m*((a-k)*pow(m,-1,mod)%mod);m*=mod
Xk=X+k*D;Yk=Y+k*C;delta=(Xk-Yk-1)**2-4*Yk
assert gcd(Xk,D)==gcd(Yk,C)==1 and Xk%4==0 and Yk%2==1
assert delta>0 and isqrt(delta)**2!=delta
print('prefix_deficient=True project_gcds=1,1 repeated_t_certified=True')
print('moduli_primes=',len(primes),'power_each=3','all_Mobius_units_and_equations=True')
print('CRT_k_digits=',len(str(k)),'CRT_k_sha256=',sha256(str(k).encode()).hexdigest())
print('global_discriminant_digits=',len(str(delta)),'nonsquare=True physical_terminal_pair=False')
