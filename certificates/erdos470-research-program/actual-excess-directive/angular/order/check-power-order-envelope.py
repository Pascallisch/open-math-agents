"""Directed rational bounds for the logarithmic prime-order envelope."""
from fractions import Fraction as F
from math import prod


def log_bounds(x):
    # log x = 2 atanh((x-1)/(x+1)). Bound the positive tail geometrically.
    assert x >= 1
    t = (x-1)/(x+1)
    terms = 85
    lower = 2*sum(t**(2*i+1)/(2*i+1) for i in range(terms))
    upper = lower + 2*t**(2*terms+1)/((2*terms+1)*(1-t*t))
    return lower, upper


def cost(b, primes, corrections):
    product = prod(F(p,p-1) for p in primes)
    result = product*(1+log_bounds(F(b,6))[1]+sum(log_bounds(F(p))[1]/(p-1) for p in primes))/b
    for d, replacement in corrections:
        result += replacement - (1+log_bounds(F(d,6))[0])/d
    return result


bounds = [cost(8,[3,5,7,11],[(8,F(1,16)),(24,F(1,240))]),
          cost(8,[5,7,11,13],[(8,F(1,16))]),
          cost(16,[3,5,7,11],[])]
for bound in bounds:
    millionths = (bound.numerator*10**6)//bound.denominator+1
    print('Log index upper bound',millionths,'millionths')
    assert bound < log_bounds(F(1915,1000))[0]
assert F(2)-F(3,17**2)>F(1915,1000)
assert 2**12+1==17*241 and pow(2,12,241)==240 and pow(2,8,241)!=1
print('All three bounds imply I < 1.915. The deficiency-three target exceeds this at z >= 17.')
for n in (12,36,60,120,132):
    z=2**n+1
    for p in range(3,1500,2):
        if any(p%d==0 for d in range(3,int(p**.5)+1,2)) or z%p:
            continue
        order=1
        while pow(2,order,p)!=1:
            order+=1
        if order%3==0 and pow(2,n,p*p)==p*p-1 and n%p:
            assert pow(2,p-1,p*p)==1
        if order%3==0 and z%(p*p)!=0:
            assert (1+p+p*p)%3==0
print('Local forced-lift alternatives replayed on five test exponents.')
