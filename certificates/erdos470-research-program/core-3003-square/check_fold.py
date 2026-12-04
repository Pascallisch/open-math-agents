"""Independent exact controls for the four-prime construction and the extremal prime window."""
from fractions import Fraction
from itertools import product
from math import gcd, isqrt, prod

V = 3003**2
bases = [3, 7, 11, 13]
divisors = sorted(prod(p**e for p, e in zip(bases, exps)) for exps in product(range(3), repeat=4))
sigma = sum(divisors)
S = sigma - V
K = S - 13
gamma = gcd(V, sigma)

def join(intervals):
    result = []
    for a, b in sorted(intervals):
        if result and a <= result[-1][1] + 1:
            result[-1] = (result[-1][0], max(b, result[-1][1]))
        else:
            result.append((a, b))
    return result

intervals = [(0, 0)]
for d in divisors[:-1]:
    intervals = join(intervals + [(a+d,b+d) for a,b in intervals])
assert intervals == [(0,1),(3,4),(7,S-7),(S-4,S-3),(S-1,S)]
assert gamma == 2*V-sigma == 819
for p in bases:
    exps = [3 if q == p else 2 for q in bases]
    excess = prod(sum(q**j for j in range(e+1)) for q,e in zip(bases,exps)) - 2*V*p
    assert 7 <= excess <= S-7

profiles = 0
for total in (100, 137, 263, 1023):
    A = {0,1,3,4,total-4,total-3,total-1,total} | set(range(7,total-6))
    assert A | {2+a for a in A} == set(range(total+3))
    end = 0
    for j in range(2*total+1):
        diag = sorted(b for b in A if j-b in A)
        assert diag and diag[0] <= end and all(y-x <= 7 for x,y in zip(diag,diag[1:]))
        if j == 9:
            assert diag == [0,1,8,9]
        end = diag[-1]
        profiles += 1

layer_tests = 0
for e,f,g,h in product(range(1,6),repeat=4):
    alpha, beta = (e-1)%2, (f-1)%2
    C = list(product(range(2),range(2),[0],range(h+1)))
    upper = [(i+2*a+alpha,j+2*b+beta,z+1,k)
             for i,j,_,k in C for a in range((e-1-alpha)//2+1)
             for b in range((f-1-beta)//2+1) for z in range(g)]
    assert len(set(C+upper)) == len(C)+len(upper)
    assert (e,f,g,h) in upper
    assert all(i<=e and j<=f and z<=g and k<=h for i,j,z,k in C+upper)
    layer_tests += 1
assert Fraction(819*K,2*V) - Fraction(9,2) > 404
assert Fraction(819*K,2*V) > 409
print('V, S, gcd and subset-sum intervals:', V,S,gamma,intervals)
print('Checked',profiles,'diagonals and',layer_tests,'arbitrary-exponent layer examples.')

def is_prime(n):
    if n%2 == 0:
        return n == 2
    return n >= 3 and all(n%d for d in range(3,isqrt(n)+1,2))

def primes_after(n, count):
    result = []
    candidate = n+1
    while len(result) < count:
        if is_prime(candidate):
            result.append(candidate)
        candidate += 1
    return result

a = primes_after((sigma-13)//3,1)[0]
large = primes_after(K,409)
U = Fraction(sigma,2*V) * prod(Fraction(p,p-1) for p in [a]+large[:408])
assert U < 1
critical = 1/(1-U)
cap = (critical.numerator-1)//critical.denominator
lower = V*a*prod(large)
assert (a,large[0],large[407],large[408],cap) == (6011741,9017189,9023489,9023491,79216035)
assert 10**2858 <= lower < 10**2859
print('Lower product has',len(str(lower)),'decimal digits.')
print('First smaller prime, first large prime, 408th and 409th large primes:', a,large[0],large[407],large[408])
print('Exact floor of strict upper endpoint on the largest prime at total rank 414:', cap)
for places in (3,):
    low = (critical.numerator*10**places)//critical.denominator
    print('Endpoint is in [',Fraction(low,10**places),',',Fraction(low+1,10**places),')')
