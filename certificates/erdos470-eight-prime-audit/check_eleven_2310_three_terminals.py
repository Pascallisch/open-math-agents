"""Check the three remaining pairs at excess 2310 with exact integer bounds."""
from math import gcd,isqrt,prod

prefixes=[
    (1153,2311,2389,2549,2617),
    (1153,2347,2351,2383,2617),
    (1163,2389,2473,2591,3527),
]

for prefix in prefixes:
    z=prod(prefix)
    A=384*prod(p+1 for p in prefix)
    B=385*z
    D=B-A
    e=385
    g=gcd(4*A,B)
    modulus=4*A//g
    assert e%g==0 and D>0
    residue=-(e//g)*pow(B//g,-1,modulus)%modulus
    first_prime=max(prefix[-1]+1,A//D+1)
    # The product bound at the first integer on the hyperbola is an upper
    # bound at every possible ordered pair p<q beyond that point.
    upper=(first_prime*(A*(first_prime+1)-e))//(D*first_prime-A)
    floor_size=(10**28+1155*z-1)//(1155*z)
    T=floor_size+(residue-floor_size)%modulus
    assert T<=upper<T+modulus
    add,rem=divmod(D*T+e,A)
    assert rem==0
    discriminant=(add-1)**2-4*T
    assert discriminant<0 or isqrt(discriminant)**2!=discriminant
    print(prefix,T,discriminant)
