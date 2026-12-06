# Saturated-index gap for the exact D=8 core C=B*prod p^312, sigma(C)=2C-8.
# Delta = B*prod(p-1) - (sigma(B)/2)*prod p  is an integer (v2(sigma(B))=1), and exactly
#   Delta*prod p^312 = (sigma(B)/2)*(prod(y-1) - prod y) + 4*prod(p-1),  y=p^313.
# (1) identity check with the deficiency m=(2C-sigma(C))/2 in place of 4, on random prime sets and
#     random small exponents (the identity is algebraic in m);
# (2) constants: sigma(B), log10 bounds.
import random, math
from fractions import Fraction
from sympy import primerange, isprime
random.seed(8)
B = 9*313*17047**4*2159636974787**2
sB = 13*314*sum(17047**i for i in range(5))*sum(2159636974787**i for i in range(3))
assert sB % 2 == 0 and (sB//2) % 2 == 1
def sig_pp(p,e): return (p**(e+1)-1)//(p-1)
P = list(primerange(71, 3000)); ok = 0
for _ in range(300):
    ps = random.sample(P, random.randint(1, 6)); e = random.choice([2, 4, 6, 312])
    C = B; sC = sB
    for p in ps: C *= p**e; sC *= sig_pp(p, e)
    m = Fraction(2*C - sC, 2)
    pr = math.prod(ps); pm1 = math.prod(p-1 for p in ps)
    x = math.prod(p**e for p in ps); y = [p**(e+1) for p in ps]
    Delta = B*pm1 - Fraction(sB, 2)*pr
    lhs = Delta*x
    rhs = Fraction(sB, 2)*(math.prod(t-1 for t in y) - math.prod(y)) + m*pm1
    assert lhs == rhs; ok += 1
print('identity checks', ok, 'failures 0')
print('log10 B = %.4f, log10(sigma(B)/2) = %.4f, sigma(B)/B = %.6f' % (math.log10(B), math.log10(sB/2), sB/B))
# mass floor on the number k of fresh primes: each p>=71 gives log(p/(p-1)) <= log(71/70)
need = math.log(2*B/sB); k0 = math.ceil(need/math.log(71/70))
print('required mass %.6f, so k >= %d fresh primes' % (need, k0))
# Bound: 1 <= (sigma(B)/2) * P * sum p^-313 <= (sigma(B)/2) * P * k * p1^-313, with P = prod p, k <= log P / log 71.
# Solve P*log(P)/log(71) >= 2*p1^313/sigma(B) for p1 = 71 (weakest case): smallest log10 P.
L = 313*math.log10(71) - math.log10(sB/2)
lo, hi = 0.0, L
for _ in range(200):
    mid = (lo+hi)/2
    if mid + math.log10(mid*math.log(10)/math.log(71)) >= L: hi = mid
    else: lo = mid
print('p1 >= 71: log10 P >= %.3f  =>  C = B*P^312 has more than %d decimal digits' % (hi, int(math.log10(B) + 312*hi)))
for p1 in [101, 1000, 10**4]:
    L1 = 313*math.log10(p1) - math.log10(sB/2)
    lo, hi = 0.0, L1
    for _ in range(200):
        mid=(lo+hi)/2
        if mid + math.log10(mid*math.log(10)/math.log(p1)) >= L1: hi=mid
        else: lo=mid
    print('p1 = %-6d: log10 P >= %.2f, digits of C > %d' % (p1, hi, int(math.log10(B)+312*hi)))
