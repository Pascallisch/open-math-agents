"""Exact controls for stationary divisor sums and the 412-prime wheel estimate."""

from fractions import Fraction
from itertools import combinations_with_replacement, product
from math import gcd, isqrt, prod


def factor(n):
    result = []
    k = 2
    while k*k <= n:
        if n % k == 0:
            power = 0
            while n % k == 0:
                power += 1
                n //= k
            result.append((k,power))
        k += 1 if k == 2 else 2
    if n != 1:
        result.append((n,1))
    return result


def sigma(n):
    return prod((p**(e+1)-1)//(p-1) for p,e in factor(n))


def symbol_728(n):
    """(728/n) = (2/n)(7/n)(13/n), for positive odd n prime to 728."""
    assert n>0 and gcd(n,728)==1
    s2 = 1 if n%8 in (1,7) else -1
    s7 = 1 if pow(n,3,7)==1 else -1
    if n%4 == 3:
        s7 = -s7
    s13 = 1 if pow(n,6,13)==1 else -1
    return s2*s7*s13


a = 22021
w = 3003**2
gamma = 819
assert factor(a)==[(19,2),(61,1)]
assert factor(a+1)==[(2,1),(7,1),(11,2),(13,1)]
assert sigma(w)==gamma*a and 2*w==gamma*(a+1)
example = 91473445325
assert example-4*(sigma(example)-example)==1 and isqrt(example)**2!=example
print('non-squarefree auxiliary example',example,factor(example),sigma(example),'level',5)
root_classes = [x for x in range(a) if x*x%a==1]
print('root classes mod',a,root_classes)
for d in (3,5):
    mod = 8008*d
    units = [x for x in range(1,mod) if gcd(x,mod)==1]
    ok = 0
    for x in units:
        value = sum(pow(x,j,mod) for j in range(d)) % mod
        if gcd(value,mod)==1 and symbol_728(value)==1:
            ok += 1
    print('necessary order mask',d,mod,ok,len(units),Fraction(ok,len(units)))
    assert ok=={3:800,5:2592}[d]

# Test the signed component identity without assuming the existence of an odd
# square of the desired level. The shift c is recomputed from the actual input.
cases = 0
for m in range(1,84,2):
    C = m*m
    S = sigma(C)
    for level in (2,4,5,10,22022):
        Delta = level*C-(level-1)*S
        for p in (3,5,7,11,13,17):
            if m%p==0:
                continue
            R = level*C - p*Delta
            for e in (1,2,3):
                B = C*p**(2*e)
                c = level*B - (level-1)*S*((p**(2*e+1)-1)//(p-1))
                geosum = (p**(2*e)-1)//(p-1)
                assert Delta-c==R*geosum
                if R and Delta:
                    assert (Delta-c)%R==0 and (level*C-R)//Delta==p
                cases += 1
print('signed component identities',cases)

# Test the unitary split used in the uniform fourth-power bound, including
# equality at both cutoffs. Here X=16^8.
lower,upper = 16,256
sizes = [0,0,0]
for b in range(1,65537,2):
    blocks = [p**e for p,e in factor(b)]
    if any(v>upper for v in blocks):
        assert b//max(blocks)<upper
        sizes[0]+=1
    elif b<lower:
        sizes[1]+=1
    else:
        u = next((v for v in blocks if v>=lower),1)
        if u==1:
            for v in blocks:
                u *= v
                if u>=lower:
                    break
        assert lower<=u<=upper and b%u==0 and gcd(u,b//u)==1
        sizes[2]+=1
print('large-block, small-root and balanced partitions',sizes)

K = sigma(w)-w-13
assert K==9017177 and w==K+832
positive = [[a for a in range(1,1891) if gcd(r+a,210)==1][:408] for r in range(210)]
offset_sum = min(map(sum,positive))
last = max(row[-1] for row in positive)
assert (offset_sum,last)==(361834,1792)
wheel = [x for x in range(210*6) if gcd(x,210)==1]
for n in (192,193):
    spans=[wheel[i+n-1]-wheel[i] for i in range(48)]
    print('wheel count and min/max span',n,min(spans),max(spans))
    assert min(spans)=={192:830,193:840}[n]
margin = Fraction(offset_sum*K,K+last)-340704
print('moving-prefix scaled shortfall strictly exceeds',margin,'above',margin.numerator//margin.denominator)
assert margin>21058
assert 303*(K+832)<Fraction(819,2)*K

S, L, Y = sigma(w)-w,w+7,2*K
divisors = sorted(prod(p**e for p,e in zip((3,7,11,13),ee))
                  for ee in product(range(3),repeat=4))
bits = 1
for d in divisors:
    bits |= bits<<d
packed = bits.to_bytes((bits.bit_length()+7)//8,'little')
assert all(packed[y//8]&(1<<(y%8)) for y in range(0,L+1,gamma))

def prime(n):
    return n>1 and all(n%d for d in range(2,isqrt(n)+1))


def after(n):
    while not prime(n):
        n += 1
    return n


def before(n):
    while not prime(n):
        n -= 1
    return n


p0,r1 = after(K+1), before(Y)
for p,r in [(p0,after(p0+832)),(before(r1-832),r1),(p0,r1)]:
    augmented = bits | (bits << p)
    augmented |= augmented<<r
    width = sigma(w)+p+r-2*L+1
    center = (1<<width)-1
    assert (augmented>>L)&center==center and width>=2*K
    print('actual p,r and certified center width',p,r,width)

bases = [p0]
while len(bases)<14:
    bases.append(after(bases[-1]+1))
bases.append(r1)
actual = []
for degree in (2,3):
    actual.extend(combinations_with_replacement(bases,degree))
actual.extend([tuple(bases),tuple(bases)*2,tuple(bases)*3])
for factors in actual:
    m = prod(factors)
    distinct = set(factors)
    divis = [m//v for v in distinct]
    divis.extend(m//(factors[0]*factors[1])*v for v in bases if v not in distinct)
    assert len(divis)==len(set(divis))==len(bases)
    assert all(u<m for u in divis) and S*sum(divis)>4*m
print('square, cube and mixed prime-power donor controls',len(actual))
print('all 412 lower-bound constant checks passed')
