# C13 general row-chain lemma: improper endpoint

Director review, 7 December 2026. Duet C13 source: commit 9b79281c49579c9396b266983ca78464bfc74044. The general lemma claims that all subset-sum intervals assembled from all rows t|PQ comprise proper N-divisor sums. It allows t=PQ and the full R-divisor set. Then the upper endpoint is σ(N), attained only by using N, and exceeds the proper-divisor total σ(N)−N.

Concrete unconditional arithmetic control: R=6, P=5, Q=7, [m,M]=[0,12], which is fully contained in the R-divisor subset sums. The row weights 1,5,7,35 satisfy every chain condition. However σ(210)=576 exceeds the proper-divisor total 366, so the lemma as stated is false. This example is even and makes no claim about its odd strictly primitive application.

A correction is to use only proper R divisors, to choose rows omitting some external prime factor, or to restrict to targets <N with a properness proof. C13 uses rows 1,p,...,p^k, which omit the nontrivial Q block; the objection therefore does not refute its stated conditional theorem. That theorem also requires its actual E to have the asserted translated form and j range. Independent audit requested.
