"""Pure integer arithmetic and explicit proper-subset checks for the sparse chain."""
from fractions import Fraction
from itertools import product
from math import prod, gcd
from functools import cache


def trial_factors(n):
    factors = {}
    d = 2
    while d*d <= n:
        while n % d == 0:
            factors[d] = 1 + factors.get(d, 0)
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        factors[n] = 1 + factors.get(n, 0)
    return factors


@cache
def certify_prime(p):
    if p == 2:
        return True
    fs = trial_factors(p-1)
    assert p-1 == prod(q**e for q,e in fs.items())
    assert all(certify_prime(q) for q in fs)
    # Full-factorization Pocklington criterion; 19 suffices in these fixtures.
    assert any(pow(a,p-1,p)==1 and all(gcd(pow(a,(p-1)//q,p)-1,p)==1
                                      for q in fs) for a in range(2,21))
    return True


def digits(h):
    divisors = [n for n in range(1,h) if h%n==0]
    bits = 1
    for n in divisors:
        bits |= bits << n
    return {n for n in range(sum(divisors)+1) if (bits>>n)&1}


proper = digits(1155)
s = max(proper)
assert set(range(3,s-2)) <= proper and {0,1,s-1,s} <= proper

permanent = [3,5,7,11]
choices = (383,29947,128194559,566684450325179)
next_primes = (389,29959,128194589)
omitted = ((1,5), (3,5,7,11,15,21,33,55), (1,5,7,11,21,33,55,77),
           (5,7,11,15,21,35,55,77,105,165,231,385,389,1155,
            1945,2723,4279,5835,12837,13615))
for i, (q,witness) in enumerate(zip(choices,omitted)):
    h = prod(permanent)
    sigma = prod(p+1 for p in permanent)
    delta = 2*h-sigma
    x = Fraction(sigma,delta)
    assert 5*x < 6*q and q<x and q>max(permanent)
    assert delta >= 6 and delta%6==0
    ps = permanent+[q]
    assert all(certify_prime(p) for p in ps)
    N = prod(ps)
    E = sigma*(q+1)-2*N
    assert E==sum(witness) and len(witness)==len(set(witness))
    assert all(0 < w < N and N%w==0 for w in witness)
    assert all((2*N+E)//(p+1)<2*(N//p) for p in ps)
    divs = [1]
    for p in ps:
        divs += [p*v for v in divs]
    used = set(divs)-set(witness)-{N}
    assert sum(used)==N
    zx = [Fraction(1,p) for p in ps]
    e = [Fraction(1)]
    for z in zx:
        e = [e[0]]+[a+b*z for a,b in zip(e[1:]+[0],e)]
    for j in range(1,len(e)):
        by_depth = [v for v in divs if sum(v%p!=0 for p in ps)>=j]
        assert sum(by_depth) == N*sum(e[j:])
        count_lower = prod(sorted(ps)[:j])*(sum(e[j:])-Fraction(E,N))
        assert len(set(by_depth)&used) >= count_lower
    forced = [v for v in divs if E<v<N]
    deepest = max(sum(v%p!=0 for p in ps) for v in forced)
    print('terminal',q,'E',E,'forced individually',len(forced),'of',len(divs)-1,
          'deepest individually forced',deepest,'representation',len(used))
    if i<len(next_primes):
        p = next_primes[i]
        assert x<p<Fraction(6,5)*x and 2*p<=h-delta-5
        permanent.append(p)

# Check the arbitrary-exponent distinct-deletion generating polynomial.
samples = ((9,((5,2),(7,3),(11,1))), (25,((3,3),(7,2),(13,3))))
for h, powers in samples:
    S=sum(d for d in range(1,h+1) if h%d==0)
    Q=prod(p**a for p,a in powers)
    mass=[0]*(len(powers)+1)
    for exponents in product(*(range(a+1) for _,a in powers)):
        j=sum(t<a for t,(_,a) in zip(exponents,powers))
        mass[j] += S*prod(p**t for t,(p,_) in zip(exponents,powers))
    es=[Fraction(1)]
    for p,a in powers:
        z=sum(Fraction(1,p**i) for i in range(1,a+1))
        es=[es[0]]+[s+t*z for s,t in zip(es[1:]+[0],es)]
    assert mass==[S*Q*t for t in es]
print('arbitrary-exponent controls',len(samples),'certified primes',certify_prime.cache_info().currsize)
