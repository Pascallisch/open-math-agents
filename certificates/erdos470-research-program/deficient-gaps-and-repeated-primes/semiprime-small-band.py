"""Upward rational estimates for the two forbidden divisor bands."""
from fractions import Fraction as F
from math import isqrt

bound = 293
cap = bound ** 2
primes = bytearray(b"\1") * (cap + 1)
primes[:2] = b"\0\0"
for divisor in range(2, isqrt(cap) + 1):
    if primes[divisor]:
        primes[divisor*divisor::divisor] = b"\0" * ((cap-divisor*divisor)//divisor+1)

unit = 2**48
log_upper = [0]*(cap+1)
for v in range(2, cap+1):
    log_upper[v]=log_upper[v-1]
    if primes[v]:
        log_upper[v]+=(unit+v-2)//(v-1)

def upper_exp(x):
    # n! >= 2 * 3^(n-2) for every n >= 2.
    assert 0 <= x < 3
    return 1+x+x*x/(2*(1-x/3))

def small(p):
    # Each remaining medium factor exceeds cutoff=max(p/4,min(m,p²/(4m))).
    # If m<=p/2 is present, it occurs only once. Other ones exceed p²/(4m).
    masses = []
    for m in range(p//4+1,p//2+1):
        if primes[m]:
            mass=F(log_upper[p-1]-log_upper[p*p//(4*m)],unit)
            masses.append((1+F(1,m))*upper_exp(mass))
    masses.append(upper_exp(F(log_upper[p-1]-log_upper[p//2],unit)))
    high=upper_exp(F(log_upper[p*p]-log_upper[p*p//4],unit))
    return F(4,3)*max(masses)*high

failed=[]
covered=[]
for p in range(17,bound):
    if primes[p]:
        b=small(p); t=2-F(4,p)
        (covered if b<t else failed).append((p,b/t))
print('failure primes',*[x for x,_ in failed])
top=max(x for x,_ in failed)
worst=max(((ratio,p) for p,ratio in covered if p>top))
print('all primes above',top,'to',bound,'pass; limiting p',worst[1], 'ratio <',float(worst[0])+1e-12)
# Rosser--Schoenfeld (3.28)-(3.29) for p>=293>286. log 2>2/3;
# since p>=2^8, both relevant log-endpoint ratios are at most 8/7.
small_factor=F(8,7)*(1+F(9,512))/(1-F(9,392))
large_factor=F(8,7)*(1+F(9,2048))/(1-F(9,1568))
b=F(4,3)*(1+F(4,293))*small_factor*large_factor
print('analytic bound for p>=293',b, float(b),'against',2-F(4,293))
assert b<2-F(4,293)

# A bounded generating lcm describes every possible f_p at fixed p
# independently of the height and rank of the original deficient integer.
def max_at_prime(p, conditioned_on=None):
    rows = [(1,1)]
    for t in range(3,p+1):
        if not primes[t]:
            continue
        powers=[]
        power=1
        while power<=p:
            if t!=p or power==p:
                powers.append((power,(power*t-1)//(t-1)))
            power*=t
        rows=[(n*power, sigma*row_sum) for n,sigma in rows for power,row_sum in powers]
    eligible=[n for n,sigma in rows if sigma<2*n and
              (conditioned_on is None or sigma*(conditioned_on+1)<2*conditioned_on*n)]
    return max((F(1,p)+sum((F(1,d) for d in range(1,p+1,2) if n%d==0),F(0)),n)
               for n in eligible)

residual=[]
for p in range(3,53,2):
    if not primes[p]:
        continue
    best,witness=max_at_prime(p)
    for q in range(p+2,80,2):
        if primes[q] and 2-best<F(2,q+1):
            residual.append((p,q))
    assert 2-best >= F(2,80)
assert residual==[(11,13),(17,19)]
for p,q in residual:
    best,witness=max_at_prime(p,q)
    print('conditional',p,q,'maximum',best,'at',witness,'margin',2-best,'required',F(2,q+1))
    assert 2-best>F(2,q+1)
print('all smaller prime pairs either satisfy the unconditioned or the conditioned margin')
