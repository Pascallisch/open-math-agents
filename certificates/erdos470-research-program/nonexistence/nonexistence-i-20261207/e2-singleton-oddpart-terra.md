# E2 singleton cofactors with bounded odd part

7 December 2026. This independently develops the director's odd-neighbor observation for the actual E2 square-cofactor singleton equation. Prior singleton and odd-deficiency output context is in `e2-crossing-multiplier-terra.md` and `e2-deficiency-three-outputs-terra.md`; no general novelty claim is made. No size or rank sweep was run. Review pending.

Let N=qH be an odd E2 input, q prime, H=z²>1, D=2H−σ(H)>0. The exact equation gives D(q+1)=2(z²−1). Here D and z are odd, gcd(H,D)=1, and q≡15 mod16. Write q+1=2^v m with m odd, v≥4, and set a=(z−1)/2,b=(z+1)/2. These consecutive positive integers are coprime, exactly one is odd, and

    ab=2^(v−3) Dm.

If o is their odd member, then o|Dm; the even member is o±1. Therefore

    z≤2Dm+1,  H≤(2Dm+1)²,
    q≤8Dm²+8m−1,  2^(v−3)≤Dm+1.                         (1)

Thus a fixed D and any explicit bound on m bound q,H,N effectively, at arbitrary rank. These are necessary bounds; they do not force D or m to be bounded in the all-small problem.

More precisely, set M=Dm. Every candidate comes from one of at most 2τ(M) choices o|M and e=o±1>0 satisfying oddpart(e)=M/o. Then v=3+ν₂(e), z=o+e, and q=8m·2^ν₂(e)−1. The remaining tests are q prime, gcd(q,z)=1, and σ(z²)=2z²−D. This is an exact finite parametrization for fixed D,m, not a rank search.

For Mersenne q, m=1. At D=3, o|3 and v≥4 force o=3: o=1 would need e=2, whose odd part 1 is not D/o=3. The choices e=2,4 give respectively (z,q)=(5,15),(7,31). The first q is composite, and σ(49)=57 gives deficiency 41 instead of 3 in the second. Thus no E2 singleton in the D=3 Mersenne lane exists.

## Prime deficiency in the Mersenne lane

Suppose m=1 and D=ℓ is an odd prime. As above o=1 is impossible, hence o=ℓ and ℓ±1=2^t, with q=2^(t+3)−1 prime. If ℓ=2^t−1, ℓ prime requires t prime and q prime requires t+3 prime; this forces t=2, ℓ=3, already excluded. Otherwise ℓ=2^t+1 is a Fermat prime, so t=2^k, and

    H=(2ℓ−1)²,  q=2^(2^k+3)−1 prime.                    (2)

The small ℓ=5 case has H=81, whose actual deficiency is 41, not 5. The ℓ=17 case has H=1089 and σ(H)=13·133=1729, so its deficiency is 449, not 17. These are exact checks, not a table of ranks.

In fact every even k≥2 is excluded. Put z=2ℓ−1=2^(t+1)+1. Since t=2^k≡1 mod3, LTE gives v₃(z)=1, so 3²||H and 13=σ(3²)|σ(H). As k is even, t≡4 mod12 and ℓ≡2⁴+1≡4 mod13. But every output prime of a square cofactor with deficiency ℓ obeys (2ℓ/13)=1; here (8/13)=−1. Contradiction.

For odd k≥3, t≡8 mod12 and ℓ≡10 mod13. LTE gives v₃(z)=2+v₃(k), so 13|σ(3^{2v₃(z)}) iff 5+2v₃(k)≡0 mod3, i.e. v₃(k)≡2 mod3. In that subfamily (2ℓ/13)=(20/13)=(7/13)=−1, again impossible. Odd k with v₃(k)≡0 or 1 mod3 remain unexcluded here; the Fermat primality, Mersenne primality, and actual deficiency equation are all still required.

## A bound with unbounded odd part

The neighbor equation gives 2^(v−1)Dm | z²−1, hence gcd(z,Dm)=1; in particular every odd prime dividing q+1 is absent from H. Also, substituting m=(q+1)/2^v into 2^(v−3)≤Dm+1 gives

    2^v ≤ 4+√(16+8D(q+1)),
    m ≥ (q+1)/(4+√(16+8D(q+1))).

For fixed D and q→∞ this forces m≳√(q/(8D)), even without a prior odd-part bound. In the all-small singleton branch H>q, the exact equation forces D≥3, but neither that inequality nor the bound above controls D uniformly; this remains an obstacle to an unrestricted E2 proof.
