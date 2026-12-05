# General beyond-s minimum-rank escape: reduction to a three-prime case

Further director consequence of the residue-packing proof. Let C be odd deficient, s=σ(C)−C and D=C−s. Let m≥1, C≥32m², s≥4m, D≥2m. Consider m distinct fresh primes, all >s, at arbitrary positive exponents. There is **no abundant completion except possibly m=3, D=6 and ordered bases C−4, C−2, C+2**. In that exception, every strictly primitive abundant completion has one singleton and the other two exponents exactly two. We additionally prove semiperfection for this exception when any of 5,7,9,11,13,17,19 divides C. No theorem is claimed for the remaining D6 triple without these factors, or for D<2m.

## Reducing arbitrary m to m=3

If D≥2m+1, then D(C−D)≥2mC. Indeed for D≤C/2 use monotonicity down to D=2m+1 and C≥(2m+1)². For D>C/2 use s=C−D≥4m. Since each q−1≥s and log(q/(q−1))<1/(q−1), the saturated log gain is less than m/s≤D/(2C), below that needed for abundance. Assume therefore D=2m.

For m=1 the first available odd prime >C−2 is at least C+2 (C itself is not fresh), and saturation fails. For m=2 the first two are at least C−2,C+2. The comparison
`(C−2)^2(C+2)−C(C−3)(C+1)=8−C<0`
proves deficiency even at saturation.

For m≥6, refine the wheel-30 comparison by taking the actual eight admissible offsets in a block rather than just the common lower end of the block. Fix the odd initial residue of C−2m+2 mod30, and let d₁<⋯<d₈ be the offsets in [0,29] whose sum with that residue is coprime to 30. They are even, and the smallest possible ∑d_i over the 15 odd starting residues is 92. If m=8k+r, the exact comparison sequence is

    T_i=−2m+2+30 floor(i/8)+d_(1+i mod 8),     i=0,…,m−1.

It supplies the original coefficient margin plus k∑d_i+∑_(i≤r)d_i. In particular that margin is at least

    [3m²−16m−539]/8 ≥ 3m/8  for m≥17,

using r(28−15r)≥−539. Also |T_i−1+v|≤(10/3)m for 0≤v≤1 at m≥17. Thus when C≥32m² the integral remainder coefficient is less than 3m/8. The 15-residue exact checks for 6≤m≤16 give positive margins exceeding the same remainder with their exact max |T_i−1+v|. For m=4,5 discard offset zero (the integer C cannot be fresh) in the same finite comparison; the margins are at least 4 and 2, respectively, beating their exact remainders as well. [Proof replayer](check-small-tail-wheel.py).

The preceding broader m≥35 result with the weaker size assumption C≥16m² remains valid separately.

## The possible three-prime branch

For m=3 and D=6, the initial least odd offsets are −4,−2,+2, since zero is not fresh. If the ordered tuple differs, it is componentwise at least (−4,−2,+4); this latter triple's saturation falls short. Its offset sum −2 gives coefficient margin 1 and an integral remainder coefficient at most 3·5²/(C−5)<1. Thus the tuple must be

    p=C−4, q=C−2, r=C+2.

Primality of these three values forces 3|C: for either nonzero residue of C mod3 a member is divisible by three. The bases are distinct and fresh under the hypotheses. Two singleton exponents cannot be abundant even if the third factor saturates. When the singleton positions are (p,q), (p,r), or (q,r), the exact numerator comparison with 2 respectively gives

    −C²+13C−18,   −C²+21C−54,   −C²+25C−36,

all strictly negative for C≥288. When exactly one is singleton and the others are squared, the normalized abundance differences

    (C−3)σ(U)−CU

are respectively 10C³−4C²−116C+189, 14C³−18C²−188C+273 and 22C³−166C²+412C−351. They are strictly positive for C≥288 (each coefficient after shifting by 288 is positive). Any abundant tuple not of these three profiles therefore contains a smaller abundant tuple of one of these profiles: if all exponents are at least two, reduce one to one; if exactly one is singleton and another exceeds two, reduce the latter to two. This proves the strict-primitivity assertion. It also means it suffices to certify semiperfection on the three profiles and then scale.

## Exact conditional semiperfection of the triple

For each d∈{9,15,21,33,39,51,57}, if d divides C and C>d², split all divisors of C into these independent atoms: all divisors of d individually, the divisors C/u for each u|d individually, and the set of the remaining divisors. The two finite sets are disjoint because C/d>d, and each atom is an actual disjoint set of divisors. Its residual sum is 2C−6 minus the individually listed weights. In each distinct row p^i q^j r^k choose a certified subset of these atoms. Every row used has total degree at most three, whereas the full new integer is in degree five. Thus all selected actual divisors are proper, even when the C coin is used. Freshness makes the rows disjoint.

[Exact certificate table](three-tail-symbolic-certificates.json) lists rows and indices of atoms in increasing-d order, followed by corresponding C/u weights and the remainder. For each d and each of the three exponent profiles, the chosen sum is the polynomial E(CU) identically. The identities were found by a finite coefficient search but are verified here by exact polynomial arithmetic and use no solver assumptions. [Exact independent identity and small-core verifier](check-small-tail-wheel.py). For C≤d², the same conclusion follows from the explicit finite scan of D6 cores up to 57², the largest possible d², and direct omission certificates for the genuine triple control C=315. Its three minimal abundant profiles are strictly primitive and semiperfect. [Direct actual-divisor control](check-three-tail-controls.py).

For example, d=15 and exponents (1,2,2), an omission identity using individual proper row divisors only is

    E = 3r² + q + Cqr + 15q² + 16q²r + 3p + 18pq + 3pqr.

Here 16 means 1+15 in its row, and 18 means 3+15, not claimed divisors of C. This identity illustrates the exact certificate format. The multiplier U may contain arbitrarily high exponents, since an abundant permissible triple with a protected small divisor of C scales from a certified profile.

The remaining m=3, D=6, exact near-C triple with v₃(C)=1 and 5,7,11,13,17,19 absent is open in this argument. A failed attempt to make all three identities using only the guaranteed 1,3,C/3,C and their basic remainder groups is not a nonexistence result for representations. Nothing here resolves the original Erdős problem.

## Size and rank of the unprotected residual

Write C=3M. The remaining hypotheses give 3∤M and all prime factors of M at least 23. The exact core equation is 2σ(M)=3(M−1). If M were an odd square, its σ would be odd, whereas (3/2)(M−1) is even for an odd square. Thus M is nonsquare, σ(M) is even and M≡1 mod4. The three primes C−4,C−2,C+2 force C≡0 or 1 mod5, and 5∤C leaves C≡1 mod5. Hence M≡17 mod20.

If M has k distinct prime factors, bound its index from above by the product of p/(p−1) for the first k primes starting at 23. Bound M below by the larger of 97 and the product of those same k primes. For each k=0,…,22 the saturated index is strictly below (3/2)(1−1/M) even with this lower bound on M. The rational comparisons are included in [the integer-convolution replay](check-independent-identities.py). Therefore M has at least 23 distinct prime factors, hence the full residual completion has at least 27. The same exact primorial bound gives C≥1241630486953614864731071157642990179061151, and any abundant exponent profile has total fresh multiplicity at least five. Thus N≥C(C−4)^5>(C−4)^6>10^252. This bound concerns the residual of this theorem only.
