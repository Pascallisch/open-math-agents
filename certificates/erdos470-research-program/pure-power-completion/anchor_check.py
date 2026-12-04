"""Recheck the explicit residue-class construction with elementary primality certificates."""
from functools import cache
from math import gcd, isqrt, prod

A = 9*313*2137**4*3456227**2
u = (A-7)//2
v = u+4
FACTORS = {
    317826956300521567: {2: 1, 3: 1, 19: 1, 1277: 1, 176711: 1, 12354677: 1},
    u: {2:4,3:3,29:1,40093:1,895103939:1,780469058297:1},
    v: {2:2,11:1,34217:1,733321:1,317826956300521567:1},
}


def trial_factors(n):
    q=2
    result={}
    while q*q<=n:
        while n%q==0:
            result[q]=result.get(q,0)+1
            n//=q
        q=3 if q==2 else q+2
    if n>1:
        result[n]=1
    return result


@cache
def certify(n):
    if n<=10000:
        assert n>=2 and all(n%k for k in range(2,isqrt(n)+1))
        return
    fs=FACTORS.get(n)
    if fs is None:
        fs=trial_factors(n-1)
    assert prod(p**e for p,e in fs.items())==n-1
    for p in fs:
        certify(p)
        for a in range(2,200):
            if pow(a,n-1,n)==1 and gcd(pow(a,(n-1)//p,n)-1,n)==1:
                break
        else:
            raise AssertionError((n,p))
    # Every prime divisor of n is 1 modulo every exact prime power in n-1,
    # by multiplicative order. A proper prime divisor is therefore impossible.


def main():
    fp={3:2,313:1,2137:4,3456227:2}
    sig=prod((p**(e+1)-1)//(p-1) for p,e in fp.items())
    outs = (2,13,157,11,1896831168511,11945508531757)
    assert prod(outs)==sig
    for p in {*fp,*outs,u,v}:certify(p)
    assert all(pow(p%313,156,313)==1 for p in outs if p!=2)
    assert gcd(A,sig)==1 and (sig-2*A+8)%97656==0
    assert A==2*u+7 and gcd(A,u*v)==1
    N=A*u*v
    assert sig*(u+1)*(v+1)<2*N
    small=[d for d in range(1,31) if N%d==0]
    assert small==[1,3,9]
    bad = []
    for ell in outs:
        if ell==2:
            continue
        r = 4*pow(A,-1,ell)%ell
        witness = pow(r,(ell-1)//gcd(312,ell-1),ell)
        if witness!=1:
            bad.append((ell,witness))
    assert bad==[(157,64),(11945508531757,11945505075530)]
    roots=[p for p in range(1,157) if (9*pow(p,10,157)+4)%157==0]
    L=312
    mandatory=prod((p**gcd(e+1,L)-1)//(p-1) for p,e in fp.items())
    observed=0
    for mask in range(1<<len(fp)):
        multiplicative=prod((p**(e+1+L*((mask>>i)&1))-1)//(p-1)
                           for i,(p,e) in enumerate(fp.items()))
        observed=gcd(observed,multiplicative)
    assert mandatory==observed and all(mandatory%ell==0 for ell,witness in bad)
    print("Exact common divisor sum across all overlapped extensions:",mandatory)
    print("Blocked 312th-power residues (prime, certificate):", bad)
    print("One ordinary exponent ten: admissible residues modulo 157:", roots)
    print("Prime pair:",u,v)
    print("Cofactor A:",A)
    print("sigma(A):",sig)
    print("Required sigma(A) minus actual:",2*A-8-sig)
    print("Excess of the full integer:",sig*(u+1)*(v+1)-2*N)
    print("Divisors through 30:",small)
    print("Independent prime certificates and splitting/residue checks passed.")


if __name__=="__main__":
    main()
