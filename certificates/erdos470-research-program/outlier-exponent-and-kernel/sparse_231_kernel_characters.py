#!/usr/bin/env python3
from math import gcd,isqrt,prod

def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def chi(a,p):
 assert prime(p)
 v=pow(a%p,(p-1)//2,p)
 return -1 if v==p-1 else v
# Singleton r: two individually inert factors but split product.
r=4987
assert prime(r) and r%120==67 and r+1==4*29*43
assert chi(77,29)==chi(77,43)==-1
assert chi(77,29)*chi(77,43)==1
assert 1507%120==67 and 1507%29==28 and gcd(1507,3480)==1
print('singleton r',r,'r+1',r+1,'two inert factors',29,43,'product character',1)
# The second odd kernel base flips both factors, and its own output passes too.
s=270601;K=r*s
assert prime(s) and prime(135301) and s+1==2*135301
assert s%24==1 and s%29==s%43==2 and gcd(K,(r+1)*(s+1))==1
assert K==1349487187 and (K%3,K%8,K%5)==(1,3,2)
assert chi(77*s,29)==chi(77*s,43)==chi(77*r,135301)==1
print('two-base local kernel',r,s,'K',K,'odd output factors',29,43,135301,'all split')
# Genuine arithmetic control, not a solution of the cofactor equation.
r=67;a=5237;b=7321;x=a*b
for z in (r,a,b,3,17,31,79,347233,576391):assert prime(z)
A=a*a+a+1;B=b*b+b+1
assert A==79*347233 and B==3*31*576391
S=(r+1)*A*B;t=r*x*x;N=231*t;SN=384*S
assert (x,t,S)==(38340077,98487420792517243,99990130693154388)
assert t%512==123 and t%3==1 and S%3==0
assert gcd(t,S)==1 and gcd(t,1155)==1 and (77*x*x-1)%(r+1)==0
assert (64*S-77*t-1)%(3*5*7*11*512)==0
for ell in (3,17,31,79,347233,576391):assert chi(-77*r,ell)==1
assert N==22750594203071483133 and SN==38396210186171284992
assert SN-2*N==-7104978219971681274<0
print('local control r,x,t,sigma(t),actual excess',r,x,t,S,SN-2*N)
