"""Verify the order-20 character tables and exponent-factor corollaries for E=22."""
from itertools import product
from math import gcd,isqrt
import json


def jacobi(a,n):
    assert n>0 and n%2
    val=1
    a%=n
    while a:
        while a%2==0:
            a//=2
            if n%8 in (3,5): val=-val
        if a%4==n%4==3: val=-val
        a,n=n%a,a
    return val if n==1 else 0


def char_residue(v):
    # χ = (−1/n)(n/3)(n/11).
    if gcd(v,33)>1: return 0
    return (-1 if v%4==3 else 1)*(1 if v%3==1 else -1)*(1 if v%11 in (1,3,4,5,9) else -1)


def geom_mod(base,d):
    return sum(pow(base,i,132) for i in range(d))%132


def character_table(base):
    table={}
    for d in range(1,20,2):
        s=(base**d-1)//(base-1)
        assert jacobi(-33,s)==char_residue(geom_mod(base,d))
        assert geom_mod(base,d)==geom_mod(base,d+20)
        table[d]=jacobi(-33,s)
    return table


def verify_local_control(p):
    assert all(p%i for i in range(2,isqrt(p)+1))
    assert pow((-33)%p,(p-1)//2,p)==1


def main():
    ts={p:character_table(p) for p in [3,5,9]}
    B=[r for r,c in ts[5].items() if c==1]
    A=[r for r,c in ts[9].items() if c==1 and ts[3][r]==1]
    assert A==[1,7] and B==[1,7,13,19]
    assert all(x*y%20 not in B for x,y in product([7,13],repeat=2))
    assert 7*7%20 not in A
    assert (3**14-1)//8==547*1093
    assert (5**7-1)//4==19531
    for p in (547,1093,19531): verify_local_control(p)
    print(json.dumps(dict(chi=ts,divisors_of_half_a_plus_one=A,divisors_of_b_plus_one=B,control_splitting_primes=[547,1093,19531])))

if __name__=='__main__':
    main()
