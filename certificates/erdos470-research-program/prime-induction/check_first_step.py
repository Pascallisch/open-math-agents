"""Compare the pointwise sharp criterion with all residues at interval endpoints."""
from math import isqrt
from residue_intervals import certify, g_shape

def prime(p):
    return p >= 2 and all(p % d for d in range(2,isqrt(p)+1))

def sigma(n):
    return sum({d for j in range(1,isqrt(n)+1) if n%j==0 for d in (j,n//j)})

def base_has_g(n):
    ds=sorted({d for j in range(1,isqrt(n)+1) if n%j==0 for d in (j,n//j)})[:-1]
    bits=1
    for d in ds:
        bits |= bits<<d
    s=sum(ds)
    return bits == ((1<<(s+1))-1) ^ ((1<<2)|(1<<(s-2)))

def run():
    tests = 0
    cases = {}
    for c in range(9,20000,2):
        S=sigma(c)
        if S<2*c+6 or not base_has_g(c):
            continue
        p0=S//2
        pset = {3,5,7,11,p0+19} | set(range(max(3,p0-12),p0+13))
        for p in pset:
            if not prime(p) or c%p==0: continue
            k=S-2*p
            actual=certify(c,p,g_shape(S-c),g_shape(S+p*(S-c))) is None
            assert actual == (k>=2 and k!=4)
            tests+=1
            cases[k]=cases.get(k,0)+1
    print('actual abundant-core/fresh-prime comparisons',tests,'near-boundary counts',[(k,cases.get(k,0)) for k in range(-2,7)])
    # A formal digit model covers boundary classes absent among the actual sample.
    for p in (3,5,7,13,37,71):
        for k in range(-2,10):
            S=2*p+k
            for c in range(3,(S-6)//2+1,2):
                if S-c<6:continue
                got=certify(c,p,g_shape(S-c),g_shape(S+p*(S-c))) is None
                assert got == (k>=2 and k!=4), (c,p,k,got)
    print('formal interval endpoints -2 through 9 also passed')

if __name__=='__main__':
    run()
