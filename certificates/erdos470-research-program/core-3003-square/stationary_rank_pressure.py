"""Bound prime counts in the stationary equation from explicit quadratic nonresidues."""
from math import gcd, isqrt, prod
from sympy import factorint, jacobi_symbol

V = 3003**2
A = 22021
LEVEL = A+1
SCALE = 10**24
MAXIMUM = V+230000


def primes_between(low, high):
    sieve = bytearray([1])*(high+1)
    sieve[:2] = bytes(2)
    for n in range(2, isqrt(high)+1):
        if sieve[n]:
            sieve[n*n:high+1:n] = bytes((high-n*n)//n+1)
    return [p for p in range(low+1, high+1) if sieve[p]]


def exclusion(p):
    """Every reported obstruction is a real divisor of sigma(p^2)."""
    phi = p*p+p+1
    if gcd(phi, LEVEL) > 1 or jacobi_symbol(LEVEL, phi) == -1:
        return phi
    for d in factorint(phi):
        assert phi % d == 0 and d > 1 and d % 2 == 1
        if gcd(LEVEL,d)>1 or jacobi_symbol(LEVEL,d)==-1:
            return d
    return None


def obstruction(primes, allowed, k, exceptions):
    """The earliest admissible k primes maximize the sum with a cap on exceptions."""
    chosen = []
    extra = 0
    for p in primes:
        if not allowed[p]:
            if extra >= exceptions:
                continue
            extra += 1
        chosen.append(p)
        if len(chosen) == k:
            break
    assert len(chosen) == k
    upper = sum((SCALE+p-1)//p for p in chosen)
    # (B-1)/(LEVEL*B-1) >= the same expression at B=V^2.
    lower_b = (V+1)**(2*k)
    numerator = prod(chosen)
    denominator = prod(p-1 for p in chosen)
    # The actual abundancy is strictly below this saturated product.
    saturated_fails = A*lower_b*numerator <= (LEVEL*lower_b-1)*denominator
    return upper*(LEVEL*V**2-1) <= SCALE*(V**2-1), saturated_fails


def main():
    primes = primes_between(V, MAXIMUM)
    allowed = {}
    passing = 0
    for p in primes:
        allowed[p] = exclusion(p) is None
        passing += allowed[p]
        if passing == 420:
            break
    assert passing == 420
    primes = list(allowed)
    print(f"Primes {(V,primes[-1])}: {len(primes)} tested, {passing} unexcluded")
    for k in (409,410,411,412):
        result = {}
        for name, index in (("reciprocal",0), ("saturation",1)):
            for exceptions in range(k+1):
                if not obstruction(primes, allowed, k, exceptions)[index]:
                    result[name] = exceptions
                    break
            else:
                result[name] = "entire rank excluded"
        print("Rank", k, result)

if __name__ == "__main__":
    main()
