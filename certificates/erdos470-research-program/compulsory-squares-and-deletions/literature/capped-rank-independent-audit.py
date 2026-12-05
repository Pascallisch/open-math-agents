"""Independent cap-one audit: category merges and exact integer comparisons."""
from math import gcd,prod,isqrt
from sys import set_int_max_str_digits
set_int_max_str_digits(0)
N=120000
flags=bytearray(b'\1')*(N+1);flags[:2]=b'\0\0'
for p in range(2,isqrt(N)+1):
 if flags[p]:flags[p*p::p]=b'\0'*(((N-p*p)//p)+1)
P=[p for p in range(11,N+1) if flags[p] and p%3==2 and p!=41]
def f(q):return q*q+q+1
def index_numden(a):return 4*prod(map(f,a)),7*prod(q*q for q in a)
def best(k,omit):
 # For cap one, a rank-k maximizing support is the best of either
 # k non-suppliers or one smallest supplier plus k-1 non-suppliers.
 allow=[q for q in P if q!=omit]
 suppliers=[q for q in allow if f(q)%7==0]
 nonsuppliers=[q for q in allow if f(q)%7!=0]
 a=sorted(nonsuppliers[:k]);b=sorted([suppliers[0]]+nonsuppliers[:k-1])
 an,ad=index_numden(a);bn,bd=index_numden(b)
 return (b,bn,bd) if bn*ad>an*bd else (a,an,ad)
K=2704
S,num,den=best(K,23); assert num>den
prev,pn,pd=best(K-1,23);assert pn<pd
B,bn,bd=best(K,11);assert bn<bd
# Cross-check all exclusions by category replacement, without using model().
allowed=[q for q in P if q!=23]; omitted=set(allowed)-set(S)
alt_any=min(omitted);alt_nonsupplier=min(q for q in omitted if f(q)%7)
fixed=[]
for q in S:
 t=alt_any if f(q)%7==0 else alt_nonsupplier
 if num*q*q*f(t)<=den*f(q)*t*t:fixed.append(q)
assert len(fixed)==2251
# A rank-K prefix bounded above by the optimum K-1 support gives last prime ceiling.
C=pn;D=pd-pn
bound=(C+isqrt(C*C+4*C*D))//(2*D)
assert bound==106069
W=prod(fixed);F=prod(map(f,fixed));M=F//gcd(7,F)
assert gcd(W,M)==1
res=(-3*pow(W*W,-1,M))%M
upper=bound**(2*(K-len(fixed)))
assert upper<res
print('omit23 rank2703 deficient:',pn<pd,'rank2704 abundant:',num>den)
print('omit11 best rank2704 deficient:',bn<bd,'best first supplier',[q for q in B if f(q)%7==0])
print('replacements:',alt_any,alt_nonsupplier,'forced:',len(fixed),'last bound:',bound)
print('modulus digits:',len(str(M)),'residue digits:',len(str(res)),'square bound digits:',len(str(upper)),'excluded:',upper<res)
