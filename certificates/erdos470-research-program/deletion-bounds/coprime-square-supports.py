"""Exact arithmetic for a fixed-support square seed and the prescribed CRT classes."""

from math import gcd, isqrt, lcm, prod


def factors(n):
    divisors = []
    p = 2
    while p*p <= n:
        if n%p == 0:
            divisors.append(p)
            while n%p == 0:
                n //= p
        p += 1 if p==2 else 2
    if n>1:
        divisors.append(n)
    return divisors


def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))


def order(p, ell):
    candidate = ell-1
    for q in factors(candidate):
        while candidate%q==0 and pow(p,candidate//q,ell)==1:
            candidate //= q
    assert pow(p,candidate,ell)==1
    return candidate


def character(n, ell):
    symbol = pow(n%ell,(ell-1)//2,ell)
    return -1 if symbol==ell-1 else symbol


def canonical():
    p0, M, c, T = 3, 60, 23, 15
    # 23 is attained in the rectangle, hence only E<c must be excluded.
    D = prod(p for p in range(3,max(c-1,T)+1,2) if prime(p))
    assert D==4849845 and all(D%r==0 for r in factors(M) if r!=2)
    aux = []
    for a8 in (3,7):
        k = next(k for k in range(1,9) if (D*k-1)%8==a8)
        ell = D*k-1
        while ell<=c or not prime(ell):
            ell+=8*D
        o = order(p0,ell)
        assert o%2==1 and gcd(o,M)==1
        aux.append((ell,o))
    order_lcm = lcm(*(o for _,o in aux))
    n = order_lcm*pow(order_lcm,-1,M)
    assert n%M==1 and all(pow(p0,n,ell)==1 for ell,_ in aux)
    assert all(character(2*d,aux[0][0])==-1 for d in range(1,T+1,2))
    assert all(character(-2*e,aux[1][0])==-1 for e in range(1,c,2))
    print("canonical P=3,5 M c T",M,c,T,"odd modulus",D,"auxiliary prime and order",aux)
    print("exponents a,b",n-1,M,"a+1 modulo M",n%M)


def small():
    ell = 603901
    assert prime(ell) and order(3,ell)==61
    h = 15**60
    sigma = ((3**61-1)//2)*((5**61-1)//4)
    assert gcd(sigma,h)==1 and sigma%15==1 and sigma%ell==0
    assert ell%8==5 and all(character(-2*e,ell)==-1 for e in (7,11))
    d = next(j for j in range(1,101,2) if character(2*j,ell)!=-1)
    assert d==17 and h>d*(d+45)
    print("small seed H",h,"sigma",sigma,"sigma mod 15",sigma%15)
    print("ell order",ell,order(3,ell),"first accepted positive odd d",d,
          "forced rank",(d+1)//2,"strict prime threshold",sigma-h-45)


if __name__=="__main__":
    canonical()
    small()
