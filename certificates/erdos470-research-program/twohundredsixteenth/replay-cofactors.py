"""Certify each Hensel hit is not a two-prime-power block."""
import ast
from math import isqrt
from pathlib import Path

w=Path(__file__).resolve().parent
rows=(w/'squared-replay.out').read_text().splitlines()
assert rows[-1]=='pairs 1999307 hits 23'
hits=[tuple(map(int,row.split())) for row in rows[:-1]]
other=ast.literal_eval((w/'incoming/duet/wief.out').read_text().split('modulo l^2:')[1].strip())
assert len(hits)==len(set(hits))==23 and set(hits)==set(other)


def small_prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))


def exact_power(n,e):
    a,b=1,1<<((n.bit_length()+e-1)//e)
    while a<=b:
        m=(a+b)//2;v=pow(m,e)
        if v==n:return True
        if v<n:a=m+1
        else:b=m-1
    return False


for l,m,p in sorted(hits):
    assert small_prime(l) and small_prime(m) and small_prime(p)
    assert p%l!=1 and pow(p,m,l*l)==1
    r=sum(p**j for j in range(m));n,rem=divmod(r,l*l)
    assert rem==0 and n%l and n>1
    witness=next(a for a in range(2,100) if pow(a,n-1,n)!=1 and a<n)
    # A Fermat witness proves strict compositeness for the candidate cofactor.
    # Every proper power would have a prime exponent no larger than bit length.
    assert not any(exact_power(n,e) for e in range(2,n.bit_length()) if small_prime(e))
    print(l,m,p,'composite witness',witness,'bits',n.bit_length())
print('23 exact valuation-two hits; all 23 residual cofactors composite and not proper powers')
