"""Exact checks for the shift-prime spectrum, including nonvacuous formal controls."""
from math import gcd
from sympy import factorint, primerange

def check_bands(r,c,n):
    if r <= 1600*(c+1)**2:
        return False
    value = n+c
    if c%2:
        assert not 9*r*r <= 4*value <= 10*r*r
    else:
        assert not 5*r*r <= 4*value <= 7*r*r
    return True

tested = square_divisible = large_controls = 0
for p in primerange(3,50):
    for e in range(1,9):
        power = p**e
        block_sum = (p**(e+1)-1)//(p-1)
        for r in factorint(block_sum):
            r = int(r)
            if r == 2:
                continue
            for excess in range(1,13):
                for multiplier in (1,2,3,4,8,r-1,r,r+1):
                    numerator = multiplier*block_sum-excess*p
                    if numerator <= 0 or numerator%2:
                        continue
                    h = numerator//2
                    if h%2 == 0 or gcd(h,p)>1:
                        continue
                    n = power*h
                    assert block_sum*(multiplier*power-excess*(p-1)) == 2*n+excess
                    assert (2*n+excess)%r == 0
                    tested += 1
                    if e%2 and e>=3:
                        assert r**3 <= power**2
                    if excess%2 == 0:
                        c = excess//2
                        if e%2 == 0:
                            s = block_sum//r
                            b = multiplier//2
                            assert multiplier%2 == 0 and b%2 == (1+c)%2
                            assert (n+c)*p == b*s*s*(p-1)*r*r + s*(b-c*p*(p-1))*r
                        if e>1 or h>c:
                            large_controls += check_bands(r,c,n)
                    if (2*n+excess) % (r*r) == 0:
                        square_divisible += 1
                        if e>=2 and r>16384*(excess+1)**4:
                            assert 12*(excess+1)*n >= r**3
assert tested>1000 and large_controls>0 and square_divisible>20
print('valid supplier identities',tested,'square-divisible controls',square_divisible,
      'above interval threshold',large_controls)
print('The generated controls test necessary equations. They do not certify divisor sums or weirdness.')
