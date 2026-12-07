"""Reconstruct the four reported exact prime divisors of the two E942 resultants."""
from math import isqrt, prod
H=334327308492315994556868331522501109405319923070673
S=337541994150894980134074313910589794092818781700096
q=345874484812139
for seed,h,s,primes,ndig in [('trap',H,S,(1187,238943417263),406),
        ('square',H*q*q,S*(q*q+q+1),(1827773137,3653830023941),632)]:
    A,B=104*s,105*h
    K,T=B*(A-157),157*(B-A)
    L=K**4+157*A*(K-T)*(K*K+T*T)
    assert all(p%2 and all(p%i for i in range(3,isqrt(p)+1,2)) for p in primes)
    z,rem=divmod(L,prod(primes))
    assert rem==0 and len(str(z))==ndig and pow(2,z-1,z)!=1
    print(seed,primes,ndig,'composite residual')
