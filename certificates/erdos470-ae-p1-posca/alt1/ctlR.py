"""Lemma R planted controls, generic d, LARGE p and r, exact integers.
Construct: pick odd core A (random large odd), s = random in (A, 2A) so D=2A-s>0 small relative, primes p<r large, a,c in [2,5].
d := 2A p^a r^c - s σ(p^a) σ(r^c)  (generic; keep d>0 and E_a>d).  Then check:
  (R1) Z σ(r^{c-1}) = D(E_a - d)   with Z = be - al(r-1)
  (R2) E_a σ(r^c) - 2A p^a σ(r^{c-1}) = d
  (U)  r == floor(be/al)+1 when E_a>d and be/al>16/9
  (S)  roots_c recovers (r,c) at that d
Negative controls: perturb d by +-1 -> R1/R2 must fail.
Physical-core variant: A=H_1 with s=σ(H_1) fixed: choose p,r near s/D scale so d>0."""
import sys, random; sys.path.insert(0,'../p27')
from gmpy2 import mpz, next_prime, is_prime
from alt1 import S,E,roots_c
from core1 import A_of
random.seed(4701)
def test(A,s,p,a,r,c):
    D=2*A-s; d=2*A*p**a*r**c - s*S(p,a)*S(r,c)
    Ea=E(D,s,p,a)
    if d<=0 or Ea<=0: return None
    al=D*Ea; be=s*D*S(p,a); assert be==s*Ea+2*A*s*S(p,a-1)
    Z=be-al*(r-1)
    R1 = Z*S(r,c-1)==D*(Ea-d); R2 = Ea*S(r,c)-2*A*p**a*S(r,c-1)==d
    N1 = Z*S(r,c-1)!=D*(Ea-(d+1)) and Ea*S(r,c)-2*A*p**a*S(r,c-1)!=d-1
    U = (r==be//al+1) if (be*9>16*al and Ea>d) else None
    h,_,_=roots_c(A,s,D,p,a,d=d); Sv=any(x['r']==r and x['c']==c for x in h)
    return R1,R2,N1,U,Sv
res=[];
# generic: A ~ 1e30, D ~ A/1e6 so s/D ~ 1e6; p,r just above s/D (needed for d>0 small-ish)
for _ in range(400):
    A=mpz(random.randrange(10**30,10**31))|1; D=A//random.randint(10**5,10**7); s=2*A-D
    T=s//D
    p=next_prime(2*T+random.randint(2,T//8)); r=next_prime(2*T+random.randint(2,T//4))
    if p==r: continue
    if random.random()<0.5: p,r=r,p
    a,c=random.randint(2,5),random.randint(2,5)
    t=test(A,s,p,a,r,c)
    if t: res.append(t)
# physical core H_1 with planted generic d
A1,s1,D1=A_of(1); T1=s1//D1
for _ in range(100):
    p=next_prime(2*T1+random.randint(2,T1//8)); r=next_prime(2*T1+random.randint(2,T1//4))
    if p==r: continue
    a,c=random.randint(2,4),random.randint(2,4)
    t=test(A1,s1,p,a,r,c)
    if t: res.append(t)
n=len(res)
nU=0
print('planted controls tested:',n,
 ' R1 ok',sum(t[0] for t in res),' R2 ok',sum(t[1] for t in res),' negatives rejected',sum(t[2] for t in res),
 ' uniqueness r=floor(rho)+1 ok',sum(t[3] is True for t in res),'/',sum(t[3] is not None for t in res),
 ' solver recovered',sum(t[4] for t in res))
