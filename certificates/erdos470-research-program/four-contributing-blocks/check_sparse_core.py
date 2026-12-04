"""Direct integer audit of the reciprocal-tail theorem on three starter families."""
from fractions import Fraction as F
from math import gcd, isqrt

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

def check_seed(H,s,D):
    ds=[x for x in range(1,H) if H%x==0]
    b=1
    for d in ds:
        b|=b<<d
    assert b.bit_length()-1==s
    assert [y for y in range(s+1) if not (b>>y&1)]==[2,s-2]
    assert gcd(2*H,H+s)==D
    assert H+5<=4*s

def main():
    check_seed(1155,1149,6)
    check_seed(1365,1323,42)
    assert 4*F(4,3)*1155/6<=1149-5
    assert 4*10*1365//42==1300<=1323-5
    ell,r=50021,19508191
    assert prime(ell) and prime(r) and pow(389,ell,r)==1 and r%389!=0 and 388%r!=0
    assert 2*389<=1149-5 and 1155+5<=390*1149
    h0=1155*389**(ell-1)
    sigma0=2304*((389**ell-1)//388)
    assert sigma0%r==0 and sigma0<2*h0
    assert 2*r<=sigma0-h0-5 and h0+5<=(r+1)*(sigma0-h0)
    h=h0*r
    S=sigma0*(r+1)
    s=S-h
    assert S<2*h and S*14>26*h and h%13
    D=gcd(2*h,S)
    assert D%(6*r)==0 and h+5<=4*s
    k=29260006
    assert 4*k*h <= D*(s-5)
    print('verified core 1155 with successive-prime ratio 4 and core 1365 with ten arbitrary additional primes')
    print('ell',ell,'r',r,'D at least',6*r,'arbitrary prime-power blocks',k,'appending 13 gives abundance')

if __name__=='__main__':
    main()
