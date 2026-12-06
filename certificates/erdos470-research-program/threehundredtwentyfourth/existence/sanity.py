from sympy import divisor_sigma,primerange
from fractions import Fraction
from math import gcd
# Independently check exact endpoint identities and all bound directions on
# actual square cores across A<0, A>0/H<0 and A>0/H>0 branches.
for m,p,q,a in [(1547,3,127,3),(1,3,7,3),(91,3,17,3)]:
 M=m*m;s=int(divisor_sigma(M));d=2*M-s;X=p**a;A=d*p-2*M
 G=sum(p**i for i in range(a+1));S1=s*G;D1=2*M*X-S1
 assert D1>0
 direct=Fraction(S1*(q+1)-6,D1*q-S1)
 C=s*(q+1);F=6*(p-1);H=s*p-A*q
 rational=Fraction(p*C*X-C-F,C-H*X)
 assert direct==rational
 if A<0:assert -A*X<s and p==2*M//d
 if A>0 and H>0:assert X<C/H
 if A>0 and H<0:
  J=-H;R=(p*C-1)//J;assert X<=C*(R+1)+F
 print('identity',m,p,q,a,'A',A,'H',H,'rational r',direct)
# Separate direct brute-force box: no saturation or polynomial endpoint code.
# To compare with pilot199.out restrict to ordered integral r and same exact
# mandatory gcd, 5-free and fresh conditions; exponent cap is only for this test.
P=list(primerange(3,128));hits=[];trials=0
for m in range(1,200,2):
 if m%5==0:continue
 M=m*m;s=int(divisor_sigma(M));d=2*M-s
 if d<=0 or 6%gcd(M,s):continue
 for p in P:
  if p==5 or m%p==0 or (p>3 and s%p==0):continue
  for a in (3,5,7,9):
   X=p**a;G=sum(p**i for i in range(a+1));S1=s*G;D1=2*M*X-S1
   if D1<=0:continue
   for q in P:
    if q<=p or q==5 or m%q==0 or S1%q==0:continue
    den=D1*q-S1;num=S1*(q+1)-6
    if den<=0 or num<=0:continue
    trials+=1
    if num%den==0 and num//den>q:hits.append((m,p,a,q,num//den))
print('bounded independent box', 'q_trials',trials,'ordered integral endpoints',hits)
assert not hits
