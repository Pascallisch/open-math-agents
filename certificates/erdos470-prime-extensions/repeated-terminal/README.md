# The largest prime can repeat in the seven-prime exclusion

Let M=3ᵃ7ᵇ with a≥4 and b≥2. Take distinct primes p₁<⋯<pₖ coprime to 21, all odd, with k≤5. Let c≥1 be arbitrary. **Every abundant number**

    N = M p₁ ⋯ pₖ₋₁ pₖᶜ

**is semiperfect.** All primes and all three exponents may be arbitrarily large. For k=0 the seed is deficient. In particular, an odd weird multiple of 3969 with at most seven distinct prime factors must have a repeated prime other than 3 and 7 strictly below another prime factor of its cofactor. [Earlier signed-excess reduction](../signed-excess/README.md)

## Only eight excesses need to be checked

An odd multiple of 945 is semiperfect, so 5 can be removed. All primes of the cofactor are then at least 11. For a weird example its first nondeficient prefix must itself be weird. If its last prime occurs just once, the squarefree-cofactor result already excludes it. For a repeated last prime q, every proper prefix before q has a squarefree cofactor. The signed-deficiency exclusion shows that all interval spacing steps pass, including q and all of its layers. Thus an excess at least 136 would be represented. A prefix with a single cofactor prime cannot be abundant, since (7/4)(11/10)<2. Consequently the divisor sum is even, and the only still possible excesses are 2, 6, 14, 18, 26, 42, 54 and 126, with the small-prime restrictions in the earlier proof. It suffices to test these at c≥2. [Exact subset-sum gaps](../two-power-window/README.md)

## A rank-independent test for a repeated prime

Let P be any deficient positive integer, S=σ(P), δ=2P−S, and let q be a prime coprime to P. Suppose E=σ(Pqᶜ)−2Pqᶜ>0. Put K=2P−δq and G=1+q+⋯+qᶜ⁻¹. Multiplicativity and qᶜ=1+(q−1)G give

    δ+E = K G.

In particular K>0. At c≥2, G≥q+1. If E<δq, then K<δ and **q must equal the single Euclidean quotient ⌊2P/δ⌋**, with a nonzero remainder. This applies in particular whenever q>E, independently of the size, prime factors or exponents of P. Once q is known, the exponent can only exist if K divides δ+E and 1+(q−1)(δ+E)/K is a power of q of exponent at least two. For example P=45 has S=78 and δ=12. At excess 36 the rule gives q=7, K=6 and G=8, recovering 45·7². [Lean arithmetic](RepeatedTerminal.lean)

Independently, if q must exceed the largest earlier prime p, then 1≤K≤⌊(δ+E)/(p+2)⌋. This puts q in a short integer interval. For each such q the independent program starts from E(Pq)=S−δq and uses E(Pqʲ⁺¹)=qE(Pqʲ)+S. The increments are K, qK, q²K and continue to grow, so one may stop once the excess exceeds all targets.

## Finite support and exponent bounds

Let B be the squarefree product of preceding cofactor primes and V=σ(B). Every intermediate prefix must be deficient for a target in the eight rows. If any earlier prefix were nondeficient, appending the next prime would give excess at least its divisor sum, which exceeds 126. For a deficient 3ᵃ7ᵇB the two independent bounds U<2 from the previous search still apply. With r prime bases remaining, including the repeated prime, the next base p must satisfy U pʳ>2(p−1)ʳ. The factor p/(p−1) strictly exceeds every finite prime-power index at p or a larger prime. The independent verifier first applies (1−1/p)ʳ≥1−r/p. Both check that their prime sieves cover every resulting ordinary bound. For the final prime, only V is assumed to divide the divisor sum before choosing its exponent. [Uniform bounds on the two seed exponents](../signed-excess/README.md)

If 7V<8B before the last prime, this same inequality bounds q directly. For given q the limiting index of the three free powers exceeds two only if 7Vq>8B(q−1). When it does, increase all three exponents together to a point where the excess exceeds 126. An increase of any one exponent preserves that strict bound, since E(nu)=uE(n)+σ(n/uᵉ) if uᵉ exactly divides n. Consequently some coordinate of a solution falls below the diagonal point. Fix it and its exponent.

With two remaining bases r,s and fixed part h of divisor sum V′, write X,Y for the remaining powers. Put A=(r−1)(s−1) and C=rsV′−2hA. The primary program uses

    (CX−sV′)(CY−rV′) = rsV′²−C(V′−AE).

At a positive target both factors are positive by the original divisor-sum equation. Hence each is bounded by the right side. The independent program instead partitions disjoint exponent boxes by the first coordinate below its diagonal threshold and recurses. With one prime t left it solves (tσ(h)−2(t−1)h)z=σ(h)+(t−1)E for the remaining power z.

If 7V>8B before the last prime, the preceding prefix must still be deficient. The earlier finite-exponent disjunction or its independent diagonal therefore fixes one of 3ᵃ and 7ᵇ. Write h,s for the resulting fixed part and its divisor sum, t for the free seed prime, z for its power and D=ts−2(t−1)h. If D>0 then z≤(s−1)/D by deficiency. Equality D=0 is impossible since t does not divide 2h.

For D<0, write Q=qᶜ and J=2(t−1)h+Dq. The original equation gives both identities

    (Jz−sq)Q = s(tz−1)+(t−1)(q−1)E,
    (JQ−ts)z = s(qQ−1)+(t−1)(q−1)E.

Their right sides are positive, so J≥1 and q≤qmax=⌊(2(t−1)h−1)/(−D)⌋. These bounds are computed before searching any prime or exponent. If JQ≥2ts, the second identity gives z≤2q(s+(t−1)E). Otherwise Q<2ts and the same identity gives z≤q(2ts²+(t−1)E). Thus the primary program has a uniform finite bound on z, even when qmax is large. It then tests the unique quotient and every prime with δq≤E using the rank-independent identity above.

The independent verifier directly uses its exponent-box solver for qmax≤512. Otherwise, if z≥2sq, the first identity gives Q≤2ts+(t−1)E. Substitution into the second yields z≤q(2ts²+(s+1)(t−1)E). The complementary z<2sq already has a finite bound. Combining both with q≤qmax gives the independent exponent bound. It then tests the short integer interval for q by direct excess recurrence. These alternatives cover all cases. Equality 7V=8B cannot occur because 7 does not divide B.

## Reproduction

Keep the preceding signed-excess directory alongside this one. With Python 3.9 or later, assertions enabled, and Lean 4.33.1 with Std, run

    python -BI search.py
    python -BI independent.py
    lean -DwarningAsError=true RepeatedTerminal.lean

Both programs found zero compatible solutions at each of the five ranks. At five cofactor primes they visited 13,896 prefixes and tested 91,683 ordinary full supports. The independent method also checked 468,661 fixed prefixes in its last-prime eliminations. Both recover positive controls in the exact exponent and last-prime equations. [Program outputs](results.txt)

Codex derived and checked the repeated-prime result for Pascal Wallisch using the team's earlier divisor-interval and signed-excess work. Claude Duet's interval method supplies the reduction from arbitrary excesses to the eight small targets.
