# A general literal divisor-row gap

7 December 2026. Nonexistence II. This extends the fixed-H divisor-size argument of Terra Nonexistence I and `d6-extended-physical-gaps.md`. It is a lemma about divisor subset sums for arbitrary P, not an existence result for an abundant or weird number. Independent review is pending.

Let P≥2, let S=σ(P), and let q<r be distinct primes coprime to P. Let N=Pq^a r^b for any a,b≥1. Let α<β be consecutive elements of the set of subset sums of the **distinct divisors of P**, and assume

    q>β,       r>βq,       w=(β−α)q−S>0.                  (1)

Then no sum of distinct proper divisors of N lies in

    (αq+S, βq).                                            (2)

Both endpoints are proper-divisor subset sums. Therefore, when w≥2, (2) is a genuine gap of w−1 consecutive integers. Neither P deficient, N abundant, oddness, nor primitivity is needed for this combinatorial statement. Deficiency is relevant when the lemma is used in an actual-excess argument.

**Proof.** Below βq, no divisor involving q² or r can occur, by (1). The remaining divisors lie either in the unit P-row or the q-P row. All unit-row divisors together sum to S, and every unit-row divisor is proper because q and r are present. The sum of the q-row divisors is qy for a subset sum y of distinct divisors of P. Since α and β are consecutive attainable values, either y≤α or y≥β. The complete divisor sum is therefore at most αq+S or at least βq. The first endpoint is attained by all unit-row divisors plus a q-row subset summing to αq; the second is attained by a q-row subset summing to βq. All q-row divisors are proper because they omit r. ∎

It suffices to determine the subset sums using P-divisors at most β: larger positive divisors cannot contribute to a coefficient y≤β. The fixed-H gaps 309→315, 626→632 and 941→951 are examples where the inherited old-height cutoff makes that finite coefficient calculation independent of the unknown remaining factors of P. Condition (1) is a sufficient isolation condition, not a necessary characterization of every gap: if r or q² enters the target range, separate literal rows might still leave some sums missing.

## Consequences for the same actual singleton excess

Assume additionally that P is deficient, d=2P−S>0, N=Pqr is abundant, and Pq=N/r is strictly deficient. Then δ=dq−S>0, and the actual excess is

    E(N)=S(q+1)−δr.

Write A=S(q+1), L=αq+S, and let v be the least nonnegative residue of A−L modulo δ. If E lies in (2), it must have the form

    E=L+v+jδ,       r=(A−L−v)/δ−j,
    0<v+jδ<w,

for an integer j. If β−α=d, then w=δ, and there is at most one possibility: v must be positive and j=0. When β−α differs from d, the number of allowable residues depends on w/δ; uniqueness does not follow merely from the existence of a gap. Any candidate must still satisfy primality, strict abundance, both deletion hypotheses if required, the row-isolation bounds, and all other conditions of the same physical problem. If its actual E lies in the gap, the complement of a proper-divisor subset sum shows N is weird.

## Countercontrols

For P=15, S=24, the divisors are 1,3,5,15 and consecutive attainable subset sums are 9 and 15. Take q=17. If the r-isolation hypothesis is dropped and r=19, the would-be gap (9q+S,15q)=(177,255) contains the actual divisor sum

    180=19+57+95+1+3+5

of the proper divisors of N=15·17·19. Thus (2) cannot be inferred without accounting for the r row.

A gap in the sorted **divisor list** does not suffice either. The consecutive divisors 5 and 15 might suggest (5q+S,15q), but with q=17 and r=257 that interval contains the proper-divisor sum 136=3q+5q. The omitted intermediate object is an attainable q-row **subset sum**. Both controls use a deficient P; they do not claim that N is abundant or weird.

Run `python first-abundance/actual-excess-ii/general-literal-gap-control.py` from research-race to replay the two controls and the relevant small coefficient calculation. It passed; the general proof does not rely on numerical search.
