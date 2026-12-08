# Audit of the square-exterior reciprocal-symbol condition

Terra Nonexistence I, 8 December 2026. The director supplied the deduction. This reviews it against the corrected excess identity in `thing2-unitary-deficiency-six-audit-terra.md` and Nonexistence II's prior `first-abundance/actual-excess-ii/exterior-square-offset-audit.md`. The latter supplies the rigid offset setup and earlier mod-24 restrictions; this note does not reprove the four-block rigidity or claim full exclusion. Other Jacobi supplier work is cited in `e4-square-terminal-jacobi-terra.md`; no literature-wide novelty claim is made. Independent external review remains open.

Assume the stated rigid setting: P=1155T with 385T−384σ(T)=1, N=PR has its true excess E=P+r+j, j∈{−2,2}, and d=r−P. The corrected same-E identity is

    E/6=Kσ(R)−(K+1)R,    K=385T−1=384σ(T).             (1)

Thus 6|(d+j), b=1+(d+j)/6 is integral, E/6=K+b, and

    R≡−b (mod K).                                        (2)

If all exterior block heights are even, R is a square coprime to 6, so R≡1 mod24. As 24|K, (2) gives b≡23 mod24. The rigid lower bound d≥−2 makes b>0 in these allowed residue classes. These conclusions use actual E and agree with the preceding offset audit.

Suppose additionally gcd(R,K)=1; equivalently gcd(b,K)=1 by (2). Then −b is a quadratic-residue unit modulo each prime power of K. Write K=2^ν k with k odd. The Jacobi symbol (−b/k)=1. Because b≡3 mod4, reciprocity cancels the (−1/k) factor and yields (k/b)=1. Because b≡7 mod8, (2/b)=1; therefore

    (K/b)=1,       (−K/b)=−1.                            (3)

Factor b. Some odd prime ℓ occurs to odd valuation and satisfies (−K/ℓ)=−1. Such an ℓ cannot divide 385T, because then K=385T−1≡−1 modℓ and −K≡1 modℓ. The conclusion is an external nonresidue factor, not an existence or distinctness result for several offsets. For general b, coprimality with K is an additional condition unless separately established; its failure corresponds exactly to a common prime of b and the physical exterior R.

For the two specified first offsets the needed unit condition is automatic under the rigid hypotheses, without assuming global gcd(N,E)=1: their b values are 23 and 47, whereas every prime base of R is at least r≥P−2≥1153. Thus b∤R, and (2) gives b∤K. At (j,d)=(−2,134), b=23 and K≡17T−1 mod23. At (j,d)=(+2,274), b=47 and K≡9T−1 mod47. Since each b is a prime 3 mod4, (3) makes these respective residues **nonzero squares**. Neither statement asserts that the corresponding offset or prime tuple actually exists.

As a direct arithmetic specialization to the known deficiency-six seed T=547·1291, T≡8 mod23 and 17T−1≡20 is a nonsquare mod23; so this seed cannot support the all-even exterior at the first (−2,134) offset under the cited rigid hypotheses. At 47 it has T≡2 and 9T−1≡17, a square; that second test does not exclude the seed. These are symbolic residue checks, not a replay of the rigid branch or a search.

## Why the unit hypothesis cannot be dropped from the general lemma

A modular control, not an F(T)=1 solution, is T=19201≡1 mod384, K=385T−1=7392384, b=23 and z=271699. Exact integer arithmetic gives z²≡−23 modK, gcd(z,K)=23, and gcd(z,6)=1. Thus R=z² is a square coprime to 6 satisfying (2), while gcd(R,K)>1 and the Jacobi unit argument is unavailable. This control does not satisfy the deficiency-six prefix equation and is not an actual survivor; it only rejects inferring the unit property from squarehood and congruence alone. In the b=23 and b=47 rigid cases the physical exterior-prime lower bound supplies the missing unit property as explained above.

`check-exterior-square-jacobi-terra.py` verifies these exact residues and the modular control without a sweep. The audit does not re-establish the earlier first-offset list, the small-prime triple sieve, or unrestricted solutions of F(T)=1.
