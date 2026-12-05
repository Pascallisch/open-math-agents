from fractions import Fraction
from math import gcd,isqrt,prod

v=11011
X=2*v
K=X-1
V=819*v
p0=22037
q0=15165587

def prime(n):
    return n>=2 and all(n%i for i in range(2,isqrt(n)+1))

def outputs(B):
    p=X*B+15
    numerator=p*(X*B-v)-15
    q,rem=divmod(numerator,16)
    assert rem==0
    return p,q

assert outputs(1)==(p0,q0) and prime(p0) and prime(q0)
for z in range(1,64,2):
    b=z*z
    assert ((X*b+15)*(X*b-v))%32==31 and outputs(b)[1]%2==1
print("odd square classes mod 32", sorted({z*z%32 for z in range(1,32,2)}))
print("prime default outputs",p0,q0)
for p in (p0,q0):
    inv=pow(16,-1,p)
    P=X**3+15
    Q=(P*(X**3-v)-15)*inv%p
    assert (P%p,Q)==({p0:(18677,6122), q0:(5615175,6810781)}[p])
    print("exceptional prime",p,"output units",P%p,Q)
cases=0
for a in (0,1,3):
    for b in (0,1,2):
        for n in (1,2,7,8,19,43,2197,3003,22021):
            m=(p0**a)*(q0**b)*n
            special=(p0**a)*(q0**b)
            neutral=16*n
            # Chinese remainder even when the special product equals 1.
            r=-1+neutral*((X+1)*pow(neutral,-1,special)%special) if special>1 else -1+neutral
            assert gcd(r,16*m)==1
            assert (r+1)*(r-X)%(16*m)==0
            fresh=[r+32*m,32*m-1,64*m-1,80*m-1]
            B=prod(t*t for t in fresh)
            sig=prod(1+t+t*t for t in fresh)
            assert (X*B-K*sig-1)%(16*m)==0
            P,Q=outputs(B)
            assert gcd(P*Q,m)==1
            cases+=1
print("mixed prime-power arithmetic controls",cases)
# Independently check a true square extension with actual new primes in one fixed CRT class.
m=11
rs=[p for p in range(175,30000,176) if prime(p)][:4]
assert len(rs)==4 and all(p%176==175 for p in rs)
B=prod(r*r for r in rs)
sig=prod(1+r+r*r for r in rs)
assert (X*B-K*sig-1)%m==0 and gcd(prod(outputs(B)),m)==1
print("true fresh unit progression at modulus 11",rs)
for den in (100,10000,1000000):
    delta=Fraction(1,den)
    I=2-delta
    A=8
    middle=Fraction(3,4*A)
    ideal=I/(delta*(1-middle))
    t=(ideal.numerator//ideal.denominator)+1
    change=I*(Fraction(1,t)+Fraction(1,t*t))
    assert delta/(2*A)<delta-change<delta/A
print("three exact small-deficiency interior interval checks")
