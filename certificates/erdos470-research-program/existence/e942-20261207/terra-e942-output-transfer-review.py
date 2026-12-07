from math import gcd,isqrt,prod,lcm

def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
P=[967,991,997,1033,1051,1087,1093,1117,1123,1153,1171]
assert all(prime(p) for p in P)
Q=prod(P);sigma=prod(p+1 for p in P);f=104*sigma-105*Q
assert f>0 and gcd(Q,sigma)==gcd(sigma,105*157)==1
assert all(104*(sigma//(p+1))<105*(Q//p) for p in P)
mark=P[-1];M=Q//mark;J=M;C=M//J
assert C==1 and (104*sigma-157)%C==0
Z=(f-157)//C
assert Z!=0 and abs(Z)<105*J and 157<=105*M
passers=[]
for p in P:
 S=p+1
 direct=(105*Q+157)%S==0
 inverse=(105*(Q//p)+157*p)%S==0
 transfer=Z%S==0
 assert direct==inverse==transfer
 if direct:passers.append(p)
assert not passers
# Direct control for overlapping outputs: no pairwise-coprimality assumption.
assert prime(991) and prime(3967) and 3968==4*992
assert gcd(991*3967,992*3968)==gcd(992*3968,105*157)==1
print('singleton_control_bases=',P,'h=',len(P),'C=',C,'j=',10)
print('f=',f,'Z_nonzero_and_abs_lt_105J=True','all_outputs_reject=True')
print('test_inverse_equivalence=True','relative_primitive=True','project_gcds=1,1')
print('overlap_control_sigma991=992 sigma3967=3968 lcm=',lcm(992,3968))
print('control lacks mandatory 317 and is not an E942 candidate')
