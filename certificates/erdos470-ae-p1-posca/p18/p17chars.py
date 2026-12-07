"""AE-P17: power-residue tests from 104 sigma(Q)=105 Q+157 reduced modulo sigma(p^h) for a full block p^(h).
p^(h+1) = 1 mod sigma(p^h) so p^h = p^{-1}, giving 105 L = -157 p^{-1}... i.e. 105 L p = -157  (L = Q/p^h, gcd).
Exterior L a perfect k-th power => lambda = -157 (105 p)^{-1} is a k-th power residue mod every prime q | sigma(p^h)."""
import cypari2
pari=cypari2.Pari()
def sig(p,h): return (p**(h+1)-1)//(p-1)
def analyse(p,h):
    S=sig(p,h); fac=pari.factor(S)
    qs=[(int(fac[i,0]),int(fac[i,1])) for i in range(int(pari.matsize(fac)[0]))]
    out=[]
    for q,e in qs:
        lam=(-157*pow(105*p,-1,q))%q
        # proof of primality of q: PARI isprime(q,1) = Pocklington-Lehmer / APRCL certificate when q<2^64 trivial
        assert pari.isprime(q,1)
        ks=[int(k) for k in pari.divisors(q-1) if int(k)>1]
        excl=[k for k in ks if pow(lam,(q-1)//__import__('math').gcd(k,q-1),q)!=1]  # lam not a k-th power residue
        out.append((q,e,lam,sorted(set(excl))))
    return S,out
import math
for p,h in ((317,4),(631,1),(631,3)):
    S,out=analyse(p,h)
    print(f"p={p} h={h} sigma={S}")
    allk=set()
    for q,e,lam,excl in out:
        prim=[k for k in excl if all(k%j for j in range(2,k)) ]
        print(f"   q={q}^{e} lambda={lam} prime k excluded: {prim}")
        allk|=set(excl)
    # smallest perfect-power exponents k>=2 NOT excluded by any q
    ok=[k for k in range(2,60) if not any(math.gcd(k,q-1)>1 and pow(lam,(q-1)//math.gcd(k,q-1),q)!=1 for q,e,lam,_ in out)]
    print("   exponents k<60 not excluded (controls):",ok[:15])
