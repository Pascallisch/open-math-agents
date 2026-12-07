# Excess four: dominant even block and cross-output dichotomy

7 December 2026. This is an exact conditional reduction for odd σ(N)=2N+4. The director supplied the cross-block Legendre observation and initial Euler congruences; Nonexistence I independently reconstructed them and obtained the q-block 1-mod-8 output refinement below. The output-neighbor congruence, general E=4 Euler restrictions and the separate dominant **odd**-block work are prior project results; see `output-neighbor-two.md`, `e4-cyclotomic-odd-output-audit.md`, and `literature/dominant-excess-four.md`. No full solution or new global exclusion is claimed. Independent external review remains outstanding.

## Exact first remaining even branch

Suppose an odd N with actual excess 4 has an even-height block p^a||N which is dominant, p^a≥N/p^a. The exact output-neighbor relation and parity give a=2, and with H=N/p²,

    H=p²−p+1,     σ(H)=2[(p−1)²+1].                            (1)

Indeed F=σ(p^a) is odd and divides H+2p, whose quotient is odd. Dominance gives H+2p<2F, so the quotient is one. For a≥4, F−2p>p^a, contrary to dominance. At a=2 it gives the displayed H and then (1) by substitution.

The right side of (1) has 2-valuation exactly one. If p≡2 mod 3, then 3||H, whence 4|σ(H), contradiction; p=3 similarly gives H=7 and σ(H)=8 instead of 10. Thus p≡1 mod 3. Every prime divisor of H is 1 mod 6, since it has order 6 for p. Its divisor sum has exactly one odd-height block q^b, with q≡1 mod 4, while all other heights are even. Therefore H≡1 mod 4 and p≡1 mod 4.

Conversely, any odd prime p satisfying the exact σ equality in (1) produces the odd abundant N=p²H with E=4. The foregoing deductions give 3∤N; since the only representation of 4 by distinct positive odd divisors is 1+3, this N would be weird. The block is automatically dominant since H<p². This is an exact one-parameter reformulation of this branch, not a claim that any p exists. For instance p=7 gives H=43, σ(H)=44 but the required value is 74.

## Global output restrictions and Euler refinement

Let U=σ(H)/2=(p−1)²+1. Every odd prime divisor of U is 1 mod 4. The odd E=4 input has gcd(N,σ(N))=1, so these output primes are disjoint from N. From (1), every H-base is 1 mod 3 and σ(H)≡2 mod 3; thus 3∤U.

The director's first refinement follows directly. Since (q+1)/2 divides U, it has only 1-mod-4 prime factors, so q≡1 mod 8. Every other H-block output is an odd product of 1-mod-4 primes; σ(q^b)/2 is therefore 1 mod 4. Reducing its geometric sum modulo 8 gives b≡1 mod 8. Then H=q^b u²≡1 mod 8 and H=p²−p+1 force p≡1 mod 8, hence p,q≡1 mod 24.

There is a further simultaneous restriction. For any prime-power block r^c||H and odd prime ℓ|σ(r^c), one has ord_ℓ(r)|c+1 (with order 1 if r≡1 mod ℓ). For even c this order is odd; at the unique odd-height q-block, v₂(b+1)=1. Because every such ℓ is 1 mod 4, its ℓ−1 has 2-valuation at least 2, so in both cases ord_ℓ(r)|(ℓ−1)/2. Quadratic reciprocity gives

    (r/ℓ)=(ℓ/r)=1.                                              (2)

The only even output factor is 2 from the q-block, and (2/q)=1 because q≡1 mod 8. Equation (2) is a per-block restriction; it does not say an output of a *different* block is a residue at r.

At any odd ℓ|σ(q^b), the global equation N≡−2 mod ℓ gives (q/ℓ)=(−2/ℓ)=(2/ℓ), since the square class of N is q and ℓ∤N. Combining with (2) forces ℓ≡1 mod 8. Thus every prime factor of both (q+1)/2 and σ(q^b)/2 is 1 mod 8. The former implies q≡1 mod 16; reducing the latter's geometric sum modulo 16 then gives b≡1 mod 16. Together with q≡1 mod 3,

    q≡1 mod 48,    b≡1 mod 16.                                 (3)

This holds on both sides of the dichotomy below.

Also, for every H-prime r≡1 mod 4 and odd prime t|c+1, the factor σ(r^{t−1}) divides σ(r^c), has only 1-mod-4 prime factors and is congruent to t mod 4. Hence t≡1 mod 4. In particular every even exponent at a base 1 mod 4 is divisible by 4. This is necessary, not sufficient for its entire output to satisfy the restrictions.

## Cross-block donors or a quartic core

For every prime r|H, ord_r(p)=6 and the exact U in (1) satisfies

    U≡1−p≡p⁻¹ (mod r),     (U/r)=(-1)^{(r−1)/6}.              (4)

If r≡7 mod 12, its height is even and (4) is −1. Thus some odd prime ℓ|U occurs to odd valuation and has (ℓ/r)=−1. By (2) it cannot come from σ(r^c); at least one **different** H-block must supply it to odd valuation. Reciprocity gives (r/ℓ)=−1. Because ℓ≡1 mod 4, the full 2-part of ℓ−1 divides ord_ℓ(r), so 4|ord_ℓ(r). This produces a compulsory cross-block donor for each r≡7 mod 12, but the same ℓ or supplying block may serve multiple r; no distinctness or rank growth is implied.

Otherwise every H-base is 1 mod 12. The even heights are multiples of 4 and b≡1 mod 16, hence H=q z⁴ and

    4qz⁴=(2p−1)²+3.                                             (5)

Since z is odd and 3-free, z⁴≡1 mod 48; (3) and p≡1 mod 24 then give p≡1 mod 48. Also z>1: if H=q is prime, substituting σ(H)=H+1 into (1) would give (p−1)(p−2)=0. If z has no prime factor besides q, then b≡1 mod16 and z>1 force b≥17. Neither (5) nor its congruences is known to be impossible.

## A local countercontrol

The genuine block 7⁶ has successor 7≡3 mod 4 and

    σ(7⁶)=137257=29·4733,

where both factors are prime and 1 mod 4. Hensel lifting a simple root p≡3 mod 7 of p²−p+1 to mod 7⁷, then choosing the residue shifted by 7⁶ and imposing p≡1 mod 24 via CRT, gives a reduced progression. Dirichlet supplies infinitely many prime p in it, each with 7⁶||p²−p+1. This shows that the successor restriction for bases 1 mod 4 cannot simply be applied to bases 3 mod 4. It is a local prime/block control only: the whole σ equation (1), donor graph, gcd conditions and weirdness are not asserted for that progression.
