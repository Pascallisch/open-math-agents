#!/usr/bin/env python3
from math import gcd,isqrt,prod

def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def v2(n):return (n&-n).bit_length()-1
q=7971085218793;fs={2:3,3:1,67:1,521:1,9514669:1}
assert prod(p**e for p,e in fs.items())==q-1 and all(prime(p) for p in fs)
assert pow(10,q-1,q)==1 and all(gcd(pow(10,(q-1)//p,q)-1,q)==1 for p in fs)
assert all(prime(p) for p in (47,61,67)) and q%3==1
U=67*q;S=68*(q+1);M=47*61*U;SM=48*62*S
assert U==534062709659131 and S==542033794877992
assert U%1984==1083 and U%20==11 and U%7==2 and U%3==1 and S%3==1
assert (S%47,S%61)==(14,40) and gcd(M,SM)==1
assert v2(M-1)==6+v2(68)+v2(q+1)==9
assert (2867*U-1984*S)==455762739554792449
assert (3*M-4)%59==0 and (3*M-2)%613==0 and (3*M+2)%13==0
assert all(prime(p) for p in (59,613,13))
print('q certified by Lucas witness 10:',q)
print('U:',U,'sigmaU:',S,'M:',M,'gcd(M,sigmaM):',gcd(M,SM))
print('normalized residual:',2867*U-1984*S,'v2(M−1):',v2(M-1))
print('3M−4,3M−2,3M+2 have divisors 59,613,13')
