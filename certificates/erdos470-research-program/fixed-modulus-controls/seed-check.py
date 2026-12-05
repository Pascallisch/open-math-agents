"""Independent small finite tests of the two local choices and actual deficient seeds."""
from math import gcd
from sympy import isprime, factorint
from sympy.ntheory.modular import crt

def first_prime(residue, modulus, cutoff):
    p = cutoff + 1 + (residue - cutoff - 1) % modulus
    while not isprime(p):
        p += modulus
    return p

def seed(target, modulus):
    powers = [int(p**a) for p, a in factorint(modulus).items()]
    signs = [1 if gcd(target-3,u)==1 else -1 for u in powers]
    pclasses = [target-3 if sign==1 else 1-target for sign in signs]
    qr = int(crt(powers,signs)[0])
    q = first_prime(qr,modulus,max(100,modulus,target))
    pr, pm = map(int,crt(powers+[q],pclasses+[1]))
    p = first_prime(pr,pm,q*q+q+1)
    n = p*q*q
    s = (p+1)*(q*q+q+1)
    assert n > 1 and s < 2*n and gcd(s,n)==1
    assert (s-2*n-target)%modulus==0 and q<p and isprime(q) and isprime(p)
    return p,q

if __name__=='__main__':
    for target in range(2,402,2):
        for modulus in range(2,401):
            for base in factorint(modulus):
                assert (target-3)%base or (1-target)%base
    for t,m in [(2,1),(6,144),(8,35),(2,360),(30,675),(66,96),(108,385)]:
        print('target',t,'modulus',m,'seed primes',*seed(t,m))
