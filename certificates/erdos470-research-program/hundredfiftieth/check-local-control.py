from math import gcd,isqrt,prod

A,B=8633,8064
r,a=900525497,511
qs=[278466049,31409281]
factors=[
 [3,79,1723,189893843101],
 [3,328847654782081],
]
r1=[2,3,103,1457161]
all_values=[r,617,*qs,*r1,*factors[0],*factors[1]]
M=isqrt(max(all_values));bits=bytearray(b'\1')*(M+1);bits[:2]=b'\0\0'
for p in range(2,isqrt(M)+1):
    if bits[p]:bits[p*p::p]=b'\0'*((M-p*p)//p+1)
primes=[p for p in range(2,M+1) if bits[p]]
for n in all_values:
    assert all(n%p for p in primes if p*p<=n),n
assert prod(r1)==r+1 and all(l==2 or pow(-A,(l-1)//2,l)==1 for l in r1)
for q,ls in zip(qs,factors):
    assert prod(ls)==1+q+q*q and all(pow(A*r,(l-1)//2,l)==1 for l in ls)
V=r**a*prod(q*q for q in qs)
sig=(r**(a+1)-1)//(r-1)*prod(q*q+q+1 for q in qs)
assert gcd(V,906465)==gcd(sig,V)==1
assert (V%B,sig%89,sig%97)==(5513,28,82)
assert (A*V-B*sig)%(A*B)==1 and A*V-B*sig>1
assert (r*r+1)%617==0 and pow(2*A,308,617)==616
print('exact local congruences and factor primality checked; forbidden level-two output 617; not an exact predecessor')
