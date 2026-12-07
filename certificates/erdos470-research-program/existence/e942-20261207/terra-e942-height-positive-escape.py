from math import gcd,isqrt,lcm,prod

def trial(n):return n>=2 and all(n%i for i in range(2,isqrt(n)+1))
def pock(n,qs):
 F=prod(qs)
 assert all(trial(q) and (n-1)%q==0 for q in qs)
 assert F>isqrt(n) and (n-1)%F==0 and pow(2,n-1,n)==1
 assert all(gcd(pow(2,(n-1)//q,n)-1,n)==1 for q in qs)
def geom(x,n,m):
 p,s=1,0;bp,bs=x%m,1
 while n:
  if n&1:s=(s+p*bs)%m;p=p*bp%m
  bs=bs*(1+bp)%m;bp=bp*bp%m;n//=2
 return s
marks=[(317,4),(631,1),(1423,1),(1447,1),(1453,1),(1471,1),(1531,1),(1543,1),(1319,2),(163417,1),(17751121,1)]
H=prod(q**e for q,e in marks);S=prod(sum(q**j for j in range(e+1)) for q,e in marks)
A=104*S;B=105*H;t=1000000000000000079;r=1093;q=68581
assert trial(r) and trial(q) and all(trial(p) for p,e in marks)
pock(t,(20658596041813,))
assert gcd(H,S)==gcd(S,105*157)==1
assert gcd(t*r,H*S)==gcd(t,r)==1
assert gcd(r+1,105*157*H*t)==1
assert B*(t-1)-A*t>0 and A*(r+1)-B*r>0
primes=sorted(set([3,5,7,157,r,q]+[p for p,e in marks]))
E=lcm(*[p*(p-1) for p in primes])
assert E%2==0
assert all(gcd(t,p)==1 and geom(t,E+1,p)==1 for p in primes)
assert (B*r-A*(r+1))%q==0
N=(A*(r+1)-157)%q
assert N==45269
assert E==4969033592400613817972717014461008702950048187153102581071704113814167481236080
print('t=',t,'r=',r,'q=',q,'all_certified_prime=True')
print('height_step=',E,'height_moduli_output_all_1=True')
print('saturated_prefix_deficient=True prefix_plus_r_above_threshold=True')
print('for_all_positive_multiples_height and all s: F_mod_q=',N)
print('Dirichlet fresh s classes provide genuine positive-residual controls with both gcds')
