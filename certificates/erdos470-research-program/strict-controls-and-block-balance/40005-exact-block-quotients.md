# Absolute-excess block quotients over 40005

Let X=40005, A=13335 and B=13312=2^10·13. Suppose N=XU has σ(X)<E=6m<P⁻(U), all tail bases are fresh to X, and

    Bσ(U)−AU=m.

The high-gap hypotheses give m>13312 and every tail base exceeds B. Earlier work then shows gcd(m,B)=1 and that U is primitive at index A/B: every proper V|U has Bσ(V)<AV. Suppose in addition U is square, as in the distant fixed-conductor slice. For each p^a||U, a≥2 even, put V=U/p^a. Reduction of the exact equality modulo p^a gives

    J_p = Bσ(V)+m(p−1) = t_p p^a,      t_p∈Z_{>0}.

Indeed σ(p^a)(1−p)=1−p^(a+1)≡1 mod p^a. Since p>6m and p>B, gcd(p,B)=1. Also J_p≡m(p−1) mod B and gcd(m,B)=1, hence the more precise budget

    gcd(t_p,B)=gcd(p−1,B)=:c_p.

In particular t_p≥c_p. Since Bσ(V)<AV and m(p−1)/p^a<1/(6p^(a−2)),

    (6c_p−p^(−a+2)) p^(2a) < 2N.

Every tail block therefore obeys p^(2a)<2N/11; if p≡1 mod52, then c_p≥52 and p^(2a)<2N/311. At exponent a=22 the loss term is at most 1/p^20, so the coefficient is essentially 6c_p. These statements apply simultaneously at arbitrary rank and restrict absolute block heights, but the remaining cofactor V can still grow without bound; they do not prove nonexistence.

For a check of the exact quotient budget, U=577 has m=41, E=246<577 and J=36928=64·577, with gcd(64,13312)=gcd(576,13312)=64. It yields the actual strictly primitive semiperfect XU=23082885 but is not a square-tail or high-gap control. Taking U=577² keeps the quotient identity t=64 but gives m=36969, E=221814>577 and p^4>2N/11; this shows the small-absolute-excess hypothesis cannot be dropped from the numerical bound. `check-40005-block-quotient.py` verifies both exact controls. General fixed-excess O(√N) block bounds already appear in `literature/dominant-height.md`; the residue-sensitive gcd budget and constants here are a targeted refinement, with broader priority unverified.
