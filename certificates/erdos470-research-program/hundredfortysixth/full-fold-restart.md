# Completing the wider fold and restarting from a deficient stage

With the same core, exponents, ordered fresh primes and seed hypotheses as the [seeded proper-layer theorem](../hundredfortyfifth/proper-layer-seeded-fold.md), its conclusion can be improved to the entire proper-divisor interval

\[
[A,\sigma(CB)-CB-A].
\]

No deficiency assumption on \(pB\) or least-counterexample hypothesis is needed. As before, \(C\) is composite, \(p=P^-(C)\), and all fresh bases are at least \(p\). Director extension of the seeded fold, with independent Team Nonexistence verification.

The earlier proof gives \([A,s\sigma(B)-A]\) from all proper-old layer blocks, where \(s=\sigma(C)-C\). All unused proper coins now have the shape \(Cv\), \(v\mid B, v<B\). The largest is \(CB/q_{\min}\). If the total exterior degree is at least two, the divisors \(1,B\), and the bare seed primes \(q\in V\) are mutually distinct. By initial symmetry, \(2A\le s+\sum_{q\in V}q\). Thus the interval cardinality is at least
\[
s\big(B+1+\textstyle\sum_{q\in V}q\big)-s-\textstyle\sum_{q\in V}q+1\ge sB.
\]
Since \(C/p\) is a proper divisor of \(C\), this is at least \(CB/q_{\min}\). If \(B=q\) is a prime singleton, the only remaining coin is \(C\). The interval cardinality is at least \((s-1)q+1\ge C\), because \(1\) and \(C/p\) are distinct proper divisors. Consequently every unused coin can be added, each no larger than the existing interval cardinality. No new overlap assumptions are introduced. The final right endpoint follows by symmetry and total mass. For a deficient old core, \(A\le(s+\sum V)/2\le(C+B)/2<CB\). In particular actual abundance and \(E\ge A\) imply semiperfection.

## Restart with a certified gap

If a completed stage \(C'=CB\) is deficient, the full interval provides a new proper-core center. With \(s'=\sigma(C')-C'\), its cardinality is \(s'-2A+1\), and the maximum gap of its entire proper-divisor subset-sum set is at most \(\max(1,A)\). The latter follows by reflecting around the center, with endpoints 0 and \(s'\): the two uncovered end bands each have total length \(A\). This is a new certified gap bound, not the assertion that the original gap \(\Delta\) is inherited.

At a next disjoint stage one may use the entire completed core \(C'\) and its new certified gap; apply a fresh seed and the same row tests, or use no additional seed if the old width already suffices. An arbitrary finite chain of successful stages can therefore be folded by induction, using each stage's own ratio cap instead of a common cap across the whole support. For example the [separated 585 control](../hundredfortyfifth/proper-layer-control.py) is deficient after adding just the first remote base 1327 to the 37 seed primes at singleton exponents; its whole core is a valid restart for 1361. The initial anchor stays 475 if that next stage uses the empty seed. A stage can be abundant, in which case the criterion gives semiperfection whenever its actual excess reaches the anchor, and semiperfection passes to all its multiples.

It remains open whether a suitable decomposition and initial seed can always be forced, or whether genuine low-excess holes can always be repaired. This is a rank- and exponent-unrestricted sufficient theorem, not a proof of 470(i).
