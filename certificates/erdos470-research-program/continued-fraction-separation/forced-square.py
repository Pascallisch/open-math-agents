"""Independent integer certificate at 201 cofactor primes, singleton 7, excess 42."""
from math import prod, isqrt, gcd

def is_prime(q):
    return q >= 2 and all(q % d for d in range(2,isqrt(q)+1))

def phi3(q):
    return q*q+q+1

def indices(qs):
    return 4*prod(phi3(q) for q in qs), 7*prod(q*q for q in qs)

def solve():
    primes=[q for q in range(11,10000) if q%3==2 and q!=41 and is_prime(q)]
    # Omitting 11 gives its own largest possible abundancy.
    a,b=indices([q for q in primes if q!=11][:201])
    assert a<b
    palette=[q for q in primes if q!=23]
    top=palette[:201]
    a,b=indices(top)
    assert a>b
    c,d=indices(top[:-1])
    assert c<d
    # Largest possible last base satisfies (d-c)q²<c(q+1).
    # These signs give the exact upper integer bound, using monotonicity.
    limit=(c+isqrt(c*c+4*c*(d-c)))//(2*(d-c))
    assert (d-c)*(limit+1)**2>c*(limit+2)
    alt=palette[201]
    fixed=[q for q in top if a*q*q*phi3(alt)<=b*phi3(q)*alt*alt]
    h0=prod(fixed)
    S=prod(map(phi3,fixed))
    M=S//gcd(7,S)
    assert gcd(h0,M)==1
    bound=limit**(201-len(fixed))
    residue=(-3*pow(h0*h0,-1,M))%M
    print('ranks, max base, mandatory count and endpoint:',len(top),limit,len(fixed),fixed[-1])
    print('digits in W, M, upper bound on x², least residue:',*[len(str(z)) for z in (h0,M,bound*bound,residue)])
    print('x² bound < residue < M:',bound*bound<residue<M)
    print('residue is square:',isqrt(residue)**2==residue)
    assert bound*bound<residue<M

if __name__=='__main__':
    solve()
