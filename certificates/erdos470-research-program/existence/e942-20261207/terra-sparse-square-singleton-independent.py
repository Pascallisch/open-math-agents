from math import prod,isqrt
from fractions import Fraction
from time import monotonic
blocks=[(3,2),(5,1),(7,1),(317,4),(967,1),(991,1),(997,1),(1033,1),(1051,1),(1087,1),(1951,1),(68311,1),(173592403,1),(88494327859513,1)]
H=prod(p**e for p,e in blocks); S=prod(sum(p**j for j in range(e+1)) for p,e in blocks)
d=2*H-S;assert d>0
T=Fraction(2*H,d);n=T.numerator//T.denominator;U=100088415978312721
assert n==100088415977033525 and n%25==0 and Fraction(1,2)<T-n<Fraction(3,5) and T<U
assert S%6==0;P=S//6;cut=20000
rmax=2*U-2
caps=(8*U**4-1)//cut
print('n=',n,'near_width=',cut,'r_max=',rmax,'far_L_cap=',caps,flush=True)

for E,C in ((630,1301721088135499248168894707573075963022345323158603359554877),(942,2249424617436771153719537989596098186945696309716766135217665)):
 start=monotonic();near_divisible=0;near_s_gt_r=[];far_roots=[];solutions=[];lower_out=0;upper_out=0;bisected=0
 assert C>16*U**3+4*U**2 and (2*H*C+E)%S==0 and (2*H*P)%S==0
 for r in range(n+1,n+cut+1):
  numerator=S*(r*r+r+1)-E;den=d*r*r-S*(r+1)
  assert den>0
  s,rem=divmod(numerator,den)
  if rem==0:
   near_divisible+=1
   if s>r:
    near_s_gt_r.append((r,s))
    if S*(r*r+r+1)*(s+1)-2*H*r*r*s==E:solutions.append(('near',r,s))
 kmax=(caps-C)//P
 for k in range(kmax+1):
  L=C+k*P;J=(2*H*L+E)//S
  def poly(r):return r**4+r**3+(1-(J-L))*r*r+L*r+L
  lo=n+cut+1;hi=rmax
  if poly(lo)<0:
   lower_out+=1;continue
  if poly(hi)>0:
   upper_out+=1;continue
  bisected+=1
  while lo<hi:
   mid=(lo+hi)//2
   if poly(mid)>0:lo=mid+1
   else:hi=mid
  r=lo
  if poly(r)==0:
   far_roots.append((k,r))
   s,rem=divmod(L,r*r)
   if rem==0 and s>r and S*(r*r+r+1)*(s+1)-2*H*r*r*s==E:
    solutions.append(('far',r,s))
 print('E=',E,'near_positions=',cut,'near_exact_quotients=',near_divisible,'near_s_gt_r=',len(near_s_gt_r),'far_k_max=',kmax,'far_k_tested=',kmax+1,'far_lower_out=',lower_out,'far_upper_out=',upper_out,'far_bisected=',bisected,'far_integer_roots=',len(far_roots),'exact_integer_solutions=',len(solutions),'seconds=',round(monotonic()-start,3),flush=True)
 if near_s_gt_r: print('near_pairs=',near_s_gt_r,flush=True)
 if far_roots:print('far_roots=',far_roots,flush=True)
 if solutions:print('solutions=',solutions,flush=True)
 assert not solutions
