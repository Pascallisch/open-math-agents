"""Certify all seed banks through 151 and reconstruct a surviving 11-class unit control."""
from fractions import Fraction as F
from hashlib import sha256
from math import gcd, isqrt, prod

P=225
DIVS=[1,3,5,9,15,25,45,75,225]

def isprime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))

def digits(coins):
    out={0:()}
    for d in coins:
        out.update({t+d:w+(d,) for t,w in tuple(out.items()) if t+d not in out})
    return out

U=digits(DIVS)
bits=sum(1<<v for v in U)

def seed(r):
    reps=[min(v for v in U if v%r==i) for i in range(r)]
    two=0
    for v in U:
        two |= bits<<(r*v)
    lo=hi=18*r
    assert two>>lo&1
    while lo>0 and two>>(lo-1)&1:
        lo-=1
    while two>>(hi+1)&1:
        hi+=1
    return reps,lo,hi

def witness(r,k,y):
    B=r**k
    assert 15*B<=y<=22*B
    reps,left,right=seed(r)
    chosen=[]
    power=1
    for unused in range(k-1):
        v=reps[y%r]
        chosen.extend(power*d for d in U[v])
        y=(y-v)//r
        power*=r
    assert left<=y<=right
    end=next((lo,hi) for lo in U for hi in U if lo+r*hi==y)
    chosen.extend(power*d for d in U[end[0]])
    chosen.extend(power*r*d for d in U[end[1]])
    return chosen

def moving_cutoff_control():
    base, height, q = 31, 2, 23
    B = base**height
    first, second = 6733, 45299621
    assert isprime(first) and isprime(second)
    assert 7*B+1 < first <= 7*B*(q+1)+1
    assert 7*B*(1+first)+1 < second <= 7*B*(q+1)*(1+first)+1
    A0 = first*second**2
    selected = {1}
    divisors = {1}
    for prime, exponent in ((first,1),(second,2)):
        full = divisors | {q*d for d in divisors}
        expanded = {prime**j*d for j in range(exponent) for d in full}
        selected = expanded | {prime**exponent*d for d in selected}
        divisors = {prime**j*d for j in range(exponent+1) for d in divisors}
    cover = 0
    for d in sorted(selected):
        assert d<=cover+1
        cover+=7*B*d
    total = sum(selected)
    assert 6*total<7*A0 and cover==7*B*total
    target = 18*A0*B-3*B
    remainder = target-15*B*total
    coins = []
    for weight in sorted(selected,reverse=True):
        choice = min(7*B,remainder//weight)
        remainder-=weight*choice
        coins.extend(weight*d for d in witness(base,height,15*B+choice))
    assert remainder==0 and sum(coins)==target and len(coins)==len(set(coins))
    assert all(225*q*B*A0%d==0 for d in coins)
    core_index = F(403,225)*F(q*q+q+1,q*q)*F(B+base+1,B)
    for prime, exponent in ((first,2),(second,4)):
        core_index*=sum((F(1,prime**j) for j in range(exponent+1)),F(0))
    assert core_index<F(194,100)
    print("two moving-cutoff enlargements",first,second,"weight sum",total,
          "coprime quotient",A0,"distinct physical coefficients",len(coins))

def main():
    primes=[p for p in range(7,152) if isprime(p)]
    assert len(U)==326
    banks={}
    for p in primes:
        reps,l,u=seed(p)
        low=F(l,p)+F(max(reps),p*(p-1))
        high=F(u,p)
        assert low<15 and high>=22
        banks[p]=(low,high)
    worst_low=max(primes,key=lambda p:banks[p][0])
    worst_high=min(primes,key=lambda p:banks[p][1])
    print("all",len(primes),"prime banks through 151; max lower",banks[worst_low][0],"at",worst_low,
          "min upper",banks[worst_high][1],"at",worst_high)
    assert set(range(157))-{v%157 for v in U}=={22,67}
    bigq=1_000_000_007
    assert isprime(bigq) and isprime((bigq-1)//2)
    for p in (157,163):
        assert pow(p,(bigq-1)//2,bigq)==bigq-1
    assert pow(167,(bigq-1)//2,bigq)==1
    q=107
    r=11
    k=52
    t=661*q
    v=(2-t)//3
    a=2076313229496450
    A=(6*(a+t)**2+2*t*t-3*t-5)//18
    S=2*A-1
    u=6*A-3+2*v
    p,z=u-a,u+a+2*t
    C=v+v*(v-1)*(5-8*v)
    L=a+3-2*v+75*q*C
    assert (S%403,p%225,q%225,(3*p+10)%q)==(0,154,107,0)
    assert t%q==a%q==0 and (a+t)%(q*q)==0 and a%450==0
    assert S*(1+p+u+z+p*u+p*z+u*z)-p*u*z==S+C
    assert 6*L<=A and C>0 and gcd(A,r*q*15)==1
    B=r**k
    assert pow(r,53,q)==1 and B>=4*(q+1) and A<=7*B+1
    assert u%4657==0 and z%131==0
    target=3*(p-75*q*C)*B
    X=15*B+(target-15*B)%A
    Y=(target-X)//A
    small=witness(r,k,X)
    high=[A*c for c in witness(r,k,Y)]
    coins=sorted(small+high)
    assert len(coins)==len(set(coins))
    assert sum(coins)==target and all(225*q*B*A%c==0 for c in coins)
    dig=sha256(('\n'.join(map(str,coins))+'\n').encode()).hexdigest()
    Uex=F(S*(p+1)*(u+1)*(z+1),S+C)
    assert B<Uex<157**52 and Uex>A**3
    assert all(A%d for d in range(2,5001)) and A<5000**9
    model_index_cap=F(403,225)*F(q*q+q+1,q*q)*F(11,10)*F(5000,4999)**8
    assert model_index_cap<F(1993,1000) and F(1993,1000)<F(2*A-1,A)
    out=(11**53-1)//10
    assert out%q==0 and (out//q)%q!=0 and out%53!=0
    G=out//q
    assert gcd(G,A*S)==1 and G%106==1 and G%4==3
    print("surviving q=107, donor 11, S mod 403",S%403,"unit counts",len(small),len(high),"SHA256",dig)
    print("same target: 11^52 < U < 157^52; nominal square index < 1.993; u divisible by 4657, z by 131")
    print("large input cofactor =",G,"; coprime to A*S, congruent 3 modulo 4 and 1 modulo 106")
    moving_cutoff_control()

if __name__=='__main__':
    main()
