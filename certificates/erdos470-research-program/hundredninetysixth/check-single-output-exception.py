"""The 31 exception and its exact semiperfect core; independent small budgets."""
from fractions import Fraction as F
from math import isqrt, prod

def prime(n):
 return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def sigma(p,e):
 return (p**(e+1)-1)//(p-1)
def pool(l,A,B):
 return {2**a*l**b-1 for a in range(1,A) for b in range(B) if prime(2**a*l**b-1)}
def ltail(l,A,B):
 # Sum over a>=A,b>=0 or a>=1,b>=B.
 return 2*F(l,l-1)*(F(1,2**(A-1))+F(1,l**B))

m31=pool(31,15,4)
primes=(3,7,31,61,127,991)
assert set(primes)<=m31 and 5 not in m31
# In the even candidates, exact inversion finds only p=5,e=2,u=1.
# Here we independently enumerate u and get integer roots by binary search.
even=[]
for e in (2,4):
 for u in range(1,6*e+1):
  n=31**u; lo=0; hi=31**6+1
  while hi-lo>1:
   a=(lo+hi)//2
   if a**e<=n:lo=a
   else:hi=a
  if lo>=3 and lo%2 and sigma(lo,e)==n: even.append((lo,e,u))
assert even==[(5,2,1)]
t=ltail(31,15,4)+F(6,31**6)/(1-F(1,31))
ceil=prod(F(p+1,p) for p in m31)*F(31,25)/(1-t)
assert ceil*F(991,992)<2
assert all(ceil*F(p,p+1)<2 for p in primes)
assert ceil*F(25,31)<2
N=25*prod(primes);E=31*prod(p+1 for p in primes)-2*N
D=[9439275,215047,217,35,3,1]
assert len(D)==len(set(D)) and all(0<d<N and N%d==0 for d in D) and sum(D)==E
print('31 primes in finite singleton pool',len(m31),'all-allowed cap',float(ceil),'omit 991 cap',float(ceil*F(991,992)))
print('31 semiperfect core',N,'excess',E,'divisors',D)
b=pool(3,16,12)-{3}
assert sum(F(1,p) for p in b)+ltail(3,16,12)<F(33,50)
print('3 sole-output without input 3: reciprocal sum <33/50, count',len(b))
# Uniform large sole-output prime with at most one even block (no early cubed Mersenne).
m0=prod(F(p+1,p) for p in (3,7,31,127))
r=F(1,2048)/(1-F(1,2048))*F(4,3)+F(1,2048**2)/(1-F(1,2048))**2*F(16,15)
assert m0/(1-r)<F(159,100)
assert F(159,100)*F(5,4)*F(300,299)<2
