"""Exact rounded-product rank bounds after the 100000 common-base theorem."""
from fractions import Fraction as F
from math import isqrt,prod
from pathlib import Path

def base(l0):
    K=2**33-1
    mom=prod(F(p+1,p) for p in (3,7,31,127))
    mom*=prod(F(p**3+p*p+p+1,p**3) for p in (8191,131071,524287,2147483647))
    tau=F(4,3*K)+F(16,15*K*K)+F(2*l0,(2*l0-1)*(l0-1))
    return mom/(1-tau)

def primes(N):
    s=bytearray(b'\1')*(N+1);s[:2]=b'\0\0'
    for q in range(2,isqrt(N)+1):
        if s[q]:s[q*q::q]=b'\0'*((N-q*q)//q+1)
    return [p for p in range(100001,N+1) if s[p]]

S=10**12
def ceil(x):return (x.numerator+x.denominator-1)//x.denominator

cases=[('one base 3',base(1093)*F(9,8),1),
       ('one base 5',base(19531)*F(5,4),1),
       ('one other small base',base(317)*F(11,10),1),
       ('no small base',base(317),0)]
ps=primes(3000000)
assert ps[0]==100003

def after_constant(B,scale,minp):
    c=ceil(scale*B);n=0
    while c<2*scale:
        c=(c*minp+minp-2)//(minp-1);n+=1
    return n

def after_distinct(B,ps,scale):
    c=ceil(scale*B)
    for n,q in enumerate(ps,1):
        old=c
        c=(c*q+q-2)//(q-1)
        if c>=2*scale:return n,q,old
    raise AssertionError('need upper list covering enough primes')

def verify_logs(B,prefix):
    # Independent upper product by integer upper sum of logarithms.
    D=10**15
    z=(2-B)/(2+B)
    # lower bound for log(2/B) by positive atanh partial sum.
    L=2*sum((z**(2*i+1)/(2*i+1) for i in range(12)),F(0))
    v=0
    for p in prefix:
        # This log is log(1/(1-1/p)), use four terms and safe remainder.
        # Bound tail sum_{k>=5} (1/p)^k/k by geometric with denominator 5.
        upper=F(1,p)+F(1,2*p*p)+F(1,3*p**3)+F(1,4*p**4)+F(1,5*p**4*(p-1))
        v+=ceil(D*upper)
    return F(v,D)<L

for name,B,c in cases:
    m,q,last=after_distinct(B,ps,S)
    assert verify_logs(B,ps[:m-1])
    print(name,'with uniform prime cost needs',c+after_constant(B,S,ps[0]),
          'with distinct primes needs',c+m,'last bound prime',q)
