from math import prod,gcd,isqrt
from hashlib import sha256
import sys
sys.set_int_max_str_digits(0)
def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def pock(n,qs):
 F=prod(qs)
 assert all(prime(q) and (n-1)%q==0 for q in qs)
 assert F>isqrt(n) and (n-1)%F==0 and pow(2,n-1,n)==1
 assert all(gcd(pow(2,(n-1)//q,n)-1,n)==1 for q in qs)
def seed(ps):
 assert all(prime(q) for q in ps+[317])
 G=317**4*prod(ps); S=sum(317**j for j in range(5))*prod(q+1 for q in ps)
 assert gcd(G,S)==gcd(S,105*157)==1
 return G,S

t=1000000000000000079;pock(t,(20658596041813,));a=930;V=(t**(a+1)-1)//(t-1)
for last,n,cut,expect_r in ((1087,1896,16207634,1897),(1093,1878,16663073,1879)):
 G,S=seed([967,991,997,1033,1051,last]);A=104*S;B=105*G;d0=B-A; h=(n+1)*B-(n+2)*A
 assert d0>0 and A-157>n*d0 and h>0 and (n+1)*B//h+1==cut and t>=cut
 Q=G*t**a;sig=S*V;C=104*sig;d=B*t**a-C;W=C-n*d
 assert d>0 and C-157>n*d and C<(n+1)*d and 0<W<d
 assert gcd(Q,sig)==gcd(sig,105*157)==1
 assert expect_r==n+1 and Q%expect_r
 print('last=',last,'G=',G,'sigma=',S,'window_n=',n,'t_floor=',cut,'physical_digits=',len(str(Q)),'gcds=1,1')
 if last==1087:
  assert expect_r==7*271 and not prime(expect_r)
  print('only_e_ge_2_base=',expect_r,'composite=True')
 else:
  assert prime(expect_r)
  K=(expect_r**3-1)*A-n*expect_r**2*B
  assert K==1778022431768453257030216739572782 and K>n*157
  print('uniform_r_squared_coefficient=',K,'larger_than_n_shift=True')
  power,rem=divmod(C+n*157,W)
  assert power==2384 and rem>0 and power<expect_r**2
  print('only_e_ge_2_base=',expect_r,'prime=True','power_quotient=',power,'nonzero_remainder=True','less_than_r_squared=True')
  print('remainder_sha256=',sha256(rem.to_bytes((rem.bit_length()+7)//8,'big')).hexdigest())
  completed_Q=Q*expect_r**4; completed_sig=sig*sum(expect_r**j for j in range(5))
  F=104*completed_sig-105*completed_Q-157; E=624*completed_sig-630*completed_Q
  assert gcd(completed_Q,completed_sig)==gcd(completed_sig,105*157)==1 and F>0 and E==942+6*F
  print('completed_exceptional_r_power=4 gcds=1,1 true_F_positive=True actual_E_gt_942=True')
  print('F_sha256=',sha256(F.to_bytes((F.bit_length()+7)//8,'big')).hexdigest())
# Planted exact coefficient control, not a physical E942 seed.
A=9778;B=14265;t=101;a=2;n=2;r=3;e=2;k=157
V=(t**(a+1)-1)//(t-1);C=A*V;D=B*t**a;d=D-C;W=C-n*d
assert A-k>n*(B-A) and (n+1)*B-(n+2)*A>0
assert t*((n+1)*B-(n+2)*A)>(n+1)*B
assert n*d<C-k<C<(n+1)*d and W*r**e==C+n*k
assert C*sum(r**j for j in range(e+1))==D*r**e+k
print('planted A=9778 B=14265 t=101 a=2 r=3 e=2 true_shift=157 exact=True')
