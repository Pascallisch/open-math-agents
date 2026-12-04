"""Independent integer convolution for the literature scout's finite shell tests."""
from array import array
from math import isqrt
from sys import byteorder

def certify(y,modulus):
    isprime=bytearray([1])*(2*y)
    isprime[:2]=bytes(2)
    for p in range(2,isqrt(2*y)+1):
        if isprime[p]: isprime[p*p::p]=bytes(len(isprime[p*p::p]))
    primes=[p for p in range(y,2*y) if isprime[p] and (p-1)%modulus==0]
    pool=primes[130:len(primes)//2]
    # In the square, every ordered coefficient is at most the pool size,
    # so no carry occurs between the base-65536 digits.
    assert len(pool)<65536
    raw=bytearray(2*y)
    for p in pool:raw[2*(p-y)]=1
    convolution=int.from_bytes(raw,'little')**2
    coefficients=array('H')
    assert coefficients.itemsize==2
    coefficients.frombytes(convolution.to_bytes(4*y,'little'))
    if byteorder!='little':coefficients.byteswap()
    pair_counts=[(coef-int(i%2==0 and bool(raw[i])))//2 for i,coef in enumerate(coefficients)]
    assert sum(pair_counts)==len(pool)*(len(pool)-1)//2
    for k in range(2,66):
        count=sum(v>2*k for v in pair_counts)
        n=count+3
        if k<=2*((4*y-1+n-3)//(n-2)) or k*(n-1)<2*y:continue
        g=4*k*y
        mass=sum(primes)
        pair_mass=(mass*mass-sum(p*p for p in primes))//2
        first=mass-2*g
        assert first>=2*127*y and first+127*mass>=4*y*y
        assert first+127*mass+pair_mass>4*127*y*y
        print(y,modulus,len(primes),len(pool),k,count,k*(n-1),g)
        return k,count
    print(y,modulus,len(primes),len(pool),'no certificate')
    return None

assert certify(4000,1) is None
assert certify(100000,1)==(21,41049)
assert certify(400000,3)==(59,55361)
