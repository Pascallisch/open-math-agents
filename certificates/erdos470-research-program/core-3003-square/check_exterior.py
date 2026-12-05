"""Integer replay for the p-successor interval, the mixed inverse and its exact remainder."""
from itertools import product
from math import isqrt

G=819
V=3003**2
v=V//G
S=V-G
L=V+7


def ceiling(a,b):
    return -(-a//b)


def successor():
    # Synthetic scale choices test the interval arithmetic; they assert no stationary square.
    count=0
    for z in (10007,10009,27011):
        w=v*z*z
        for u in (3,15,10001,w//(2*S)|1):
            p=2*w+u
            s=G*(w-1)
            for q in (p*S+2*G*w, p*p//4-1, p*p//3-2):
                assert p*S < 3*q < p*p and s>408*p
                for j in {1, u, u//2}:
                    k=G*ceiling(p*(G*j+L),G*q)
                    assert 0<=k<=s and q*k<=p*(G*j+s-L)-(L+p)
                    x=ceiling(q*k+L,p)-G*j
                    y=p*(G*j+x)-q*k
                    assert L<=x<=s-L and L<=y<=L+p-1<=s-L
                    assert p*(G*j+x)==q*k+y and (p*V-G*j)+(G*j+x)==p*V+x
                    count+=1
    return count


def mixed_inverse():
    compared=hits=0
    for u,vv in product(range(3,20,2),(3,5,11)):
        c=u+1
        for j in range(1,u+1):
            k=-c**3-u*u*c*c+vv*u*u*c+j*u**3
            assert k%u==u-1
            by_divisors=set()
            for f in range(1,isqrt(abs(k))+1):
                if k%f: continue
                for d in {f,abs(k)//f}:
                    if (d-c)%u: continue
                    p=(d-c)//u
                    if p<=u or p>1400 or p%2==0: continue
                    numerator=(p-c)*(p*p+p+1)-p*vv+j
                    if numerator%d==0:
                        by_divisors.add((p,numerator//d))
            by_scan=set()
            for p in range(u+2,1401,2):
                d=u*p+c
                numerator=(p-c)*(p*p+p+1)-p*vv+j
                assert (u**3*numerator-k)%d==0
                if numerator%d==0:
                    by_scan.add((p,numerator//d))
                compared+=1
            assert by_scan==by_divisors
            hits+=len(by_scan)
    return compared,hits


print("p-successor reserve, ceiling and complement checks on scaled models:",successor())
print("Direct (p,u,v,j) comparisons and matching mixed inverses:",mixed_inverse())
