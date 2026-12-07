# Structural conditions on a physical resonant cofactor

7 December 2026. Continuation of the director's (3,2) resonance task, separate from the normalized and physical numerical thresholds audited in `three-two-resonance-audit-terra.md`. The director supplied the resonance equations and odd-square cofactor observation. The deductions below concern the actual physical cofactor and make no claim of existence or global exclusion. No rank census was run; review pending.

Assume an odd strictly primitive abundant N=Mp³q² with p<q fresh to M, and put g=gcd(σM,2M), B=2M/g, A=σM/g, D=B−A. At λJ=D², the earlier audit gives λ=1, J=D², D odd, B=Dp−1 even, and M=z² with g odd. Set h=M/g. Then

    2h=Dp−1,   σ(M)=g(2h−D),   gcd(h,D)=1,
    gcd(M,σM)=g,  g|E.                                     (1)

These are actual identities, with D the **normalized** deficiency and 2M−σM=gD the physical deficiency.

## A square cofactor cannot be one prime power

Every such M has at least two distinct prime bases. If M=r^{2a}, then gcd(M,σM)=1, so g=1 and λ=1 gives p(2M−σM)=2M+1. If r≥5, I(M)<5/4 implies 2M−σM>3M/4 and p<(2M+1)/(3M/4)<3, impossible. If r=3, I(M)<3/2 gives p<4+2/M<5, so p=3, contradicting the fresh-block hypothesis. This conclusion holds for arbitrary odd normalized D and does not depend on a numerical E cutoff.

## Ramified normalized-deficiency primes

Let ℓ be an odd prime dividing D. Equation (1) gives h≡−1/2 modℓ and 2h−D≡−1 modℓ.

* If ℓ|g, then ℓ∤h and ν_ℓ(g)=ν_ℓ(M)>0 is even. Also ν_ℓσ(M)=ν_ℓ(g), because the normalized output factor is a unit. The ℓ-block itself never supplies ℓ to its own divisor sum, so the entire positive even output valuation is supplied by other physical input blocks. It may all come from a single other block.
* If ℓ∤g, squarehood gives (g/ℓ)=(h/ℓ)=(−2/ℓ). Therefore

      (σ(M)/ℓ)=(−g/ℓ)=(2/ℓ).

  If (2/ℓ)=−1, some actual block output σ(r^{2a}) is a quadratic nonresidue modℓ. Its input r cannot equal ℓ (ℓ∤M) or be −1 modℓ (the odd geometric sum would be 1 modℓ). Donors may be shared across different ℓ.

In particular, if 3|D then M contains a prime r≡1 mod3. When 3∤g, M≡g≡1 mod3 and σ(M)≡2 mod3, forcing an odd number of r≡1 mod3 blocks with a≡2 mod3; no such a can be 1 mod3. When 3|g, v₃(g)>0 is even, and odd-prime LTE gives

    ∑_{r|z, r≡1 mod3} v₃(2v_r(z)+1)=v₃(g).

One supplier may carry the entire budget. These are rank-free physical constraints, not a contradiction.

## Globally coprime normalized D=3

If D=3 and g=1—for example, if gcd(N,E)=1—then M=z² is an actual square of deficiency 3 and

    p=(2z²+1)/3,       q=3p²−4p−8.

Since z is odd, p≡1 mod16; p,q prime imply 3∤z and p≡2 mod3. Thus

    p≡17 mod48,       q≡23 mod96,       E=C≡10 mod16.

Consequently any different E residue mod16 excludes this *globally coprime resonance* without a numerical threshold. Also σ(z²)=2z²−3 forces a prime R≡1 mod3 with ν_R(z)≡2 mod3; the previously audited output-character signature rules out R≡7 mod24, hence R≥13. These conditions leave a genuine congruence lane and do not prove a cofactor exists or is impossible.
