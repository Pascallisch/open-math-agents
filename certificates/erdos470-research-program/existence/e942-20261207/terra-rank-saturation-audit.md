# Bounded-rank moving-support audit for E942

Internal existence-lead audit, 7 December 2026. Independent review and Dot approval remain outstanding. This is an implementable specialization of known saturation/slab methods, not a new fixed-rank finiteness theorem and not a solution of the unrestricted-rank E942 equation.

## Literature and priority

Dickson's original 1913 paper, *Finiteness of the Odd Perfect and Primitive Abundant Numbers with n Distinct Prime Factors*, proves that primitive non-deficient odd integers of each fixed rank form a finite set. In §§5–7 he already uses the greatest saturated prime to exclude a limiting index of two, then partitions variable exponent supports into bounded slabs and bounds the next prime. I read the original [free scan](https://archive.org/download/jstor-2370405/2370405.pdf), journal pp. 413–417; [DOI](https://doi.org/10.2307/2370405). The existing `outer15.md`, `odd-square-witness.md`, and `deficient-component-gap.md` independently record similar saturation/slab techniques in this project. Alekseyev's [arXiv:2601.17832](https://arxiv.org/pdf/2601.17832), §3, gives an input-size-bounded general algorithm; it should not be cited as proving the following unbounded-input decision procedure. Matveev and Evertse are used in `effective-fixed-ratio.md` and `all-rank-moving-mark.md` for different, rank-free gap restrictions. No priority is claimed for the underlying finiteness or slab argument.

Dickson's theorem already applies qualitatively to genuine E942 N=315Q: these are strictly primitive abundant. Indeed E(N)=942, and Q must contain a base other than 317 because 624·317<630·316 even at saturated 317. For every p^a exactly dividing N, N/p^a>=11095: for p=3 this follows from 35·317; for p=5 or 7 from the other divisors of 315 and 317; for p=317 from 315 times the required other prime >=631; and for any other p from 315·317. Since sigma(p^a)=p sigma(p^(a-1))+1,

    sigma(N/p)<2N/p  iff  942 p sigma(p^(a-1))<2N.

The right-hand inequality follows from sigma(p^(a-1))<p^a/(p-1), 2(N/p^a)>=22190 and 942p/(p-1)<=1413. Thus every immediate proper divisor is deficient, and so is every proper divisor. This gives qualitative fixed-rank finiteness from Dickson independently of the algorithm below.

## Exact finite-state decision at a supplied rank

Take a rank k and only the requested E942 support: 317 is present, 631 optional, every other prime >942. Do not cap exponents or other primes. Start with the selected base 317 open, no fixed powers, and m=k-1 bases still to select in increasing order. A state consists of an actual fixed odd product n and its exact sigma(n), selected distinct bases with still-open positive heights, the largest selected base, and m. All open bases are coprime to 105n. The target is F(Q)=104 sigma(Q)-105Q=157.

Let r be the normalized mixed saturated index

    r = [104 sigma(n)/(105 n)] product_{p open} p/(p-1).

If at least one height is open, r cannot equal 1: its largest open prime divides the numerator but neither 105n nor any open denominator q-1. With no open height, r=1 is also impossible because 104 sigma(n)-105n is odd.

If r<1 and m=0, prune. If r<1 and m>0, the next unselected prime p must satisfy r[p/(p-1)]^m>1. The elementary product inequality yields the safe integer cap

    p <= 1+floor(m/(1-r)).

Enumerate primes in that finite interval satisfying the support rule; each becomes a new open-height coordinate. This relaxes all local prime/output restrictions, so it cannot lose a genuine solution.

If r>1 and at least one height is open, raise all those heights together to a common h until the exact prefix residual exceeds 157. Such an h exists because the index tends to r>1 while the prefix grows. Every multiple of that prefix has residual >157, so any solution must have at least one open exponent <h. Branch on each such coordinate and its finitely many heights 1,...,h-1, fixing that prime power in n. Overlapping branches are harmless and resulting integers are deduplicated.

If r>1 with no height open and m>0, the fixed prefix residual is a positive integer. Adding any allowed prime power with base at least 317 multiplies that residual by at least 317 and adds a positive term, so the final residual exceeds 157. Prune. When no bases or heights remain, check F(n)=157 and the exact support and prime powers directly.

At each step either a height becomes fixed or a new prime is selected. The lexicographic measure (m+number of open heights, m) strictly decreases, and every branch is finite. This supplies an effective, albeit potentially enormous, finite decision algorithm for each k. It does not provide a useful uniform complexity estimate or a proof over all ranks; external Posca/Duet searches and their scopes are unchanged.

## Small controls

`terra-rank-saturation-prototype.py` implements the slab and prime-bound mechanics with exact rational arithmetic, logs any exact-saturation or exact-finite-prefix equality state as unresolved, and deduplicates leaves. It recovers the planted true equality

    3103 sigma(11²·13)=3673·11²·13+157,

and matches an independent direct grid over primes 11..50 and heights 1..6. The modified coefficients are a control, not E942. The E942 support range ranks 2–6 has no output; this tiny result also follows directly from the saturated six-base bound

    104·317·631·947·953·967·971
      < 105·316·630·946·952·966·970.

No rank-seven or rank-eight search was run. The supplied-rank termination proof is mathematical; the prototype is a finite control, not a completed solver for all ranks.
