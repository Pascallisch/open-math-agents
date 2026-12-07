"""Literal positive unit certificates and an all-height negative supplier control."""
from fractions import Fraction
from hashlib import sha256
from math import gcd, isqrt


def prime_by_trial(n):
    return n >= 2 and all(n % x for x in range(2, isqrt(n)+1))


def proper_divisors(n):
    return [x for x in range(1,n) if n % x == 0]


def literal_base():
    bags = {0: ()}
    for coin in proper_divisors(525):
        bags.update({old+coin: used+(coin,) for old,used in tuple(bags.items())
                     if old+coin not in bags})
    cuts = {2,14,17}
    total = 467
    assert set(range(total+1))-bags.keys() == cuts | {total-v for v in cuts}
    return bags


BASE=literal_base()


def proper_total(B):
    return (209*B-62)//3


def seven_coins(height,target):
    B=7**height
    assert 18<=target<=proper_total(B)-18
    chosen=[]
    while height>1:
        old=B//7
        new=[c*old for c in (7,21,35,75,105,175)]
        right=proper_total(old)-18+sum(new)
        for coin in reversed(new):
            right -= coin
            if target>right:
                chosen.append(coin)
                target -= coin
        assert 18<=target<=proper_total(old)-18
        height-=1
        B=old
    chosen.extend(BASE[target])
    return chosen


def positive(q, A, p, C):
    n=75*q
    R=p-n*C
    L=6*A-R
    h=1
    B=7
    while True:
        T=proper_total(B)
        if q<=T-35 and A<=(q+1)*(T-36)+1 and R*B>=19*A+18*(q+1)-1:
            break
        B*=7
        h+=1
    small=18*(q+1)+(R*B-18*(q+1))%A
    high=(R*B-small)//A
    assert gcd(A,75*q*7)==1
    right=T-18
    qpart=max(18,(small-right+q-1)//q)
    raw=small-q*qpart
    assert all(18<=y<=right for y in (qpart,raw,high))
    lower=seven_coins(h,raw)
    middle=[q*x for x in seven_coins(h,qpart)]
    upper=[A*x for x in seven_coins(h,high)]
    coins=sorted(lower+middle+upper)
    kernel=n*A*B
    assert len(coins)==len(set(coins))
    assert all(kernel%c==0 for c in coins)
    assert sum(coins)==R*B and R==6*A-L
    digest=sha256(('\n'.join(map(str,coins))+'\n').encode()).hexdigest()
    return h,(len(lower),len(middle),len(upper)),digest


def main():
    q=1_000_000_007
    order=(q-1)//2
    assert prime_by_trial(q) and prime_by_trial(order)
    assert pow(7,order,q)==1 and 7%q != 1
    ell=164_826_110_927_971
    r=1_833_234_467
    # Pocklington using the single prime r>sqrt(ell).
    assert prime_by_trial(r) and (ell-1)%r==0 and r*r>ell
    assert pow(2,ell-1,ell)==1 and gcd(pow(2,(ell-1)//r,ell)-1,ell)==1
    assert prime_by_trial(6067) and q*q+q+1==6067*ell
    t=q*1561
    v=(2-t)//3
    a=450*((-t*pow(450,-1,q*q))%(q*q)+q**7)
    A=(6*(a+t)**2+2*t*t-3*t-5)//18
    S=2*A-1
    u=6*A-3+2*v
    p,z=u-a,u+a+2*t
    C=v+v*(v-1)*(5-8*v)
    assert S*(1+p+u+z+p*u+p*z+u*z)-p*u*z==S+C
    assert (p%225,q%225,(3*p+10)%q)==(154,107,0)
    assert u%11==z%11==0
    assert A%7==4 and S%ell and A%ell
    for x in (p,u):
        h,counts,digest=positive(q,A,x,C)
        assert h==142 and h<=order-1
        print("exterior", "p" if x==p else "u", "7-height",h,"unit counts",counts,"SHA256",digest)
    f=403
    delta=1-Fraction(f,q-1)-Fraction(f*q*q,(q-1)*(ell-1))
    G=Fraction(f*q*q*ell,(q-1)*(ell-1))
    L=a+3-2*v+75*q*C
    assert delta>Fraction(997,1000) and G<404*q and delta*A>3*L+G
    print("forced 7-donor exponent bound",order-1,"forced q^2 output prime",ell)
    print("A mod ell",A%ell,"S mod ell",S%ell,"negative bound at all heights: delta>997/1000, G<404q")
    print("525 proper holes", sorted(set(range(468))-BASE.keys()), "archived formal exterior factors u,z share 11")


if __name__=='__main__':
    main()
