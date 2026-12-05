from itertools import product
from math import gcd, isqrt, prod

def prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n)+1))

def character(a, p):
    return pow(a, (p-1)//2, p)

kernel = 67
bad, passes = 232891, 8192491
modulus = 4 * 11 * kernel
assert prime(bad) and prime(passes)
assert bad % 21 == 1 and (bad+1) % modulus == 0
assert passes % 3 == 1 and passes % 7 == 6 and (passes+1) % modulus == 0
assert (bad*bad+bad+1) % 13 == 0
assert character(-77*kernel,13) == 12
factors = [3,1579,4057,3492397]
assert prod(factors) == passes*passes+passes+1
assert all(prime(p) and character(-77*kernel,p) == 1 for p in factors)
for u,v in product(range(1,7), [3,5,7,11,13,17,19,23,29,31,37,41]):
    allowed = {
        1:v%7 in (1,2,4), 2:v%3==1, 4:v%3==1,
        3:v!=3, 5:v!=3, 6:True,
    }
    assert (sum(pow(u,j,7) for j in range(v))%7 in (1,2,4)) == allowed[u]
print('Checked all residue regimes, inert output and split control.')

def sigma_prime_power(q,a):
    return sum(q**j for j in range(a+1))

for X,S,q in [(45,78,7),(315,624,11),(221,252,23),(5**2,31,17)]:
    D=2*X-S
    for a in range(1,5):
        T=X*q**(a-1)
        r=S*sigma_prime_power(q,a-1)
        delta=2*T-r
        E=S*sigma_prime_power(q,a)-2*X*q**a
        k=(q-1)*D-S
        h=gcd(2*X,S)
        assert (q-1)*delta == q**(a-1)*k+S
        assert E == S-q*delta and E%h == delta%h == 0
        if E>0:
            assert k<0
            if delta>0 and a==2:
                assert delta<D and q==S//D+1
        if E>0 and delta>0 and q*q>S:
            assert a<=2
print('Exact prime-deletion identities and endpoint controls checked.')
